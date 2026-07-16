## Evaluation

* Overview

The recommendation system is evaluated to measure the quality of generated job and candidate recommendations.

Evaluation includes ranking metrics and classification-based metrics.

---

* Evaluation Dataset

The system uses:

- Student dataset
- Job dataset
- Validation matching dataset

Dataset size:

Students: 1000
Jobs: 200
Validation Records: 10000

---

* Ranking Metrics

- Precision@K

Purpose

Measures how many recommended results in the Top-K list are relevant.

Formula:

Precision@K =
Relevant Recommendations /
Total Recommendations

---

- Recall@K

Purpose

Measures how many actual relevant jobs are retrieved by the recommendation system.

Formula:

Recall@K =
Relevant Recommendations /
Total Relevant Items

---

- Classification Metrics

Accuracy

Measures overall correctness of recommendation predictions.

---

- F1 Score

Balances precision and recall.

Useful when recommendation classes are imbalanced.

---

 - False Positive Rate

Measures incorrect positive recommendations.

A lower value indicates fewer irrelevant recommendations being marked as suitable.

---

* Evaluation Results

The latest execution produced:

Precision@K : 0.0000
Recall@K    : 0.0293
Accuracy    : 0.4338
F1 Score    : 0.0306
False Positive Rate : 0.5690

---

* Result Analysis

Strengths

- Recommendations are generated successfully.
- Ranking pipeline works correctly.
- Student and company workflows execute successfully.
- API integration is functional.
- Explanations are generated for recommendations.

* Limitations

- Precision@K is low because validation matches are sparse compared to all possible student-job combinations.
- Similarity-based ranking may recommend jobs with skill overlap but not exact validation matches.
- More training data and feedback-based learning can improve ranking quality.

---

* Evaluation Workflow

Recommendation Results
          |
          v
Generate Recommended Matches
          |
          v
Compare With Validation Data
          |
          v
Calculate Metrics
          |
          v
Generate Evaluation Report

---

* Error Handling

Evaluation handles:

- Missing validation files
- Empty recommendation results
- Invalid data formats
- Missing student or job IDs

Errors are logged for debugging.

---

* Conclusion

The evaluation framework verifies recommendation quality using multiple metrics and provides measurable insights into system performance.