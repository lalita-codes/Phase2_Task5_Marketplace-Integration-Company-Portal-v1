"""
Main Execution File

Purpose:
- Runs the complete student-job matching pipeline.
- Generates recommendations.
- Performs ranking.
- Evaluates model performance.
"""

import time
import pandas as pd

from src.logger import setup_logger
from src.data_loader import (
    load_students,
    load_jobs
)
from src.matcher import generate_matches
from src.preprocess import preprocess_data
from src.rank_jobs import rank_jobs
from src.rank_candidates import rank_candidates
from src.evaluate import evaluate
from src.explain import generate_explanation
from src.marketplace import run_marketplace
# Utility functions
from src.utils import (
    safe_create_directory,
    safe_save_csv
)


logger = setup_logger()


def main():

    try:

        logger.info(
            "Starting Student Job Matching System"
        )

        # ----------------------------------
        # Create output directory
        # ----------------------------------

        safe_create_directory("outputs")
        safe_create_directory("logs")

        # ----------------------------------
        # Load Data
        # ----------------------------------

        students = load_students()
        jobs = load_jobs()

        # Preprocess datasets before matching
        students, jobs = preprocess_data(
            students,
            jobs
        )

        # ----------------------------------
        # Generate Matching Results
        # ----------------------------------

        recommendation_results = generate_matches(
            students,
            jobs
        )

        print("\nGenerated Recommendation Results:")
        print(
            recommendation_results.head()
        )

        # ----------------------------------
        # Rank Jobs For Student
        # ----------------------------------

        student_id = recommendation_results.iloc[0]["student_id"]

        # Measure search latency
        start_time = time.time()

        ranked_jobs = rank_jobs(
            recommendation_results,
            student_id,
            top_k=5
        )

        end_time = time.time()

        latency = end_time - start_time

        print(
            f"\nTop Jobs For Student {student_id}:"
        )

        print(ranked_jobs)

        #saving ranked jobs
        safe_save_csv(
           ranked_jobs,
           "outputs/ranked_jobs.csv"
        )

        print(
            f"\nSearch Latency: {latency:.4f} seconds"
        )

        # ----------------------------------
        # Generate explanations
        # ----------------------------------

        explanations = []

        for _, row in recommendation_results.head(10).iterrows():

            student_id = row["student_id"]
            job_id = row["job_id"]
            match_score = row["match_score"]

            student = students[
            students["student_id"] == student_id
            ].iloc[0]

            job = jobs[
            jobs["job_id"] == job_id
            ].iloc[0]

            explanation = generate_explanation(
                student,
                job,
                match_score
            )

            explanations.append({

                "student_id": student_id,
                "job_id": job_id,
                "match_score": match_score,
                "explanation": explanation
            })

        print("\nSample Match Explanation:")
       
        if explanation:
            print(explanations[0]["explanation"])

        explanations_df = pd.DataFrame(
            explanations
        )

        safe_save_csv(explanations_df, "outputs/explanations.csv")

        # ----------------------------------
        # Rank Candidates For Job
        # ----------------------------------

        job_id = recommendation_results.iloc[0]["job_id"]

        ranked_candidates = rank_candidates(
            recommendation_results,
            job_id,
            top_k=5
        )

        print(
            f"\nTop Candidates For Job {job_id}:"
        )

        print(ranked_candidates)

        #Saving ranked Candidates
        safe_save_csv(ranked_candidates,
        "outputs/ranked_candidates.csv",
        )

        # ----------------------------------
        # Marketplace Workflow
        # ----------------------------------

        student_dashboard, company_dashboard = (
        run_marketplace(
            recommendation_results,
            student_id,
            job_id,
            top_k=5
        )
        )

        print("\nStudent Dashboard:")
        print(student_dashboard)

        print("\nCompany Dashboard:")
        print(company_dashboard)

        # ----------------------------------
        # Evaluate System Performance
        # ----------------------------------

        metrics = evaluate(
            recommendation_results
        )

        print(
            "\nEvaluation Metrics:"
        )

        for metric, value in metrics.items():

            print(
                f"{metric}: {value:.4f}"
            )

        logger.info(
            "Marketplace Integration completed successfully."
        )

    except Exception as e:

        logger.error(
            f"Student Job Matching System failed: {e}"
        )

        print(
            f"Error occurred: {e}"
        )


if __name__ == "__main__":
    main()