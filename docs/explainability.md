## Explainability

* Overview

The explainability module provides human-readable reasons behind job and candidate recommendations.

Instead of only displaying a match score, the system explains why a recommendation was generated.

---

* Explanation Components

Each recommendation includes:

1. Match Score

Represents the compatibility between:

- Student skills
- Job requirements

Example:

Match Score: 42.02%

---

2. Matched Skills

Displays skills available in the student profile that are required by the job.

Example:

Matched Skills:
python
machine_learning
git

---

3. Missing Skills

Shows required job skills that are not present in the student profile.

Example:

Missing Skills:
aws
docker

---

4. Recommendation Strength

The score is converted into a recommendation category.

Example:

Strong Match
Good Match
Weak Match

---

* Explanation Workflow

Student Profile + Job Requirement
              |
              v
      Compare Skill Features
              |
              v
       Identify Matched Skills
              |
              v
       Identify Missing Skills
              |
              v
       Generate Explanation

---

* Why Explainability is Used

Explainability improves:

- User trust
- Decision transparency
- Debugging capability
- Understanding of recommendation results

Students can understand:

- Why a job was recommended
- Which skills match
- Which skills need improvement

Companies can understand:

- Why a candidate was ranked highly

---

* Implementation

The explanation module:

- Compares student skills with job-required skills.
- Calculates matched and missing skills.
- Generates a readable recommendation message.

File:

src/explain.py

---

* Edge Cases Handled

The module handles:

- Missing skill columns
- Empty skill values
- Unknown attributes
- Invalid input records

---

* Limitations

- Explanations are rule-based.
- They describe matching features but do not explain deeper model behavior.

---

* Conclusion

The explainability module makes the recommendation system transparent by converting numerical scores into understandable reasons for users.