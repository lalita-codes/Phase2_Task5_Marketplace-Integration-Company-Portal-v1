## Company Portal

* Overview

The Company Portal helps recruiters identify suitable candidates for available job roles.

It ranks student profiles based on their compatibility with job requirements.

---

* Workflow

Job Requirement
       |
       v
Candidate Matching
       |
       v
Candidate Ranking
       |
       v
Top Candidates
       |
       v
Explanation Generation

---

* Features

1. Candidate Recommendation

The portal provides:

- Candidate IDs
- Job ID
- Match scores
- Eligibility status
- Recommendation explanations

Example:

Student ID : S0274
Job ID     : J001
Match Score: 36.77%
Eligible   : True

---

2. Candidate Ranking

Candidates are ranked using:

- Skill similarity
- Job requirement matching
- Candidate profile attributes

The system returns Top-K candidates with the highest scores.

---

3. Explainable Candidate Selection

Recruiters can understand:

- Matched candidate skills
- Missing skills
- Overall compatibility score
- Recommendation strength

This improves transparency during candidate selection.

---

* API Integration

Candidate recommendations are available through:

GET /recommend/candidates/<job_id>

Example:

GET /recommend/candidates/J001

Response contains:

- Student ID
- Job ID
- Match score
- Eligibility
- Explanation

---

* Marketplace Integration

The company dashboard is generated through:

GET /marketplace

It provides:

- Ranked candidates
- Candidate compatibility information
- Portal-specific results

---

* Edge Case Handling

The portal handles:

- Invalid job IDs
- Empty candidate results
- Missing candidate information
- Invalid API requests

---

* Error Handling

The system uses:

- Exception handling
- Logging mechanisms
- Validation checks

Execution details are stored in:

logs/execution.log

---

* Benefits

- Reduces manual candidate screening effort.
- Helps recruiters find suitable candidates quickly.
- Provides transparent ranking decisions.
- Supports automated candidate discovery.

---

* Limitations

- Ranking quality depends on available candidate data.
- Current approach is similarity-based and does not learn recruiter preferences.
- Additional feedback data can improve future ranking.

---

* Conclusion

The Company Portal provides an efficient and explainable candidate discovery system by combining matching, ranking, and marketplace workflows.