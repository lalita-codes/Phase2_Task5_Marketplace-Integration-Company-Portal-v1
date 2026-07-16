Student Job Matching System - Project Report

1. Project Introduction

1.1 Overview

The Student Job Matching System is an AI-powered recommendation system designed to connect students with suitable job opportunities based on their skills, academic profile, and job requirements.

The system works as a two-sided marketplace:

- Students receive personalized job recommendations.
- Companies receive ranked candidate recommendations.

The system provides:

- Skill-based job matching
- Job ranking
- Candidate ranking
- Job search and discovery
- Explainable recommendations
- Evaluation of recommendation performance
- Marketplace workflow integration

---

2. Problem Statement

Traditional job searching platforms require students to manually search and apply for jobs. This process is time-consuming and may not effectively identify suitable opportunities.

Companies also face difficulty filtering large numbers of candidates.

The objective of this system is to automate the matching process by analyzing:

- Student skills
- Job requirements
- Academic attributes
- Candidate profile information

and recommending the most relevant matches.

---

3. Project Objectives

The main objectives are:

1. Develop an AI-based student-job matching system.

2. Generate personalized job recommendations for students.

3. Rank candidates according to job suitability.

4. Provide explainable recommendations.

5. Provide search functionality for job discovery.

6. Evaluate recommendation performance using ranking and classification metrics.

7. Integrate student and company marketplace workflows.

---

4. System Architecture

The system follows the following pipeline:

              Student Dataset
                    |
                    |
                    v
             Data Preprocessing
                    |
                    |
                    v
          Skill Feature Processing
                    |
                    |
                    v
          TF-IDF Feature Extraction
                    |
                    |
                    v
       Cosine Similarity Calculation
                    |
                    |
                    v
          Hybrid Match Score
                    |
        +-----------+------------+
        |                        |
        v                        v
 Job Ranking             Candidate Ranking
        |                        |
        +-----------+------------+
                    |
                    v
          Explanation Generation
                    |
                    v
             Evaluation Module
                    |
                    v
          Marketplace Dashboard

The architecture separates each responsibility into independent modules:

- Data loading
- Preprocessing
- Matching
- Ranking
- Explanation
- Evaluation
- API layer

---

5. Dataset Description

The system uses two main datasets:

5.1 Student Dataset

Contains candidate information:

Examples:

- Student ID
- Technical skills
- CGPA
- Experience
- Aptitude score
- English score

Dataset size:

Students: 1000

---

5.2 Job Dataset

Contains job information:

Examples:

- Job ID
- Company name
- Job role
- Required skills
- Location
- Eligibility requirements

Dataset size:

Jobs: 200

---

5.3 Validation Dataset

Used for evaluation.

Contains:

- Student-job actual matches

Dataset size:

Validation records: 10000

---

6. Data Preprocessing

Before matching, raw data is processed.

Steps performed:

6.1 Data Cleaning

The system handles:

- Missing values
- Incorrect formats
- Duplicate records

---

6.2 Skill Normalization

Skills are converted into a consistent format.

Example:

Before:

Python, PYTHON, python

After:

python

This improves matching accuracy.

---

6.3 Feature Preparation

Student and job skill information is converted into machine-readable features.

Processed output:

Student Skill Vector

[python, sql, machine_learning, git]


Job Requirement Vector

[python, machine_learning, docker, aws]

---

7. Feature Engineering

Feature engineering converts raw student and job information into meaningful features that can be compared by the recommendation system.

The major features used are:

7.1 Skill Features

Technical and non-technical skills are considered.

Examples:

- Python
- Java
- SQL
- Machine Learning
- Deep Learning
- Data Analysis
- Cloud Technologies
- Communication
- Problem Solving

Skills are represented as binary indicators.

Example:

Skill| Student
Python| 1
SQL| 1
Java| 0
Machine Learning| 1

---

7.2 Profile Features

Additional candidate attributes are considered:

- CGPA
- Experience
- Aptitude score
- English communication score

These features improve recommendation quality by considering overall candidate suitability.

---

8. Matching Algorithm

The system uses a hybrid recommendation approach.

The matching process consists of two stages:

1. Skill similarity calculation
2. Profile-based score adjustment

---

8.1 TF-IDF Vectorization

Purpose

TF-IDF converts textual skill information into numerical vectors.

Student skills and job requirements are converted into vector representations.

Example:

Student:

python machine_learning sql git

Job:

python machine_learning docker aws

After TF-IDF transformation:

Student Vector = [0.4, 0.5, 0.3, 0.2]

Job Vector = [0.5, 0.4, 0.1, 0.6]

---

Why TF-IDF was chosen

Advantages:

- Suitable for text-based skill matching
- Easy to interpret
- Requires less computational power
- Works effectively for structured skill descriptions

Trade-off:

TF-IDF does not understand semantic meaning.

Example:

Artificial Intelligence

and

AI

may be treated as different terms.

---

8.2 Cosine Similarity

Cosine similarity measures the similarity between student and job vectors.

Formula:

Similarity =
(A . B) / (||A|| ||B||)

The output is converted into a percentage score.

Example:

Cosine Similarity = 0.42

Match Score = 42%

---

Why Cosine Similarity was chosen

Advantages:

- Works well with sparse text vectors
- Independent of vector length
- Fast calculation
- Easy to explain to users

Trade-off:

It mainly measures feature overlap and does not capture deeper relationships.

---

8.3 Hybrid Match Score

The final score combines multiple candidate attributes.

Formula:

Final Score =

0.60 × Skill Similarity

+

0.10 × CGPA Score

+

0.10 × Experience Score

+

0.10 × Aptitude Score

+

0.10 × English Score

---

Why Hybrid Scoring was selected

Skill matching alone may not identify the best candidate.

For example:

Candidate A:

- Strong technical skills
- Low academic score

Candidate B:

- Good skills
- Better academic profile
- Good aptitude

A hybrid approach balances multiple factors.

Advantages:

- Better candidate representation
- More realistic ranking
- Supports company requirements

Trade-off:

Weight selection affects final recommendations.

Changing weights may change ranking results.

---

9. Ranking Algorithm

The system provides two ranking mechanisms.

9.1 Student Job Ranking

Purpose:

Find the best jobs for a student.

Process:

1. Select student ID.
2. Filter all jobs for that student.
3. Sort using match score.
4. Return top K jobs.

Example:

Input:

Student ID: S0001
Top K: 5

Output:

Job ID| Score
J004| 42.02
J144| 41.75
J074| 41.66
J085| 41.23
J042| 40.65

---

9.2 Company Candidate Ranking

Purpose:

Find suitable candidates for a job.

Process:

1. Select job ID.
2. Compare all students.
3. Sort candidates based on match score.
4. Return top K candidates.

Example:

Input:

Job ID: J001

Output:

Student ID| Score
S0274| 36.77
S0125| 36.76
S0523| 36.75
S0495| 36.74
S0201| 36.72

---

10. Ranking Method Selection

A simple sorting-based ranking method was selected.

Reasons:

- Recommendation scores are already calculated.
- Sorting provides fast retrieval.
- Easy to explain.
- Suitable for marketplace applications.

Trade-off:

Advanced ranking algorithms such as Learning-to-Rank could improve performance but require:

- More training data
- More complex implementation
- Additional model maintenance

---

11. Recommendation Eligibility

The system also provides eligibility information.

Example:

Match Score: 42.02%

Eligibility:
True

Eligibility can be extended with additional rules:

- Minimum CGPA
- Required skills
- Experience requirements

---
12. Explainability Module

12.1 Purpose

The explainability module improves transparency by explaining why a student-job match was recommended.

Instead of only showing a match score, the system provides:

- Matched skills
- Missing skills
- Match score
- Recommendation strength
- Reason for recommendation

---

12.2 Explanation Generation Process

The explanation module compares:

Student skills

with

Job required skills

Example:

Student skills:

python
machine_learning
sql
git

Job requirements:

python
machine_learning
docker
git

Generated explanation:

Match Score: 85%

Matched Skills:
python
machine_learning
git

Missing Skills:
docker

Recommendation:
Strong Match

---

12.3 Why Explainability Was Added

Advantages:

- Builds user trust
- Helps students understand missing skills
- Helps companies understand candidate selection
- Makes AI decisions interpretable

Trade-off:

Generating detailed explanations adds additional processing time compared to only returning scores.

---

13. Marketplace Integration

The system provides two marketplace workflows.

13.1 Student Marketplace Portal

Purpose:

Help students discover suitable jobs.

Workflow:

Student Login
      |
      v
Student Profile
      |
      v
Recommendation Engine
      |
      v
Ranked Jobs
      |
      v
Match Explanation

Output:

- Recommended jobs
- Match scores
- Eligibility
- Explanation

Example:

Student ID: S0001

Recommended Job:
J004

Score:
42.02%

Portal:
Student Marketplace Portal

---

13.2 Company Marketplace Portal

Purpose:

Help companies identify suitable candidates.

Workflow:

Company Selects Job
          |
          v
Candidate Ranking
          |
          v
Top Candidates
          |
          v
Candidate Explanation

Output:

- Candidate ID
- Match score
- Eligibility
- Recommendation explanation

---

14. API Implementation

The system exposes REST APIs using Flask.

14.1 Home API

Endpoint:

GET /

Purpose:

Checks API availability.

Response:

{
 "message":
 "Task 5 Marketplace Integration API is running"
}

---

14.2 Student Job Recommendation API

Endpoint:

GET /recommend/jobs/<student_id>

Example:

GET /recommend/jobs/S0001

Returns:

[
 {
  "student_id":"S0001",
  "job_id":"J004",
  "match_score":42.02,
  "explanation":"Strong Match"
 }
]

---

14.3 Candidate Recommendation API

Endpoint:

GET /recommend/candidates/<job_id>

Example:

GET /recommend/candidates/J001

Returns ranked candidates.

---

14.4 Search API

Endpoint:

GET /search?query=Python

Purpose:

Allows users to search jobs using keywords.

Supported search fields:

- Job title
- Company name
- Location
- Skills

---

15. Error Handling

The system includes multiple error handling mechanisms to improve reliability.

15.1 Data Loading Error Handling

Handled scenarios:

- Missing CSV files
- Incorrect paths
- Empty datasets

Implementation:

- Try-except blocks
- Logging failures
- Preventing application crashes

Example log:

Failed to load dataset

---

15.2 API Error Handling

Each API endpoint handles exceptions.

Examples:

Invalid student:

Student ID not found

Invalid job:

Job ID not found

Recommendation failure:

Recommendation system unavailable

---

15.3 Output File Handling

The system safely handles:

- Output directory creation
- CSV generation
- File writing errors

Generated outputs:

outputs/
    ranked_jobs.csv
    ranked_candidates.csv
    explanations.csv

---

15.4 Logging

Logging is implemented using Python logging.

Stored file:

logs/execution.log

Logs capture:

- Application start
- Dataset loading
- Matching completion
- Ranking execution
- Evaluation results
- Errors

---

16. Edge Case Handling

16.1 Empty Search Query

Input:

/search?query=

Handling:

Returns:

Search query is required

---

16.2 No Search Results

If no jobs match the keyword:

Response:

No matching jobs found

---

16.3 Missing Skills

If student or job skill information is incomplete:

Handling:

- Missing skills are identified
- Explanation is generated
- System continues execution

---

16.4 Invalid Student or Job IDs

Example:

/recommend/jobs/S9999

Handling:

- Exception captured
- Error returned through API

---

16.5 Empty Recommendation Results

If matching fails:

Handling:

- System logs the failure
- Prevents application crash

---

17. Testing and Validation

The system uses PyTest for module validation.

Command:

pytest tests/

Tested components:

Module| Validation
Rank Jobs| Correct sorting
Rank Candidates| Candidate ordering
Search| Keyword retrieval
Explainability| Explanation generation
Metrics| Evaluation calculations
API| Endpoint response

Testing improves reliability and ensures individual modules work correctly.

---

18. Evaluation Strategy

The recommendation system is evaluated using validation data containing actual student-job relationships.

Evaluation is performed to measure:

- Recommendation relevance
- Retrieval capability
- Prediction correctness
- Error rate

Dataset used for evaluation:

Students Evaluated : 1000
Jobs Available     : 200
Validation Records : 10000

---

19. Evaluation Metrics

19.1 Precision@K

Definition

Precision@K measures how many recommended items in the top K results are actually relevant.

Formula:

Precision@K =

Relevant Recommendations in Top K
---------------------------------
Total Recommendations in Top K

Purpose:

Measures recommendation accuracy.

---

19.2 Recall@K

Definition

Recall@K measures how many actual relevant jobs were successfully retrieved.

Formula:

Recall@K =

Relevant Recommendations Retrieved
---------------------------------
Total Relevant Recommendations

Purpose:

Measures the ability to find suitable opportunities.

---

19.3 Accuracy

Measures the overall correctness of recommendation classification.

Formula:

Accuracy =

Correct Predictions
-------------------
Total Predictions

---

19.4 F1 Score

F1 score balances:

- Precision
- Recall

Formula:

F1 =

2 × Precision × Recall
----------------------
Precision + Recall

---

19.5 False Positive Rate

Measures incorrect recommendations.

A high false positive rate means unsuitable jobs are recommended.

---

20. Evaluation Results

The system evaluation produced the following results:

Metric| Result
Precision@K| 0.0000
Recall@K| 0.0293
Accuracy| 0.4338
F1 Score| 0.0306
False Positive Rate| 0.5690

---

21. Result Analysis

Precision@K

Result:

0.0000

Observation:

The top recommended jobs did not overlap with the validation matches.

Possible reasons:

- Validation data distribution differs from generated similarity ranking.
- Skill similarity may not fully represent real hiring decisions.
- Dataset may contain hidden preferences not available as features.

---

Recall@K

Result:

0.0293

Observation:

The system retrieves a small portion of actual relevant jobs.

Improvement opportunities:

- Add more user interaction data.
- Improve feature representation.
- Use semantic embeddings.

---

Accuracy

Result:

0.4338

Observation:

The recommendation classification performance is affected by imbalance between suitable and unsuitable matches.

---

F1 Score

Result:

0.0306

Observation:

The low F1 score indicates that improving recommendation relevance is required for production-level deployment.

---

22. Performance Evaluation

Recommendation Generation

The system generates:

Total Recommendations:

200000

Calculation:

1000 Students × 200 Jobs

= 200000 possible matches

---

Ranking Performance

Example:

Student:

S0001

Top recommendations:

Job ID| Match Score
J004| 42.02
J144| 41.75
J074| 41.66
J085| 41.23
J042| 40.65

---

Search Latency

Observed latency:

0.0115 seconds

This indicates that job search and ranking operations are computationally efficient.

---

23. Trade-offs

23.1 Simplicity vs Accuracy

Chosen Approach:

TF-IDF + Cosine Similarity

Advantages:

- Easy implementation
- Fast execution
- Explainable output

Disadvantages:

- Limited semantic understanding

Alternative:

Transformer embeddings

Advantages:

- Better semantic matching

Disadvantages:

- Requires more computation
- More complex deployment

---

23.2 Rule-Based Eligibility vs Machine Learning Eligibility

Current approach:

Rule-based eligibility checking.

Advantages:

- Transparent
- Easy to modify

Disadvantages:

- Cannot automatically learn hiring patterns

---

23.3 Performance vs Complexity

The current system prioritizes:

- Fast recommendations
- Explainability
- Simple deployment

Advanced models may improve accuracy but increase:

- Training requirements
- Maintenance complexity
- Infrastructure cost

---

24. Limitations

24.1 Limited Semantic Understanding

TF-IDF depends on exact skill words.

Example:

Machine Learning

and

ML

may not be treated as the same.

---

24.2 Cold Start Problem

New students or new jobs with limited information may receive less accurate recommendations.

---

24.3 Dataset Dependency

Recommendation quality depends on:

- Dataset quality
- Available features
- Validation data

---

24.4 Limited User Feedback

The current system does not use:

- Application history
- User clicks
- Accepted/rejected recommendations

---

26. Conclusion

The Student Job Matching System provides an end-to-end AI recommendation workflow for connecting students and companies.

The system successfully implements:

- Skill-based matching
- Hybrid ranking
- Student job recommendations
- Candidate recommendations
- Search functionality
- Explainable recommendations
- Marketplace workflow
- API deployment
- Automated testing
- Performance logging

The project demonstrates how AI-based recommendation systems can simplify job discovery while maintaining transparency through explainable outputs.