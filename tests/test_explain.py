"""
Tests for explainability module.

Purpose:
- Verify match explanations are generated.
- Verify matched and missing skills handling.
"""


import pandas as pd

from src.explain import generate_explanation


def test_generate_explanation():

    try:

        # Sample student data

        student = pd.Series({

            "student_id" : "S001",
            "python": 1,
            "sql": 1,
            "machine_learning": 0
        })


        # Sample job requirement data

        job = pd.Series({
            
            "job_id": "J001", 
           "python_required": 1,
            "sql_required": 1,
            "machine_learning_required": 1
        })

        match_score = 85

        explanation = generate_explanation(

            student,
            job,
            match_score

        )

        assert explanation is not None
        assert "Match Score" in explanation
        assert "Strong Match" in explanation
        assert "python" in explanation
        assert "machine_learning" in explanation

    except Exception as error:

        assert False, (
            f"generate_explanation test failed: {error}"
        )