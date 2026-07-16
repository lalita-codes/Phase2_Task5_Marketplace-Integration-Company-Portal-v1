"""
Marketplace Module

Purpose:
- Coordinates the marketplace workflow.
- Connects the student portal and company portal.
- Generates marketplace outputs for Task 5.
"""

import pandas as pd

from src.logger import setup_logger
from src.student_portal import get_student_dashboard
from src.company_portal import get_company_dashboard
from src.utils import (
    validate_id,
    safe_create_directory,
    safe_save_csv
)

logger = setup_logger()


def run_marketplace(
        recommendation_results,
        student_id,
        job_id,
        top_k=10
):
    """
    Execute marketplace workflow.

    Args:
        recommendation_results:
            Student-job recommendation dataframe.

        student_id:
            Student identifier.

        job_id:
            Job identifier.

        top_k:
            Number of recommendations.

    Returns:
        tuple:
            Student dashboard,
            Company dashboard
    """

    try:

        logger.info(
            "Starting marketplace workflow..."
        )

        # ------------------------------
        # Validate input IDs
        # ------------------------------
        if not validate_id(student_id, "S"):
            raise ValueError(
                f"Invalid student ID: {student_id}"
            )

        if not validate_id(job_id, "J"):
            raise ValueError(
                f"Invalid job ID: {job_id}"
            )

        # ------------------------------
        # Generate student dashboard
        # ------------------------------
        student_dashboard = get_student_dashboard(
            recommendation_results,
            student_id,
            top_k
        )

        # ------------------------------
        # Generate company dashboard
        # ------------------------------
        company_dashboard = get_company_dashboard(
            recommendation_results,
            job_id,
            top_k
        )

        # ------------------------------
        # Combine results
        # ------------------------------
        marketplace_results = pd.concat(
            [
                student_dashboard,
                company_dashboard
            ],
            ignore_index=True,
            sort=False
        )

        # ------------------------------
        # Create outputs directory
        # ------------------------------
        safe_create_directory(
            "outputs"
        )

        # ------------------------------
        # Save marketplace results
        # ------------------------------
        safe_save_csv(
            marketplace_results,
            "outputs/marketplace_results.csv"
        )

        logger.info(
            "Marketplace workflow completed successfully."
        )

        return (
            student_dashboard,
            company_dashboard
        )

    except Exception as e:

        logger.error(
            f"Marketplace workflow failed: {e}"
        )

        raise