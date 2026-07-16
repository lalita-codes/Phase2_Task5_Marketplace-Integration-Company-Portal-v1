## Student Job Matching Marketplace Integration System

1. Project Overview

The Student Job Matching System is an AI-based recommendation platform that connects students with suitable job opportunities and helps companies find suitable candidates.

The system provides:

- Student job recommendations
- Company candidate recommendations
- Job search and discovery
- Match explanations
- Ranking and evaluation
- Marketplace API integration

---

2. Key Features

Student Marketplace Portal

Students receive ranked job recommendations based on:

- Skills
- CGPA
- Experience
- Aptitude
- Communication score

Output:

- Student ID
- Job ID
- Match Score
- Eligibility
- Explanation

Example:

Student ID : S0001
Job ID     : J004
Match Score: 42.02%
Eligible   : True

---

Company Marketplace Portal

Companies can search suitable candidates for a job.

Output:

- Student ID
- Job ID
- Match Score
- Eligibility
- Explanation

Example:

Student ID : S0274
Job ID     : J001
Match Score: 36.77%
Eligible   : True

---

Search and Discovery

Users can search jobs using keywords.

Example:

GET /search?query=Python

Search supports:

- Job role
- Company name
- Location
- Skills

---

3. System Workflow

Student Dataset
        |
        v
Data Preprocessing
        |
        v
Skill Feature Generation
        |
        v
TF-IDF Vectorization
        |
        v
Cosine Similarity
        |
        v
Hybrid Match Score
        |
        +----------------+
        |                |
        v                v
 Job Ranking     Candidate Ranking
        |
        v
 Explanation Generation
        |
        v
 Marketplace APIs
        |
        v
 Evaluation

---

4. Recommendation Approach

The system uses a hybrid ranking approach.

Final score:

60% Skill Similarity
10% CGPA
10% Experience
10% Aptitude
10% English Score

Skill similarity receives higher importance because technical compatibility is the main factor in job matching.

---

5. Technologies Used

Programming Language

- Python

Libraries

- Pandas
- NumPy
- Scikit-learn
- Flask
- PyTest
- PyYAML
- Joblib

Techniques

- TF-IDF Vectorization
- Cosine Similarity
- Ranking Algorithms
- Recommendation Evaluation

---
---

5. Project Structure

Phase2_Task5_Marketplace_Integration/

│
├── app.py
├── main.py
│
├── config/
│   └── config.yaml
│
├── data/
│   ├── students.csv
│   ├── jobs.csv
│   └── validation_matches.csv
│
├── src/
│   ├── __init__.py
│   ├── matcher.py
│   ├── rank_jobs.py
│   ├── rank_candidates.py
│   ├── search.py
│   ├── explain.py
│   ├── evaluate.py
│   ├── metrics.py
│   ├── preprocess.py
│   ├── data_loader.py
│   ├── company_portal.py
│   ├── marketplace.py
│   ├── student_portal.py
│   ├── utils.py
│   └── logger.py
│
├── tests/
│   ├── __init__.py
│   ├── test_api.py
│   ├── test_search.py
│   ├── test_rank_jobs.py
│   ├── test_rank_candidates.py
│   ├── test_explain.py
│   └── test_metrics.py
│
├── outputs/
│   ├── ranked_jobs.csv
│   ├── ranked_candidates.csv
│   ├── search_result.csv
│   ├── explanations.csv
│   ├── metrics.txt
│   ├── evaluation_report.txt
│   ├── company_jobs.csv
│   ├── marketplace_results.csv
│   ├── student_dashboard.csv
│   └── experiment_log.txt
│
├── logs/
│   └── execution.log
│
├── models/
│   └── vectorizer.pkl
│
├── docs/
│   ├── api_contract.md
│   ├── architecture.md
│   ├── demo.md
│   ├── evaluation.md
│   ├── explainability.md
│   ├── feature_space.md
│   ├── edge_cases.md
│   ├── project_report.md
│   ├── ranking_algorithm.md
│   ├── marketplace_workflow.md
│   ├── student_portal.md
│   └── company_portal.md
│
├── .gitignore
├── requirements.txt
├── README.md
└── report.md

---

7. Running the Project

Create virtual environment:

python -m venv .venv

Activate:

.venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Run complete pipeline:

python main.py

Run API:

python app.py

---

8. API Endpoints

Home API

GET /

Student Job Recommendation

GET /recommend/jobs/<student_id>

Example:

GET /recommend/jobs/S0001

Company Candidate Recommendation

GET /recommend/candidates/<job_id>

Example:

GET /recommend/candidates/J001

Search Jobs

GET /search?query=Python

Marketplace Dashboard

GET /marketplace?student_id=S0001&job_id=J001

---

9. Execution Results

Dataset:

Students              : 1000
Jobs                  : 200
Validation Matches    : 10000

Generated recommendations:

1000 × 200 = 200000 recommendations

Sample student recommendation:

Top Jobs For Student S0001

J004   42.02
J144   41.75
J074   41.66
J085   41.23
J042   40.65

Sample company recommendation:

Top Candidates For Job J001

S0274  36.77
S0125  36.76
S0523  36.75

---

10. Testing

The system is tested using PyTest.

Run:

pytest tests/

Validated components:

- API endpoints
- Job ranking
- Candidate ranking
- Search functionality
- Explanation generation
- Evaluation metrics

---

11. Generated Outputs

The system generates:

outputs/

outputs/
   ├── ranked_jobs.csv
   ├── ranked_candidates.csv
   ├── search_result.csv
   ├── explanations.csv
   ├── metrics.txt
   ├── evaluation_report.txt
   ├── company_jobs.csv
   ├── marketplace_results.csv
   ├── student_dashboard.csv
   └── experiment_log.txt

Logs:

logs/execution.log

---

12. Conclusion

The Student Job Matching System provides an end-to-end AI marketplace solution combining:

- Recommendation
- Ranking
- Search
- Explainability
- API deployment
- Evaluation
- Logging

The system supports both students and companies through automated job matching and candidate discovery