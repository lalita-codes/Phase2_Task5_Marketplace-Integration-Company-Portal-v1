"""
Search Module

Provides keyword search over job titles,
companies, locations and required skills.
"""

import pandas as pd

from src.logger import setup_logger
from src.utils import (
    validate_dataframe,
    safe_create_directory,
    safe_save_csv
)
logger = setup_logger()


def search_jobs(jobs, query):
    """
    Search jobs using keyword.

    Args:
        jobs (DataFrame)
        query (str)

    Returns:
        DataFrame
    """

    try:

        logger.info(f"Searching jobs for: {query}")

        # Validate jobs dataset
        if not validate_dataframe(jobs):
            raise ValueError(
            "Invalid jobs dataset."
        )

        query = query.lower()

        # Handle empty search query
        if query.strip() == "":
            raise ValueError(
            "Search query cannot be empty."
        )

        skill_columns = [
            "python_required",
            "java_required",
            "c_required",
            "cpp_required",
            "sql_required",
            "machine_learning_required",
            "deep_learning_required",
            "data_analysis_required",
            "statistics_required",
            "power_bi_required",
            "excel_required",
            "aws_required",
            "azure_required",
            "docker_required",
            "git_required",
            "communication_required",
            "problem_solving_required"
        ]

        searchable = []

        for _, row in jobs.iterrows():

            text = ""

            # Works for both project dataset and test dataset
            for column in [
                "company_name",
                "job_role",
                "job_title",
                "job_location",
                "skills"
            ]:
                if column in jobs.columns:
                    text += " " + str(row[column])

            # Add required skills only if those columns exist
            for skill in skill_columns:

                if skill in jobs.columns:

                    try:
                        if int(row[skill]) == 1:
                            text += " " + skill.replace("_required", "")
                    except (ValueError, TypeError):
                        pass

            searchable.append(text.lower())

        mask = pd.Series(searchable).str.contains(
            query,
            case=False,
            na=False
        )

        results = jobs[mask]

        # Create outputs directory
        safe_create_directory(
            "outputs"
        )

        # Save search results
        safe_save_csv(
            results,
            "outputs/search_result.csv"
        )

        logger.info(
            f"Found {len(results)} jobs."
        )

        return results

    except Exception as e:

        logger.error(f"Search error: {e}")

        raise