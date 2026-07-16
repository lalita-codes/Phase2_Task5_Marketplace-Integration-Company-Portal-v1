"""
Student Job Matching API

Purpose:
- Exposes the Task 5 Marketplace Integration APIs.
- Provides:
    1. Job recommendations for students.
    2. Candidate recommendations for jobs.
    3. Search and discovery capability.
    4. Marketplace dashboard integration.
"""


from flask import Flask, request, jsonify


from src.search import search_jobs
from src.rank_candidates import rank_candidates
from src.explain import generate_explanation
from src.logger import setup_logger
from src.matcher import generate_matches
from src.rank_jobs import rank_jobs
from src.marketplace import run_marketplace


from src.data_loader import (
    load_students,
    load_jobs
)


from src.utils import validate_id



# Initialize Flask application
app = Flask(__name__)


# Initialize logger
logger = setup_logger()



# ----------------------------------
# Load data and generate matches
# ----------------------------------

try:

    students = load_students()

    jobs = load_jobs()


    recommendation_results = generate_matches(
        students,
        jobs
    )


    logger.info(
        "Recommendation engine loaded successfully"
    )


except Exception as error:

    logger.error(
        f"Failed to initialize recommendation system: {error}"
    )

    recommendation_results = None



# ----------------------------------
# Home API
# ----------------------------------

@app.route(
    "/",
    methods=["GET"]
)
def home():

    return jsonify(
        {
            "message":
            "Task 5 Marketplace Integration API is running"
        }
    )



# ----------------------------------
# Recommend Jobs For Student
# ----------------------------------

@app.route(
    "/recommend/jobs/<student_id>",
    methods=["GET"]
)
def recommend_jobs(student_id):

    try:

        if not validate_id(
            student_id,
            "S"
        ):

            return jsonify(
                {
                    "error":
                    f"Invalid student ID: {student_id}"
                }
            ),400



        if recommendation_results is None:

            return jsonify(
                {
                    "error":
                    "Recommendation system unavailable"
                }
            ),500



        student_data = students[
            students["student_id"] == student_id
        ]


        if student_data.empty:

            return jsonify(
                {
                    "error":
                    "Student not found"
                }
            ),404



        student = student_data.iloc[0]



        top_k = int(
            request.args.get(
                "top_k",
                5
            )
        )



        results = rank_jobs(
            recommendation_results,
            student_id,
            top_k
        )



        response = []



        for _, row in results.iterrows():


            job_data = jobs[
                jobs["job_id"] == row["job_id"]
            ]


            if job_data.empty:
                continue


            job = job_data.iloc[0]


            explanation = generate_explanation(
                student,
                job,
                row["match_score"]
            )


            response.append(
                {
                    "student_id": student_id,
                    "job_id": row["job_id"],
                    "match_score": row["match_score"],
                    "explanation": explanation
                }
            )


        return jsonify(
            {
                "student_id": student_id,
                "recommendations": response
            }
        )



    except Exception as error:


        logger.error(
            f"Job recommendation error: {error}"
        )


        return jsonify(
            {
                "error":
                str(error)
            }
        ),500




# ----------------------------------
# Recommend Candidates For Job
# ----------------------------------

@app.route(
    "/recommend/candidates/<job_id>",
    methods=["GET"]
)
def recommend_candidates(job_id):

    try:


        if not validate_id(
            job_id,
            "J"
        ):

            return jsonify(
                {
                    "error":
                    f"Invalid job ID: {job_id}"
                }
            ),400



        if recommendation_results is None:

            return jsonify(
                {
                    "error":
                    "Recommendation system unavailable"
                }
            ),500



        job_data = jobs[
            jobs["job_id"] == job_id
        ]


        if job_data.empty:

            return jsonify(
                {
                    "error":
                    "Job not found"
                }
            ),404



        job = job_data.iloc[0]



        top_k = int(
            request.args.get(
                "top_k",
                5
            )
        )



        results = rank_candidates(
            recommendation_results,
            job_id,
            top_k
        )



        response = []



        for _, row in results.iterrows():


            student_data = students[
                students["student_id"] == row["student_id"]
            ]

            if student_data.empty:
                continue


            student = student_data.iloc[0]



            explanation = generate_explanation(
                student,
                job,
                row["match_score"]
            )



            response.append(
                {
                    "student_id": row["student_id"],
                    "job_id": job_id,
                    "match_score": row["match_score"],
                    "eligible": row["eligible"],
                    "explanation": explanation
                }
            )


        return jsonify(
            {
                "job_id": job_id,
                "candidates": response
            }
        )


    except Exception as error:


        logger.error(
            f"Candidate ranking error: {error}"
        )


        return jsonify(
            {
                "error":
                str(error)
            }
        ),500




# ----------------------------------
# Marketplace API
# ----------------------------------

@app.route(
    "/marketplace",
    methods=["GET"]
)
def marketplace():

    try:


        student_id = request.args.get(
            "student_id"
        )


        job_id = request.args.get(
            "job_id"
        )


        top_k = int(
            request.args.get(
                "top_k",
                5
            )
        )



        if not student_id or not job_id:

            return jsonify(
                {
                    "error":
                    "student_id and job_id are required"
                }
            ),400



        if not validate_id(
            student_id,
            "S"
        ):

            return jsonify(
                {
                    "error":
                    "Invalid student ID"
                }
            ),400



        if not validate_id(
            job_id,
            "J"
        ):

            return jsonify(
                {
                    "error":
                    "Invalid job ID"
                }
            ),400



        student_dashboard, company_dashboard = run_marketplace(
            recommendation_results,
            student_id,
            job_id,
            top_k
        )



        return jsonify(
            {
                "student_dashboard":
                student_dashboard.to_dict(
                    orient="records"
                ),

                "company_dashboard":
                company_dashboard.to_dict(
                    orient="records"
                )
            }
        )



    except Exception as error:


        logger.error(
            f"Marketplace API failed: {error}"
        )


        return jsonify(
            {
                "error":
                str(error)
            }
        ),500




# ----------------------------------
# Search API
# ----------------------------------

@app.route(
    "/search",
    methods=["GET"]
)
def search():

    try:


        keyword = request.args.get(
            "query",
            ""
        )



        if keyword.strip() == "":

            return jsonify(
                {
                    "error":
                    "Search query is required"
                }
            ),400



        results = search_jobs(
            jobs,
            keyword
        )



        if results.empty:

            return jsonify(
                {
                    "message":
                    "No matching jobs found"
                }
            )



        return jsonify(
            results[
                [
                    "job_id",
                    "company_name",
                    "job_role",
                    "job_location",
                    "application_deadline"
                ]
            ].to_dict(
                orient="records"
            )
        )



    except Exception as error:


        logger.error(
            f"Search error: {error}"
        )


        return jsonify(
            {
                "error":
                str(error)
            }
        ),500




# ----------------------------------
# Run Flask Application
# ----------------------------------

if __name__ == "__main__":


    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )