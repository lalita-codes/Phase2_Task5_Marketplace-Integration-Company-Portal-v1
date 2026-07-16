##  API Contract

* Overview

The Student Job Matching System provides REST APIs using Flask.

The APIs support:

- Student job recommendations
- Company candidate recommendations
- Job search
- Marketplace dashboard access

---

1. Home API

Endpoint

GET /

Purpose

Checks whether the API service is running.

Response Example

{
  "message": "Task 5 Marketplace Integration API is running"
}

---

2. Student Job Recommendation API

Endpoint

GET /recommend/jobs/<student_id>

Purpose

Returns the best matching jobs for a selected student.

Example Request

GET /recommend/jobs/S0001

Response

Returns:

- Student ID
- Job ID
- Match score
- Explanation

Example:

[
 {
   "student_id": "S0001",
   "job_id": "J004",
   "match_score": 42.02,
   "explanation": "Strong Match"
 }
]

---

3. Candidate Recommendation API

Endpoint

GET /recommend/candidates/<job_id>

Purpose

Returns suitable candidates for a selected job.

Example Request

GET /recommend/candidates/J001

Response

Contains:

- Student ID
- Job ID
- Match score
- Eligibility
- Explanation

---

4. Search API

Endpoint

GET /search?query=<keyword>

Purpose

Allows users to search available jobs.

Example Request

GET /search?query=Python

Response

Returns matching jobs:

- Job ID
- Company name
- Job role
- Location
- Application deadline

---

5. Marketplace Dashboard API

Endpoint

GET /marketplace

Purpose

Provides combined marketplace information.

Returns:

- Student dashboard
- Company dashboard

---

Request Parameters

Parameter| Description
student_id| Unique student identifier
job_id| Unique job identifier
top_k| Number of recommendations

Example:

/recommend/jobs/S0001?top_k=5

---

* Error Handling

The API handles:

- Invalid student IDs
- Invalid job IDs
- Empty search queries
- Missing recommendation data
- Internal processing errors

Errors are returned as JSON responses.

Example:

{
 "error": "Recommendation system unavailable"
}

---

* Performance Considerations

- Recommendation results are generated once during API initialization.
- Ranking is performed on existing results.
- Logging is enabled for monitoring failures.

---

* Security Considerations

Current implementation includes:

- Input validation
- Exception handling
- Controlled API responses

Future improvements:

- Authentication
- Authorization
- Rate limiting

---

* Conclusion

The API contract provides a clear interface between the recommendation engine and external users such as students, companies, and marketplace applications.