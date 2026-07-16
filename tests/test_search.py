"""
Test Module: Search

Purpose:
- Tests search and discovery functionality.
- Verifies that jobs can be searched using keywords.
"""


import pandas as pd

from src.search import search_jobs



def test_search():

    try:

        # ----------------------------------
        # Create sample job dataset
        # ----------------------------------

        jobs = pd.DataFrame(
            {
                "job_id": [
                    "J101",
                    "J102",
                    "J103"
                ],

                "company_name": [
                "ABC Pvt Ltd",
                "XYZ Technologies",
                "AI Solutions"
                ],

                "job_title": [
                    "Python Developer",
                    "Data Analyst",
                    "Machine Learning Engineer"
                ],

                "job_location": [
                    "Bangalore",
                    "Hyderabad",
                    "Pune"
                ],

                "skills": [
                    "Python Django API",
                    "SQL Excel Analytics",
                    "Python Machine Learning AI"
                ]
            }
        )


        # ----------------------------------
        # Search for Python jobs
        # ----------------------------------

        result = search_jobs(
            jobs,
            "Python"
        )


        # ----------------------------------
        # Validate search result
        # ----------------------------------

        # Two jobs contain Python
        assert len(result) == 2

        # Verify search returned expected jobs
        assert (
            "Python"
            in result.iloc[0]["job_title"]
            or
            "Python"
            in result.iloc[1]["job_title"]
        )


        # Check matching jobs
        assert (
            "J101"
            in result["job_id"].values
        )

        assert (
            "J103"
            in result["job_id"].values
        )

        #Test Completed Successfully

    except Exception as error:

        # Fail test if unexpected error occurs
        assert False, (
            f"search test failed: {error}"
        )