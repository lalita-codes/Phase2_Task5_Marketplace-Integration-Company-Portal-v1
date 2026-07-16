"""
Student Portal Module

Purpose:
- Provides student-facing marketplace features.
- Allows students to view ranked job recommendations.
- Generates student dashboard output for Task 5.
"""

import pandas as pd

from src.logger import setup_logger
from src.rank_jobs import rank_jobs
from src.utils import (
    validate_id,
    safe_create_directory,
    safe_save_csv
)


logger = setup_logger()


def get_student_dashboard(
        recommendation_results,
        student_id,
        top_k=10
):
    """
    Generate student dashboard.

    Args:
        recommendation_results:
            Student-job recommendation dataframe.

        student_id:
            Student identifier.

        top_k:
            Number of recommended jobs.

    Returns:
        DataFrame:
            Ranked jobs for student.
    """

    try:

        logger.info(
            f"Generating dashboard for student: {student_id}"
        )

        # Validate student ID
        if not validate_id(student_id, "S"):
            raise ValueError(
                f"Invalid student ID: {student_id}"
            )


        # Get ranked jobs
        student_jobs = rank_jobs(
            recommendation_results,
            student_id,
            top_k
        )


        # Handle no recommendations
        if student_jobs.empty:

            logger.warning(
                f"No recommendations found for {student_id}"
            )

            return pd.DataFrame(
                columns=[
                    "student_id",
                    "job_id",
                    "match_score"
                ]
            )


        # Add portal information
        student_jobs["portal"] = (
            "Student Marketplace Portal"
        )


        # Save dashboard output
        safe_create_directory(
            "outputs"
        )

        safe_save_csv(
            student_jobs,
            "outputs/student_dashboard.csv"
        )


        logger.info(
            f"Student dashboard generated: {len(student_jobs)} jobs"
        )


        return student_jobs


    except Exception as e:

        logger.error(
            f"Student portal failed: {e}"
        )

        raise