## Ranking Algorithm

* Overview

The ranking system generates ordered recommendations by sorting student-job compatibility scores.

It supports two ranking scenarios:

1. Student-based job ranking
2. Company-based candidate ranking

---

* Student Job Ranking

Purpose

Find the most suitable jobs for a selected student.

Workflow

Student ID
    |
    v
Filter matching records
    |
    v
Sort by match score
    |
    v
Return Top-K jobs

Algorithm

1. Select recommendations for the given student ID.
2. Sort jobs in descending order based on match score.
3. Return the top-K results.

Example:

Student: S0001

Rank  Job ID   Score
1     J004     42.02
2     J144     41.75
3     J074     41.66

---

* Candidate Ranking

Purpose

Find the best candidates for a selected job.

Workflow

Job ID
   |
   v
Filter candidate records
   |
   v
Sort by match score
   |
   v
Return Top-K candidates

Algorithm

1. Select candidates matching the job ID.
2. Sort candidates by compatibility score.
3. Return highest-ranked candidates.

Example:

Job: J001

Rank  Student ID   Score
1     S0274        36.77
2     S0125        36.76
3     S0523        36.75

---

* Ranking Criteria

The ranking score is generated using:

- Skill similarity
- Candidate profile attributes
- Job requirements

Higher scores indicate better alignment.

---

* Top-K Recommendation

The system uses Top-K ranking to:

- Reduce result size
- Show most relevant recommendations
- Improve user experience

Current configuration:

Top-K = 5

---

* Trade-offs

Score-Based Ranking

Advantages:

- Simple and explainable
- Fast sorting operation
- Easy to maintain

Limitations:

- Depends on quality of generated scores
- Does not learn ranking patterns automatically

---

* Error Handling

The ranking module handles:

- Invalid student IDs
- Invalid job IDs
- Empty recommendation results
- Missing score values

Failures are logged for debugging.

---

* Performance

The ranking operation is lightweight because similarity calculations are performed before ranking.

This reduces API response latency during recommendation requests.

---

* Future Improvements

Possible improvements:

- Learning-to-Rank models
- User feedback based ranking
- Personalized ranking models
- Neural embedding-based similarity

---

* Conclusion

The ranking algorithm provides efficient and explainable Top-K recommendations for both students and companies using compatibility scores.