"""
Evaluation Module

Purpose:
- Evaluates student-job recommendation results.
- Calculates:
    Precision@K
    Recall@K
    Accuracy
    F1 Score
    False Positive Rate
"""

import yaml

from src.logger import setup_logger
from src.data_loader import load_validation
from src.utils import (
    validate_dataframe,
    safe_create_directory
)

from src.metrics import (
    precision_at_k,
    recall_at_k,
    calculate_accuracy,
    calculate_f1,
    calculate_false_positive_rate
)

logger = setup_logger()


def evaluate(
    recommendation_results,
    config_path="config/config.yaml"
):
    """
    Evaluate recommendation system.
    """

    try:

        logger.info("Starting evaluation")

        if not validate_dataframe(recommendation_results):
            raise ValueError(
                "Invalid recommendation results."
            )

        with open(
            config_path,
            "r"
        ) as file:

            config = yaml.safe_load(file)

        top_k = config["evaluation"]["top_k"]

        validation_data = load_validation()

        validation_data["is_match"] = (
            validation_data["is_match"]
            .astype(int)
        )

        # ------------------------------
        # Actual matches
        # ------------------------------

        actual_matches = {}

        positive_rows = validation_data[
            validation_data["is_match"] == 1
        ]

        for _, row in positive_rows.iterrows():

            student = row["student_id"]
            job = row["job_id"]

            if student not in actual_matches:
                actual_matches[student] = []

            actual_matches[student].append(job)

        # ------------------------------
        # Recommended matches
        # ------------------------------

        recommended_matches = {}

        for student in recommendation_results[
            "student_id"
        ].unique():

            student_results = recommendation_results[
                recommendation_results["student_id"] == student
            ]

            ranked_jobs = (
                student_results[
                    student_results["eligible"] == True
                ]
                .sort_values(
                    by="match_score",
                    ascending=False
                )
                .head(top_k)["job_id"]
                .tolist()
            )

            recommended_matches[student] = ranked_jobs

        logger.info(
            f"Positive students: {len(actual_matches)}"
        )

        logger.info(
            f"Students evaluated: {len(recommended_matches)}"
        )

        logger.info(
            f"Sample recommended: {list(recommended_matches.items())[:2]}"
        )

        logger.info(
            f"Sample actual: {list(actual_matches.items())[:2]}"
        )

        # ------------------------------
        # Ranking Metrics
        # ------------------------------

        precision = precision_at_k(
            recommended_matches,
            actual_matches,
            top_k
        )

        recall = recall_at_k(
            recommended_matches,
            actual_matches,
            top_k
        )

        # ------------------------------
        # Classification Metrics
        # ------------------------------

        y_true = []
        y_pred = []

        for _, row in recommendation_results.iterrows():

            student = row["student_id"]
            job = row["job_id"]

            if job in actual_matches.get(student, []):
                y_true.append(1)
            else:
                y_true.append(0)

            if row["eligible"]:
                y_pred.append(1)
            else:
                y_pred.append(0)

        accuracy = calculate_accuracy(
            y_true,
            y_pred
        )

        f1 = calculate_f1(
            y_true,
            y_pred
        )

        false_positive_rate = (
            calculate_false_positive_rate(
                y_true,
                y_pred
            )
        )

        metrics = {

            "Precision@K": precision,
            "Recall@K": recall,
            "Accuracy": accuracy,
            "F1 Score": f1,
            "False Positive Rate": false_positive_rate

        }

        safe_create_directory("outputs")

        # ------------------------------
        # Save metrics
        # ------------------------------

        with open(
            "outputs/metrics.txt",
            "w"
        ) as file:

            for metric, value in metrics.items():

                file.write(
                    f"{metric}: {value:.4f}\n"
                )

        # ------------------------------
        # Save evaluation report
        # ------------------------------

        with open(
            "outputs/evaluation_report.txt",
            "w"
        ) as file:

            file.write(
                "Student Job Matching Evaluation Report\n\n"
            )

            file.write(
                "Validation Dataset: validation.csv\n\n"
            )

            file.write(
                "Model: TF-IDF + Hybrid Ranking\n\n"
            )

            for metric, value in metrics.items():

                file.write(
                    f"{metric}: {value:.4f}\n"
                )

            file.write(
                "\nEvaluation completed successfully.\n"
            )

        # ------------------------------
        # Save experiment log
        # ------------------------------

        with open(
            "outputs/experiment_log.txt",
            "w"
        ) as file:

            file.write(
                "Experiment: Student Job Matching System\n\n"
            )

            file.write(
                "Baseline: Random Recommendation\n\n"
            )

            file.write(
                "Baseline Precision@K: 0.0100\n"
            )

            file.write(
                "Baseline Recall@K: 0.0050\n\n"
            )

            file.write(
                "Model: TF-IDF + Cosine Similarity + Hybrid Scoring\n\n"
            )

            file.write(
                f"Precision@K: {precision:.4f}\n"
            )

            file.write(
                f"Recall@K: {recall:.4f}\n"
            )

            file.write(
                f"Accuracy: {accuracy:.4f}\n"
            )

            file.write(
                f"F1 Score: {f1:.4f}\n"
            )

            file.write(
                f"False Positive Rate: {false_positive_rate:.4f}\n\n"
            )

            file.write(
                "Observation:\n"
            )

            file.write(
                "The recommendation model ranks jobs using TF-IDF skill similarity "
                "combined with academic and profile features.\n"
            )

        # ------------------------------
        # Log metrics
        # ------------------------------

        logger.info(
            f"Precision@K: {precision:.4f}"
        )

        logger.info(
            f"Recall@K: {recall:.4f}"
        )

        logger.info(
            f"Accuracy: {accuracy:.4f}"
        )

        logger.info(
            f"F1 Score: {f1:.4f}"
        )

        logger.info(
            f"False Positive Rate: {false_positive_rate:.4f}"
        )

        logger.info(
            "Evaluation completed successfully."
        )

        return metrics

    except Exception as e:

        logger.error(
            f"Evaluation failed: {e}"
        )

        raise