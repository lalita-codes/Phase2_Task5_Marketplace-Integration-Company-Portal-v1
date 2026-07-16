"""
Job Ranking Module

This module ranks jobs for students based on
matching similarity scores.
"""


import pandas as pd

from src.logger import setup_logger
from src.utils import (
    validate_dataframe,
    validate_id,
    safe_create_directory,
    safe_save_csv
)


logger = setup_logger()

# ----------------------------------
# Rank Jobs
# ----------------------------------

def rank_jobs(
        recommendation_results,
        student_id,
        top_k=10
):
    """
    Rank jobs for a specific student.

    Args:
        recommendation_results (DataFrame):
            Student-job recommendation results.

        student_id (str):
            Student ID for ranking jobs.

        top_k (int):
            Number of top jobs to recommend.

    Returns:
        DataFrame:
            Ranked job recommendations.
    """

    try:

        logger.info(
            f"Ranking jobs for student: {student_id}"
        )

        # Validate recommendation results
        if not validate_dataframe(recommendation_results):
            raise ValueError("Invalid recommendation results.")

        # Validate student ID
        if not validate_id(student_id, "S"):
            raise ValueError(f"Invalid student ID: {student_id}")


        # Validate required columns
        required_columns = [
            "student_id",
            "job_id",
            "match_score"
        ]


        for column in required_columns:

            if column not in recommendation_results.columns:

                raise ValueError(
                    f"Missing required column: {column}"
                )


        # Filter jobs for selected student
        student_jobs = recommendation_results[
            recommendation_results["student_id"] == student_id
        ]


        if student_jobs.empty:

            logger.warning(
                f"No jobs found for student {student_id}"
            )

            return pd.DataFrame(
                columns=[
                    "student_id",
                    "job_id",
                    "match_score"
                ]
            )


        # Sort jobs by match score
        ranked_jobs = (
            student_jobs
            .sort_values(
                by="match_score",
                ascending=False
            )
            .head(top_k)
            .reset_index(
                drop=True
            )
        )

        # Create outputs directory if required
        safe_create_directory("outputs")

        # Save ranked jobs
        safe_save_csv(
            ranked_jobs,
        "outputs/ranked_jobs.csv"
        )

        # Log number of ranked jobs
        logger.info(
            f"Total ranked jobs: {len(ranked_jobs)}"
        )
        
        logger.info(
            f"Top {top_k} jobs generated for {student_id}"
        )

        return ranked_jobs

    except Exception as e:

        logger.error(
            f"Error during job ranking: {e}"
        )

        raise