# University Course Ontology

## Description

This project represents a simple ontology for a university academic system using Python. The ontology models key university entities such as students, lecturers, courses, departments, and classrooms, together with the relationships that exist between them.

## Ontology Concepts

* Students
* Lecturers
* Courses
* Departments
* Classrooms
* Course Levels

## Relationships

* Student enrolled in Course
* Lecturer teaches Course
* Course belongs to Department
* Course has prerequisite
* Course taught in Classroom

## Sample Courses Included

* APT3010 – Introduction to Artificial Intelligence
* SWE3040 – Software Engineering Process
* SFE4015 – Software Configuration Management
* APT3040 – Database Systems
* CSC1010 – Introduction to Computing

## Reasoning Functions

The system can answer the following questions:

1. Which courses is a student enrolled in?
2. Which lecturer teaches a course?
3. Which courses belong to a department?
4. Which students are taking a specific course?
5. Can a student take a course based on prerequisites?

## How to Run

Open a terminal in the project folder and run:

```bash
python ontology_lab.py
```

## Project Structure

```text
kbs-ontology-lab/
│
├── ontology_lab.py
├── README.md
└── screenshots/
```

## Author

Pauline Sindayo Lengoiboni

## Course

APT3020 – Knowledge Based Systems Lab
