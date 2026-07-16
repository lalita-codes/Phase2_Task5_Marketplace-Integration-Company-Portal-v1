"""
Company Portal Module

Purpose:
- Provides company/recruiter marketplace features.
- Allows companies to view top matching candidates.
- Generates company portal output for Task 5.
"""

import pandas as pd

from src.logger import setup_logger
from src.rank_candidates import rank_candidates
from src.utils import (
    validate_id,
    safe_create_directory,
    safe_save_csv
)


logger = setup_logger()


def get_company_dashboard(
        recommendation_results,
        job_id,
        top_k=10
):
    """
    Generate company dashboard.

    Args:
        recommendation_results:
            Student-job recommendation dataframe.

        job_id:
            Job identifier.

        top_k:
            Number of candidates to display.

    Returns:
        DataFrame:
            Ranked candidate list.
    """

    try:

        logger.info(
            f"Generating company dashboard for job: {job_id}"
        )

        # ------------------------------
        # Validate job ID
        # ------------------------------
        if not validate_id(job_id, "J"):
            raise ValueError(
                f"Invalid job ID: {job_id}"
            )

        # ------------------------------
        # Get ranked candidates
        # ------------------------------
        ranked_candidates = rank_candidates(
            recommendation_results,
            job_id,
            top_k
        )

        # ------------------------------
        # Handle empty candidate list
        # ------------------------------
        if ranked_candidates.empty:

            logger.warning(
                f"No candidates found for {job_id}"
            )

            return pd.DataFrame(
                columns=[
                    "student_id",
                    "job_id",
                    "match_score"
                ]
            )

        # ------------------------------
        # Add portal information
        # ------------------------------
        ranked_candidates["portal"] = (
            "Company Marketplace Portal"
        )

        # ------------------------------
        # Create output directory
        # ------------------------------
        safe_create_directory(
            "outputs"
        )

        # ------------------------------
        # Save company dashboard
        # ------------------------------
        safe_save_csv(
            ranked_candidates,
            "outputs/company_jobs.csv"
        )

        # ------------------------------
        # Log successful generation
        # ------------------------------
        logger.info(
            f"Company dashboard generated with "
            f"{len(ranked_candidates)} candidates."
        )

        return ranked_candidates

    except Exception as e:

        logger.error(
            f"Company portal failed: {e}"
        )

        raise