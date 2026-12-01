# Semester GPA & Cumulative CGPA Calculator

A Python desktop application built with **Tkinter** that calculates semester-wise GPA and overall cumulative CGPA from course marks and credit hours.

## Features

- Create multiple semesters.
- Add multiple courses to each semester.
- Enter a course code, credit hours, and marks for each course.
- Automatically convert marks into letter grades and grade points.
- Calculate GPA separately for every semester.
- Calculate cumulative CGPA across all entered semesters using credit-weighted results.
- Validate course codes, credits, and marks.
- Use a scrollable interface for entering courses and semesters.

## Technologies Used

- Python 3
- Tkinter (`tkinter` and `tkinter.messagebox`)
- Python dictionaries
- Object-oriented programming

## Grading Scale

The application currently uses this grading scale:

| Marks | Letter Grade | Grade Point |
|---:|:---:|---:|
| 80–100 | A+ | 4.00 |
| 75–less than 80 | A | 3.75 |
| 70–less than 75 | A- | 3.50 |
| 65–less than 70 | B+ | 3.25 |
| 60–less than 65 | B | 3.00 |
| 55–less than 60 | B- | 2.75 |
| 50–less than 55 | C+ | 2.50 |
| 45–less than 50 | C | 2.25 |
| 40–less than 45 | D | 2.00 |
| 0–less than 40 | F | 0.00 |

> **Note:** This is the grading scale configured in the code. Check your university's official grading policy before relying on the results.

## GPA and CGPA Formulas

### Semester GPA

The GPA for a semester is calculated using the credit-weighted average of the courses in that semester:

\[
GPA = \frac{\sum (Course\ Credit \times Course\ Grade\ Point)}{\sum Course\ Credits}
\]

### Cumulative CGPA

The cumulative CGPA is calculated across all courses entered for all semesters:

\[
CGPA = \frac{\sum (Course\ Credit \times Course\ Grade\ Point)}{\sum Credits\ Across\ All\ Semesters}
\]

This is equivalent to weighting each semester GPA by that semester's total credits. It is **not** a simple average of semester GPAs when semester credit totals differ.

## Requirements

- Python 3.x
- Tkinter (usually included with standard Python installations; on some Linux distributions it may need to be installed separately)

No third-party Python packages are required.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/mmhriad/Semester-GPA-CGPA-Calculator.git
```

### 2. Open the project folder

```bash
cd Semester-GPA-CGPA-Calculator
```

### 3. Run the application

```bash
python cgpa_calculator.py
```

On some systems, you may need to use:

```bash
python3 cgpa_calculator.py
```

## How to Use

1. Run the Python application.
2. Enter the number of semesters.
3. Click **Create Semesters**.
4. For each semester, enter each course's course code, credit hours, and marks.
5. Use **+ Add Course** to add more courses to a semester.
6. Click **Calculate CGPA**.
7. Review the GPA for each semester, total completed credits, and final cumulative CGPA.

## Project Structure

```text
Semester-GPA-CGPA-Calculator/
├── cgpa_calculator.py
├── README.md
├── .gitignore
└── screenshots/
    ├── main-interface.png
    └── results.png
```

The screenshot files above are examples of suggested filenames. Add your own application screenshots to the `screenshots/` folder and update this section if you use different filenames.

## Current Limitations

- Semester results are held in memory and are not saved permanently.
- Closing the application clears the entered data.
- The grading scale is currently fixed in the source code.
- The application calculates results only for the semesters entered in the current session.

## Future Improvements

- Save semester and course records between sessions.
- Load previously saved academic results.
- Export semester GPA and cumulative CGPA reports to PDF.
- Allow users to configure their university's grading scale.
- Improve the interface and add a student profile.

## Author

**GitHub:** [@mmhriad](https://github.com/mmhriad)

## License

This project is available for educational and personal learning purposes. If you want others to reuse, modify, and distribute it under clear terms, consider adding an open-source license such as the MIT License.
