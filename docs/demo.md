## Demo Guide

* Overview

This document explains how to demonstrate the Student Job Matching System.

The demo verifies:

- Recommendation generation
- Job ranking
- Candidate ranking
- Search functionality
- Explainability
- API responses
- Evaluation results

---

1. Environment Setup

Activate virtual environment:

.venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

---

2. Run Complete Pipeline

Execute:

python main.py

The system performs:

1. Data loading
2. Data preprocessing
3. Student-job matching
4. Job ranking
5. Candidate ranking
6. Explanation generation
7. Marketplace workflow
8. Evaluation

---

3. Student Recommendation Demo

Run Flask application:

python app.py

API:

GET /recommend/jobs/<student_id>

Example:

GET /recommend/jobs/S0001

Expected output:

Student ID : S0001
Job ID     : J004
Match Score: 42.02%
Eligible   : True

---

4. Company Candidate Demo

API:

GET /recommend/candidates/<job_id>

Example:

GET /recommend/candidates/J001

Expected output:

Student ID : S0274
Job ID     : J001
Match Score: 36.77%
Eligible   : True

---

5. Search Demo

API:

GET /search?query=<keyword>

Example:

GET /search?query=Python

Returns matching jobs based on:

- Job title
- Company name
- Skills
- Location

---

6. Marketplace Demo

API:

GET /marketplace?student_id=S0001&job_id=J001

Displays:

Student Dashboard

- Recommended jobs
- Match scores
- Eligibility

Company Dashboard

- Ranked candidates
- Compatibility scores

---

7. Explainability Demo

Each recommendation provides:

- Match score
- Matched skills
- Missing skills
- Recommendation strength

Example:

Match Score: 34.35%

Matched Skills:
java
machine_learning
docker

Missing Skills:
None

Recommendation:
Weak Match

---

8. Evaluation Demo

Evaluation metrics are generated automatically:

Precision@K
Recall@K
Accuracy
F1 Score
False Positive Rate

Output files:

outputs/metrics.txt
outputs/evaluation_report.txt
outputs/experiment_log.txt

---

9. Testing Demo

Run:

pytest tests/

Tests verify:

- API endpoints
- Search functionality
- Ranking modules
- Explainability
- Evaluation metrics

---

Edge Cases Demonstrated

The system handles:

- Invalid IDs
- Empty search requests
- Missing data fields
- API failures
- File loading errors

---

* Demo Evidence Checklist

For submission, capture:

- Terminal execution of "python main.py"
- Generated recommendation results
- Ranked jobs output
- Ranked candidates output
- Explanation output
- Evaluation metrics
- API endpoint responses
- Test execution results

---

* Conclusion

The demo validates the complete marketplace integration pipeline and shows how students and companies can use the recommendation system through both command-line execution and APIs.