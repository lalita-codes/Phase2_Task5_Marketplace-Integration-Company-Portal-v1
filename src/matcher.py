"""
Student-Job Matching

This module calculates similarity scores between
students and jobs based on skills.
"""

# Import required libraries
import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Import custom modules
from src.logger import setup_logger
from src.utils import (validate_dataframe, safe_create_directory, safe_save_csv)


logger = setup_logger()


# ----------------------------------
# Generate Recommendation Results
# ----------------------------------

def create_match_scores(students, jobs):
    """
    Generate student-job similarity scores.

    Args:
        students (DataFrame): Preprocessed student data.
        jobs (DataFrame): Preprocessed job data.

    Returns:
        DataFrame:
            Student-job recommendation results.
    """

    try:

        logger.info(
            "Starting student-job matching..."
        )

        # Validate input datasets
        if not validate_dataframe(students):
            raise ValueError("Invalid student dataset.")

        if not validate_dataframe(jobs):
            raise ValueError("Invalid job dataset.")

        # ----------------------------------
        # Convert skills into text
        # ----------------------------------

        student_skill_columns = [
            "python",
            "java",
            "c",
            "cpp",
            "sql",
            "machine_learning",
            "deep_learning",
            "data_analysis",
            "statistics",
            "power_bi",
            "excel",
            "aws",
            "azure",
            "docker",
            "git",
            "communication",
            "problem_solving"
        ]


        job_skill_columns = [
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

        
        # Student: include skills + additional features
        student_text = students.apply(
            lambda row:
                " ".join(
                [
                    col
                    for col in student_skill_columns
                    if float(row[col]) > 0
                ]
            )
            +
            " cgpa_" + str(round(row["cgpa"], 1))
            +
            " experience_" + str(row["experience_months"])
            +
            " aptitude_" + str(row["aptitude_score"])
            +
            " english_" + str(row["english_score"])
            +
            " internships_" + str(row["internships"])
            +
            " certifications_" + str(row["certifications"]),
            axis=1
            )


        # Jobs: include skills + job details
        job_text = jobs.apply(
            lambda row: " ".join(
                [
                    col.replace("_required", "")
                    for col in job_skill_columns
                    if float(row[col]) == 1
                ]
                +
                [
        str(row.get("job_role", "")),
        str(row.get("job_location", "")),
        str(row.get("experience_required", ""))
                ]
            ),
            axis=1
        )
        
        # Create TF-IDF vectors
        vectorizer = TfidfVectorizer()

        combined_text = (
            list(student_text)
            +
            list(job_text)
        )

        vectors = vectorizer.fit_transform(
            combined_text
        )

        # Create models directory if it does not exist
        safe_create_directory("models")
        
        # Save trained vectorizer
        joblib.dump(
        vectorizer,
        "models/vectorizer.pkl"
        )

        student_vectors = vectors[:len(students)]
        job_vectors = vectors[len(students):]

        # Calculate similarity
        similarity_matrix = cosine_similarity(
            student_vectors,
            job_vectors
        )

        # ------------------------------
        # Create recommendation results
        # ------------------------------

        results = []

        for i, student in students.iterrows():

            for j, job in jobs.iterrows():

                # Cosine similarity (0 to 1)
                skill_score = similarity_matrix[i][j] * 100

                # CGPA score
                cgpa_score = (min(student["cgpa"] / job["min_cgpa"],1) * 100)

                # Experience score
                experience_score = (
                    min(
                        student["experience_months"] /
                        max(job["experience_required"], 1),
                        1
                        ) * 100
                    )

                # Aptitude score
                aptitude_score = (
                min(
                    student["aptitude_score"] /
                    job["minimum_aptitude"],
                    1
                    ) * 100
                )

                # English score
                english_score = (
                min(
                    student["english_score"] /
                    job["minimum_english"],
                    1
                    ) * 100
                )

                final_score = (
                    0.60 * skill_score +
                    0.10 * cgpa_score +
                    0.10 * experience_score +
                    0.10 * aptitude_score +
                    0.10 * english_score
                )

                cgpa_ok = student["cgpa"] >= job["min_cgpa"]
                aptitude_ok = student["aptitude_score"] >= job["minimum_aptitude"]
                english_ok = student["english_score"] >= job["minimum_english"]

                eligible = (
                final_score >= 35
                or (cgpa_ok and aptitude_ok and english_ok)
                )

                results.append({

                    "student_id": student["student_id"],

                    "job_id": job["job_id"],

                    "match_score": round(final_score, 2),

                    "eligible": eligible

                })

        recommendation_results = pd.DataFrame(
            results
        )
       
        # Create outputs directory if required
        safe_create_directory("outputs")
        
        # Save recommendation results
        safe_save_csv(
            recommendation_results,
        "outputs/search_result.csv"
        )

        # Log number of generated recommendations
        logger.info(
            f"Total recommendations generated: {len(recommendation_results)}"
        )

        logger.info(
            "Matching scores generated successfully."
        )

        return recommendation_results

    except Exception as e:

        logger.error(
            f"Error during matching: {e}"
        )

        raise


def generate_matches(students, jobs):
    """
    Generate student-job recommendations.

    Wrapper function for API usage.
    """

    try:

        results = create_match_scores(
            students,
            jobs
        )

        return results

    except Exception as e:

        logger.error(
            f"Error generating matches: {e}"
        )

        raise