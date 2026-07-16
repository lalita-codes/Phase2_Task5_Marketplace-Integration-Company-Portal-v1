"""
Data Loader

This module loads the datasets required for the
Task 5 Marketplace Integration System.
"""

import pandas as pd
import yaml

from src.utils import check_file_exists, validate_dataframe
from src.logger import setup_logger


logger = setup_logger()


def load_data():
    """
    Load student, job, and validation datasets.

    Returns:
        tuple:
            students (DataFrame)
            jobs (DataFrame)
            validation (DataFrame)
    """

    try:
        # Load configuration
        with open("config/config.yaml", "r") as file:
            config = yaml.safe_load(file)

        # Read dataset paths
        student_path = config["paths"]["students"]
        job_path = config["paths"]["jobs"]
        validation_path = config["paths"]["validation"]

        # Verify dataset files exist before loading
        check_file_exists(student_path)
        check_file_exists(job_path)
        check_file_exists(validation_path)

        logger.info("Loading student dataset...")
        students = pd.read_csv(student_path)

        logger.info("Loading job dataset...")
        jobs = pd.read_csv(job_path)

        logger.info("Loading validation dataset...")
        validation = pd.read_csv(validation_path)

        # Log number of records loaded
        logger.info(f"Students Loaded   : {len(students)}")
        logger.info(f"Jobs Loaded       : {len(jobs)}")
        logger.info(f"Validation Loaded : {len(validation)}")

        logger.info("Datasets loaded successfully.")

        return students, jobs, validation

    except FileNotFoundError as e:
        logger.error(f"File not found: {e}")
        raise

    except pd.errors.EmptyDataError:
        logger.error("One or more dataset files are empty.")
        raise

    except KeyError as e:
        logger.error(f"Missing configuration key: {e}")
        raise

    except yaml.YAMLError as e:
        logger.error(f"Invalid YAML configuration: {e}")
        raise

    except Exception as e:
        logger.error(f"Error loading datasets: {e}")
        raise


def load_students():
    """
    Load student dataset only.
    """

    try:
        students, _, _ = load_data()

        return students

    except Exception as e:
        logger.error(f"Error loading student dataset: {e}")
        raise


def load_jobs():
    """
    Load job dataset only.
    """

    try:
        _, jobs, _ = load_data()

        return jobs

    except Exception as e:
        logger.error(f"Error loading job dataset: {e}")
        raise


def load_validation():
    """
    Load validation dataset only.
    """

    try:
        _, _, validation = load_data()

        return validation

    except Exception as e:
        logger.error(f"Error loading validation dataset: {e}")
        raise