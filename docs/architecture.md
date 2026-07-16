System Architecture

Overview

The Student Job Matching System follows a modular architecture where data processing, recommendation generation, ranking, explainability, evaluation, and API services are separated into independent modules.

The architecture supports:

- Student job recommendation
- Company candidate recommendation
- Job search and discovery
- Match explanation
- Marketplace workflow
- API-based access

---

High-Level Architecture

                 Student Data
                     |
                     |
                 Job Data
                     |
                     v
              Data Loading Layer
                     |
                     v
            Preprocessing Module
                     |
                     v
          Matching Recommendation Engine
                     |
        --------------------------------
        |              |               |
        v              v               v
   Job Ranking   Candidate Ranking   Search
        |              |               |
        --------------------------------
                     |
                     v
            Explainability Module
                     |
                     v
             Evaluation Module
                     |
                     v
              Flask API Layer

---

Main Components

1. Data Layer

Responsible for loading:

- Student profiles
- Job descriptions
- Validation matching data

Files:

- "data_loader.py"
- "students.csv"
- "jobs.csv"
- "validation_matches.csv"

---

2. Preprocessing Layer

Purpose:

- Cleans input data
- Handles missing values
- Converts skill information into comparable format

File:

- "preprocess.py"

---

3. Matching Engine

Purpose:

- Calculates student-job compatibility score.

Method used:

- TF-IDF vectorization
- Cosine similarity
- Profile attribute weighting

Final score combines:

- Skill similarity
- CGPA
- Experience
- Aptitude
- Communication score

File:

- "matcher.py"

---

4. Ranking Layer

Provides two ranking workflows:

Student Portal:

- Finds best jobs for a student.

Company Portal:

- Finds best candidates for a job.

Files:

- "rank_jobs.py"
- "rank_candidates.py"

Ranking is performed using descending match score.

---

5. Explainability Layer

Purpose:
Provides understandable reasons for recommendations.

Output includes:

- Match score
- Matched skills
- Missing skills
- Recommendation strength

File:

- "explain.py"

---

6. Marketplace Layer

Connects student and company workflows.

Provides:

- Student dashboard
- Company dashboard

File:

- "marketplace.py"

---

7. API Layer

Flask APIs expose system functionality:

Endpoints:

- "/recommend/jobs/<student_id>"
- "/recommend/candidates/<job_id>"
- "/search"
- "/marketplace"

File:

- "app.py"

---

Error Handling and Reliability

The system uses:

- Try-except blocks in modules
- Logging for failures and execution tracking
- Input validation
- Safe file saving utilities

Error logs are stored in:

logs/execution.log

---

Design Trade-offs

TF-IDF + Cosine Similarity

Advantages:

- Simple and interpretable
- Works well for skill matching
- Fast for medium-sized datasets

Limitations:

- Does not understand semantic meaning
- Requires good feature representation

---

Modular Design

Advantages:

- Easier testing and maintenance
- Individual modules can be improved independently

Trade-off:

- More files and initial setup complexity

---

Edge Case Handling

The system handles:

- Empty search queries
- Missing skill columns
- Invalid IDs
- Missing recommendation results
- API failures
- File loading errors

---

Deployment Flow

1. Load datasets
2. Generate recommendations
3. Rank results
4. Generate explanations
5. Evaluate performance
6. Serve results through Flask APIs

---

Conclusion

The architecture provides an end-to-end AI recommendation pipeline with separate modules for matching, ranking, explainability, evaluation, and API deployment.