"""
Data Preprocessing

This module preprocesses the student and job datasets
for the Task 5 Marketplace Integration System.

"""

from src.logger import setup_logger
from src.utils import validate_dataframe, handle_missing_values

logger = setup_logger()


def preprocess_data(students, jobs):
    """
    Preprocess the student and job datasets.

    Args:
        students (DataFrame): Student dataset.
        jobs (DataFrame): Job dataset.

    Returns:
        tuple: Preprocessed student and job datasets.
    """

    try:
        logger.info("Starting data preprocessing...")

        # Validate input datasets
        if not validate_dataframe(students):
            raise ValueError("Invalid student dataset.")

        if not validate_dataframe(jobs):
            raise ValueError("Invalid job dataset.")        

        # Remove duplicate records
        students = students.drop_duplicates()
        jobs = jobs.drop_duplicates()

        # Handle missing values using utility function
        students = handle_missing_values(students)
        jobs = handle_missing_values(jobs)

        # Standardize column names
        students.columns = students.columns.str.strip().str.lower()
        jobs.columns = jobs.columns.str.strip().str.lower()

        # Log dataset size after preprocessing
        logger.info(f"Students after preprocessing: {len(students)}")
        logger.info(f"Jobs after preprocessing: {len(jobs)}")

        logger.info("Data preprocessing completed successfully.")

        return students, jobs

    except Exception as e:
        logger.error(f"Error during data preprocessing: {e}")
        raise