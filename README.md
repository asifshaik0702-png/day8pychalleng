# Multi-Dimensional Academic Intelligence System

## Overview

This project is a Python-based academic performance analysis system designed to evaluate student records across multiple dimensions:

* Marks
* Attendance Percentage
* Assignment Scores

The system performs structured data generation, classification, statistical analysis, feature engineering, and pattern detection to provide meaningful academic insights.

---

## Features

### Student Data Generation

* Generates personalized student records based on register number rule
* Uses:

  * Lists
  * Tuples
  * Dictionaries
  * Sets
* Custom pseudo-random logic for compatibility

### Data Attributes

Each student record contains:

* Student ID
* Marks (0–100)
* Attendance Percentage (0–100)
* Assignment Score (0–50)
* Performance Index

---

## Classification Categories

Students are classified into:

* **At Risk** → Marks < 40 OR Attendance < 50
* **Average** → Marks 40–70
* **Good** → Marks 71–90
* **Top Performer** → Marks > 90 AND Attendance > 80

---

## Advanced Analysis

The system manually computes:

* Mean
* Median
* Standard Deviation
* Correlation between marks and attendance
* Marks normalization
* Performance consistency
* Attendance risk
* High achievement trends

---

## Custom Feature Engineering

### Performance Index Formula:

```python
performance_index = (marks * 0.6 + assignment * 0.4) * log(attendance + 1)
```

This formula combines academic performance, assignment strength, and attendance reliability.

---

## Personalization Rule

* Last digit of Register Number = 7
* Minimum students generated = `max(10, 7)` → 10 students

---

## System Insights

Possible final insights:

* Stable Academic System
* Moderate Performance
* Critical Attention Required

---

## Functions Implemented

* `generate_data()`
* `classify_students()`
* `analyze_data()`

---

## Technologies Used

* Python
* Math Module
* Custom Random Generator
* Data Structures
* Statistical Computation

---

## Learning Outcomes

* Applied Python in real-world academic analytics
* Improved understanding of:

  * Feature engineering
  * Data classification
  * Statistical analysis
  * Manual algorithm design
* Strengthened problem-solving using structured programming

---

## GitHub Usage

### Clone Repository

```bash
git clone <your-repo-link>
```

### Run Program

```bash
python day8.py
```

---

## Author

**Asif Shaik**

BTech CSE Student
Focused on Python, Data Structures, and High-Impact Software Development.
