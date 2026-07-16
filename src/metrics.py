"""
Metrics Module

Purpose:
- Provides evaluation metrics for recommendation and verification.

Primary Ranking Metrics:
- Precision@K
- Recall@K

Additional Verification Metrics:
- Accuracy
- False Positive Rate
- F1 Score
"""

from src.logger import setup_logger


logger = setup_logger()

def precision_at_k(recommended_jobs, relevant_jobs, k=5):
    """
    Calculate Precision@K.

    Supports multiple students.

    Formula:
    Relevant jobs in top K / K
    """
    
    try:

        precision_scores = []


        for student_id in recommended_jobs:

            top_k = recommended_jobs[student_id][:k]

            actual_jobs = relevant_jobs.get(
                student_id,
                []
            )


            if len(top_k) == 0:
                continue


            relevant_count = len(
                set(top_k) &
                set(actual_jobs)
            )


            precision_scores.append(
                relevant_count / k
            )


            if len(precision_scores) == 0:
                return 0.0


            return round(
                sum(precision_scores) /
                len(precision_scores),
                4
            )
    except Exception as e:
        logger.error(
                f"Precision@K calculation failed: {e}"
        )
        return 0.0



def recall_at_k(recommended_jobs, relevant_jobs, k=5):
    """
    Calculate Recall@K.

    Supports multiple students.

    Formula:
    Relevant jobs in top K / Total relevant jobs
    """

    recall_scores = []


    for student_id in recommended_jobs:

        top_k = recommended_jobs[student_id][:k]

        actual_jobs = relevant_jobs.get(
            student_id,
            []
        )


        if len(actual_jobs) == 0:
            continue


        relevant_count = len(
            set(top_k) &
            set(actual_jobs)
        )


        recall_scores.append(
            relevant_count /
            len(actual_jobs)
        )


    if len(recall_scores) == 0:
        return 0.0


    return round(
        sum(recall_scores) /
        len(recall_scores),
        4
    )   

def calculate_accuracy(y_true, y_pred):
    """
    Calculate accuracy.
    
    """

    try:
        if len(y_true) != len(y_pred):
            raise ValueError(
                "y_true and y_pred length mismatch"
            )

        if len(y_true) == 0:
            return 0.0

        correct = sum(
            actual == predicted
            for actual, predicted
            in zip(y_true, y_pred)
        )

        return round(
            correct / len(y_true),
            4
        )
    
    except Exception as e:
        logger.error(
            f"Accuracy calculation failed: {e}"
        )
        return 0.0



def calculate_false_positive_rate(y_true, y_pred):
    """
    Calculate False Positive Rate.

    FPR = FP / (FP + TN)
    
    """
    try:

        if len(y_true) != len(y_pred):
            raise ValueError(
                "y_true and y_pred length mismatch"
            )

        false_positive = 0
        true_negative = 0


        for actual, predicted in zip(
            y_true,
            y_pred
        ):

            if actual == 0 and predicted == 1:
                false_positive += 1

            elif actual == 0 and predicted == 0:
                true_negative += 1


        denominator = (
            false_positive +
            true_negative
        )


        if denominator == 0:
            return 0.0


        return round(
            false_positive /
            denominator,
            4
        )

    except Exception as e:
        logger.error(
            f"Metric calculation failed: {e}"
        )
        return 0.0


def calculate_f1(y_true, y_pred):
    """
    Calculate F1 Score.

    F1 = 2 * Precision * Recall /
         (Precision + Recall)
    """

    true_positive = 0
    false_positive = 0
    false_negative = 0


    for actual, predicted in zip(
        y_true,
        y_pred
    ):

        if actual == 1 and predicted == 1:
            true_positive += 1

        elif actual == 0 and predicted == 1:
            false_positive += 1

        elif actual == 1 and predicted == 0:
            false_negative += 1


    if (
        true_positive +
        false_positive
    ) == 0:

        precision = 0.0

    else:

        precision = (
            true_positive /
            (
                true_positive +
                false_positive
            )
        )


    if (
        true_positive +
        false_negative
    ) == 0:

        recall = 0.0

    else:

        recall = (
            true_positive /
            (
                true_positive +
                false_negative
            )
        )


    if precision + recall == 0:
        return 0.0


    return round(
        2 *
        precision *
        recall /
        (
            precision +
            recall
        ),
        4
    )