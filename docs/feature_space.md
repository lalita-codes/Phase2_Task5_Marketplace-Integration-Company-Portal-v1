## Feature Space

* Overview

The recommendation system represents student profiles and job requirements as feature vectors to calculate compatibility scores.

The feature space combines technical skills and candidate attributes.

---

* Student Features

Student profiles contain:

Technical Skills

Examples:

- Python
- Java
- C/C++
- SQL
- Machine Learning
- Deep Learning
- Data Analysis
- Statistics
- Cloud Technologies
- Docker
- Git

Profile Attributes

Additional features:

- CGPA
- Experience
- Aptitude score
- Communication score

---

* Job Features

Job profiles contain:

Required Skills

Examples:

- Python required
- Machine Learning required
- SQL required
- Cloud skills required

Job Attributes

Includes:

- Job role
- Company name
- Location
- Experience requirement

---

* Feature Representation

Skills are converted into numerical representations using:

TF-IDF Vectorization

TF-IDF converts text-based skill information into numerical vectors.

Advantages:

- Reduces importance of very common terms
- Highlights important skills
- Suitable for text-based matching

---

* Similarity Calculation

Cosine Similarity is used to measure similarity between:

- Student skill vector
- Job requirement vector

Formula:

similarity = (A · B) / (||A|| ||B||)

The similarity value is converted into a percentage match score.

---

* Hybrid Feature Scoring

The final recommendation score combines multiple features:

Final Score =
0.60 × Skill Similarity
+ 0.10 × CGPA Score
+ 0.10 × Experience Score
+ 0.10 × Aptitude Score
+ 0.10 × Communication Score

---

* Feature Selection Reason

Skills are given higher importance because job suitability mainly depends on technical compatibility.

Other attributes improve ranking by considering overall candidate profile quality.

---

* Handling Missing Features

The system handles:

- Missing skill columns
- Missing profile values
- Unknown job attributes

Default values and validation checks prevent failures.

---

* Conclusion

The feature space provides a structured representation of student abilities and job requirements, enabling explainable similarity-based recommendations.