# Student Database Explorer | Python & Pandas

## 📌 Project Overview

Student Database Explorer is a data analysis project developed using Python and Pandas to analyse student academic records. The project helps a college coordinator identify academic toppers, students with attendance shortages, and students who may require academic support.

Using a structured dataset of 40 student records, the project demonstrates data inspection, filtering, sorting, missing-value handling, statistical analysis, and data visualisation.

## 🎯 Objectives

- Analyse student academic performance.
- Identify students with attendance below 75%.
- Find students who are at academic risk.
- Rank students based on marks.
- Handle missing study-hour records accurately.
- Compare academic performance across branches.
- Generate meaningful reports and visualisations.

## 🛠️ Technologies Used

- **Python** – Programming language
- **Pandas** – Data manipulation and analysis
- **NumPy** – Numerical operations
- **Matplotlib** – Data visualisation
- **CSV** – Dataset storage

## 📂 Dataset Description

The dataset contains 40 student records and 9 columns.

| Column | Description |
|---|---|
| RollNo | Unique student roll number |
| Name | Student name |
| Branch | Academic department |
| Section | Student section |
| Attendance | Attendance percentage |
| Marks | Academic marks |
| StudyHours | Weekly study hours |
| Backlogs | Number of backlogs |
| Residence | Hosteller or Day Scholar |

**Missing Data Handling:** The value `-1` in StudyHours represents unrecorded information, not zero. It is converted into a missing value before calculating statistical summaries.

## ⚙️ Project Features

### 1. Data Inspection
- Read CSV files using Pandas.
- Examine dataset dimensions and column names.
- Check data types and sample records.
- Validate unique student identifiers.

### 2. Student Performance Analysis
- Identify the top five students based on marks.
- Find students with attendance below 75%.
- Identify at-risk students using attendance and backlog conditions.
- Preserve complete student records while filtering and sorting.

### 3. Missing Value Analysis
- Identify unrecorded study hours.
- Replace the `-1` sentinel with NaN.
- Calculate the average using available study-hour records.
- Compare mean and median marks.

### 4. Branch-wise Analysis
- Calculate average marks by branch.
- Calculate average attendance by branch.
- Compare student counts across branches.

### 5. Data Visualisation
- Visualise the distribution of student marks.
- Compare average marks across branches.
- Display the pass-mark threshold.

### 6. Independent Sprint – Attendance Appeals
- Identify students with attendance below 75%, marks of at least 60, and zero backlogs.
- Sort eligible students by marks in descending order.
- Classify students into Distinction, Pass and Fail.
- Calculate the proportion of each performance category.
- Export eligible student records into a separate CSV file.

## 📊 Output Files

| File | Description |
|---|---|
| `report_at_risk.csv` | Students identified as academically at risk |
| `report_branch_summary.csv` | Branch-wise performance summary |
| `report_class_overview.png` | Visual representation of class performance |
| `sprint_attendance_appeals.csv` | Eligible attendance appeal records |

## 🚀 How to Run the Project

**Step 1: Clone the repository**

```bash
git clone https://github.com/RuchithaMedikonda/student-database-explorer.git
```

**Step 2: Navigate to the project folder**

```bash
cd student-database-explorer
```

**Step 3: Install the required libraries**

```bash
pip install pandas numpy matplotlib
```

**Step 4: Generate the student dataset**

```bash
python generate_student_records.py
```

**Step 5: Run the main analysis**

```bash
python student_database_explorer.py
```

**Step 6: Run the independent sprint**

```bash
python project3_sprint.py
```

## 📚 Concepts Learned

- Pandas DataFrames and Series
- CSV file handling
- Boolean indexing and filtering
- Multiple conditions using AND (`&`)
- Sorting and ranking records
- Missing-value handling
- Descriptive statistics
- GroupBy operations
- Categorical data analysis
- Data visualisation
- Exporting analysis results

## 💡 Key Learning

This project demonstrates how Python and Pandas can transform raw student records into structured, meaningful information while maintaining data accuracy, handling missing values responsibly, and supporting evidence-based academic analysis.

## 👩‍💻 Author

**Medikonda Ruchitha**

GitHub: https://github.com/RuchithaMedikonda/student-database-explorer
