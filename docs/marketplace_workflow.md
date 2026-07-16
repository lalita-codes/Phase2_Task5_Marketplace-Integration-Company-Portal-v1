Marketplace Workflow

Overview

The Marketplace Workflow connects students looking for jobs and companies searching for suitable candidates.

The workflow contains two main portals:

1. Student Marketplace Portal
2. Company Marketplace Portal

---

Student Marketplace Workflow

Flow

Student Profile
       |
       v
Skill Matching Engine
       |
       v
Job Ranking
       |
       v
Top Job Recommendations
       |
       v
Explanation Generation

Process

1. Student profile is loaded from the dataset.
2. Student skills are compared with job requirements.
3. Match scores are generated.
4. Jobs are ranked based on score.
5. Top-K jobs are displayed with explanations.

Output Example

Student ID : S0001
Job ID     : J004
Match Score: 42.02%
Eligible   : True

---

Company Marketplace Workflow

Flow

Job Requirement
       |
       v
Candidate Matching Engine
       |
       v
Candidate Ranking
       |
       v
Top Candidates
       |
       v
Explanation Generation

Process

1. Company selects a job.
2. Student profiles are compared with job requirements.
3. Candidates are ranked using match scores.
4. Top candidates are displayed.

Output Example

Student ID : S0274
Job ID     : J001
Match Score: 36.77%
Eligible   : True

---

Marketplace API Integration

The workflow is exposed through Flask APIs.

Student Job Recommendation

Endpoint:

GET /recommend/jobs/<student_id>

Example:

GET /recommend/jobs/S0001

Returns:

- Job ID
- Match score
- Eligibility
- Explanation

Company Candidate Recommendation

Endpoint:

GET /recommend/candidates/<job_id>

Example:

GET /recommend/candidates/J001

Returns:

- Student ID
- Match score
- Eligibility
- Explanation

Combined Marketplace Dashboard

Endpoint:

GET /marketplace

Provides:

- Student dashboard
- Company dashboard

---

Edge Cases Handled

The workflow handles:

- Invalid student or job IDs
- Empty recommendation results
- Missing dataset values
- API request failures
- Search requests without keywords

---

Error Handling

Reliability is maintained using:

- Exception handling in workflow modules
- Logging of execution status
- Safe output file generation

Execution logs are stored in:

logs/execution.log

---

Benefits

- Provides personalized job discovery for students.
- Helps companies identify suitable candidates.
- Creates an explainable recommendation process.
- Supports API-based integration.

---

Limitations

- Matching quality depends on available profile and job information.
- TF-IDF cannot capture advanced semantic relationships.
- Performance may require optimization for very large datasets.

---

Conclusion

The marketplace workflow provides an end-to-end connection between students and companies by combining recommendation, ranking, explainability, and API services.