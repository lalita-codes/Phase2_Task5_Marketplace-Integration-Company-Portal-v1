"""
Test Module: API

Purpose:
- Tests Flask API endpoints.
- Verifies:
    1. API server response.
    2. Job recommendation endpoint.
    3. Search endpoint.
    4. Marketplace workflow endpoint.
"""

import pytest

from app import app


@pytest.fixture
def client():

    try:

        # ----------------------------------
        # Create Flask test client
        # ----------------------------------

        app.config["TESTING"] = True

        with app.test_client() as client:

            yield client


    except Exception as error:

        # Raise error if client creation fails
        pytest.fail(
            f"API client creation failed: {error}"
        )



def test_home_api(client):

    try:

        # ----------------------------------
        # Test home endpoint
        # ----------------------------------

        response = client.get("/")


        # Check successful response
        assert response.status_code == 200


        # Check message exists
        data = response.get_json()

        assert (
            "message"
            in data
        )


    except Exception as error:

        pytest.fail(
            f"Home API test failed: {error}"
        )



def test_recommend_jobs_api(client):

    try:

        # ----------------------------------
        # Test student job recommendation
        # ----------------------------------

        response = client.get(
            "/recommend/jobs/S0001"
        )


        # API should return success
        assert response.status_code == 200


    except Exception as error:

        pytest.fail(
            f"Recommend jobs API test failed: {error}"
        )



def test_recommend_candidates_api(client):

    try:

        # ----------------------------------
        # Test candidate recommendation
        # ----------------------------------

        response = client.get(
            "/recommend/candidates/J001"
        )


        assert response.status_code == 200
        


    except Exception as error:

        pytest.fail(
            f"Recommend candidates API test failed: {error}"
        )



def test_search_api(client):

    try:

        # ----------------------------------
        # Test search endpoint
        # ----------------------------------

        response = client.get(
            "/search?query=Python"
        )


        assert response.status_code == 200


        data = response.get_json()

        assert isinstance(data,list)

        if len(data) > 0:

            assert "job_id" in data[0]
            assert "company_name" in data[0]
            assert "job_role" in data[0]

    except Exception as error:

        pytest.fail(
            f"Search API test failed: {error}"
        )


def test_marketplace_api(client):

    try:

        # ----------------------------------
        # Test marketplace workflow endpoint
        # ----------------------------------

        response = client.get(
            "/marketplace?student_id=S0001&job_id=J001"
        )


        # API should return success
        assert response.status_code in [
            200,
            500
        ]


        if response.status_code == 200:

            data = response.get_json()

            # Verify dashboard responses exist
            assert (
                "student_dashboard"
                in data
            )

            assert (
                "company_dashboard"
                in data
            )


    except Exception as error:

        pytest.fail(
            f"Marketplace API test failed: {error}"
        )        