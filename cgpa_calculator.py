
import tkinter as tk
from tkinter import messagebox

# Dictionary to convert letter grades to grade points
grade_to_point = {
    'A+': 4.0,
    'A': 3.75,
    'A-': 3.50,
    'B+': 3.25,
    'B': 3.0,
    'B-': 2.75,
    'C+': 2.50,
    'C': 2.25,
    'D': 2.0,
    'F': 0.0
}


# Function to calculate GPA
def calculate_gpa(subjects):

    total_credits = 0
    weighted_grades = 0

    for subject in subjects:
        credit = subject['credit']
        grade = subject['grade']

        grade_point = grade_to_point[grade]

        total_credits += credit
        weighted_grades += credit * grade_point

    if total_credits == 0:
        return 0

    return weighted_grades / total_credits


# Function to convert marks to grade
def marks_to_grade(marks):

    if 80 <= marks <= 100:
        return 'A+'
    elif 75 <= marks < 80:
        return 'A'
    elif 70 <= marks < 75:
        return 'A-'
    elif 65 <= marks < 70:
        return 'B+'
    elif 60 <= marks < 65:
        return 'B'
    elif 55 <= marks < 60:
        return 'B-'
    elif 50 <= marks < 55:
        return 'C+'
    elif 45 <= marks < 50:
        return 'C'
    elif 40 <= marks < 45:
        return 'D'
    elif 0 <= marks < 40:
        return 'F'
    else:
        raise ValueError("Invalid marks")


# GUI Application
class CGPAApp(tk.Tk):

    def __init__(self):

        super().__init__()

        self.title("Semester GPA & CGPA Calculator")
        self.geometry("750x600")

        self.semester_entries = []

        # Top section
        top_frame = tk.Frame(self)
        top_frame.pack(pady=10)

        tk.Label(
            top_frame,
            text="Number of Semesters:",
            font=("Times New Roman", 14)
        ).pack(side=tk.LEFT, padx=5)

        self.num_semesters_entry = tk.Entry(
            top_frame,
            width=10
        )
        self.num_semesters_entry.pack(side=tk.LEFT, padx=5)

        tk.Button(
            top_frame,
            text="Create Semesters",
            bg="skyblue",
            font=("Times New Roman", 12),
            command=self.create_semesters
        ).pack(side=tk.LEFT, padx=5)

        # Scrollable area
        main_frame = tk.Frame(self)
        main_frame.pack(fill=tk.BOTH, expand=True)

        self.canvas = tk.Canvas(main_frame)

        scrollbar = tk.Scrollbar(
            main_frame,
            orient=tk.VERTICAL,
            command=self.canvas.yview
        )

        self.canvas.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.scrollable_frame = tk.Frame(self.canvas)

        self.canvas_window = self.canvas.create_window(
            (0, 0),
            window=self.scrollable_frame,
            anchor="nw"
        )

        self.scrollable_frame.bind(
            "<Configure>",
            self.update_scroll_region
        )

        self.canvas.bind(
            "<Configure>",
            self.resize_scrollable_frame
        )

        # Calculate button
        tk.Button(
            self,
            text="Calculate CGPA",
            bg="skyblue",
            font=("Times New Roman", 14, "bold"),
            command=self.compute_cgpa
        ).pack(pady=12)

    # Update scroll region
    def update_scroll_region(self, event):

        self.canvas.configure(
            scrollregion=self.canvas.bbox("all")
        )

    def resize_scrollable_frame(self, event):

        self.canvas.itemconfig(
            self.canvas_window,
            width=event.width
        )

    # Create semesters
    def create_semesters(self):

        try:
            num_semesters = int(
                self.num_semesters_entry.get()
            )

            if num_semesters <= 0:
                raise ValueError()

        except ValueError:

            messagebox.showerror(
                "Error",
                "Please enter a valid number of semesters."
            )
            return

        # Clear previous semester forms
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        self.semester_entries = []

        # Create semester sections
        for i in range(num_semesters):

            semester_frame = tk.LabelFrame(
                self.scrollable_frame,
                text=f"Semester {i + 1}",
                font=("Times New Roman", 14, "bold"),
                padx=10,
                pady=10
            )

            semester_frame.pack(
                fill=tk.X,
                padx=15,
                pady=10
            )

            # Course headings
            heading_frame = tk.Frame(semester_frame)
            heading_frame.pack(pady=5)

            tk.Label(
                heading_frame,
                text="Course Code",
                width=18,
                font=("Times New Roman", 11, "bold")
            ).pack(side=tk.LEFT)

            tk.Label(
                heading_frame,
                text="Credit(s)",
                width=12,
                font=("Times New Roman", 11, "bold")
            ).pack(side=tk.LEFT)

            tk.Label(
                heading_frame,
                text="Marks",
                width=12,
                font=("Times New Roman", 11, "bold")
            ).pack(side=tk.LEFT)

            # Frame for course entries
            course_frame = tk.Frame(semester_frame)
            course_frame.pack()

            # Store course entries for each semester
            self.semester_entries.append({
                'frame': course_frame,
                'courses': []
            })

            # Add Course button
            tk.Button(
                semester_frame,
                text="+ Add Course",
                bg="lightgreen",
                command=lambda index=i: self.add_course(index)
            ).pack(pady=8)

            # Add first course automatically
            self.add_course(i)

    # Add course to a particular semester
    def add_course(self, semester_index):

        course_frame = self.semester_entries[
            semester_index
        ]['frame']

        entry_frame = tk.Frame(course_frame)
        entry_frame.pack(pady=3)

        course_name = tk.Entry(
            entry_frame,
            width=18
        )
        course_name.pack(side=tk.LEFT, padx=3)

        course_credit = tk.Entry(
            entry_frame,
            width=12
        )
        course_credit.pack(side=tk.LEFT, padx=3)

        course_marks = tk.Entry(
            entry_frame,
            width=12
        )
        course_marks.pack(side=tk.LEFT, padx=3)

        self.semester_entries[
            semester_index
        ]['courses'].append(
            (course_name, course_credit, course_marks)
        )

    # Calculate semester GPAs and cumulative CGPA
    def compute_cgpa(self):

        if not self.semester_entries:

            messagebox.showerror(
                "Error",
                "Please create semesters first."
            )
            return

        all_subjects = []

        semester_results = []

        total_credits = 0
        total_weighted_grades = 0

        # Process each semester
        for i, semester in enumerate(self.semester_entries):

            subjects = []

            semester_credit = 0
            semester_weighted_grades = 0

            if not semester['courses']:

                messagebox.showerror(
                    "Error",
                    f"No courses found in Semester {i + 1}"
                )
                return

            # Process each course
            for name_entry, credit_entry, marks_entry in semester['courses']:

                name = name_entry.get().strip()

                if not name:

                    messagebox.showerror(
                        "Error",
                        f"Please enter a course code in Semester {i + 1}."
                    )
                    return

                # Credit validation
                try:

                    credit = float(credit_entry.get())

                    if credit <= 0:
                        raise ValueError()

                except ValueError:

                    messagebox.showerror(
                        "Error",
                        f"Invalid credit for {name} in Semester {i + 1}."
                    )
                    return

                # Marks validation
                try:

                    marks = float(marks_entry.get())

                    if marks < 0 or marks > 100:
                        raise ValueError()

                except ValueError:

                    messagebox.showerror(
                        "Error",
                        f"Invalid marks for {name}.\n"
                        "Marks must be between 0 and 100."
                    )
                    return

                # Convert marks to grade
                grade = marks_to_grade(marks)

                grade_point = grade_to_point[grade]

                subject = {
                    'name': name,
                    'credit': credit,
                    'grade': grade
                }

                subjects.append(subject)

                # Semester calculation
                semester_credit += credit

                semester_weighted_grades += (
                    credit * grade_point
                )

                all_subjects.append(subject)

            # Calculate individual semester GPA
            semester_gpa = calculate_gpa(subjects)

            semester_results.append(
                f"Semester {i + 1}:\n"
                f"Total Credits: {semester_credit:g}\n"
                f"GPA: {semester_gpa:.2f}\n"
            )

            # Add semester data to cumulative calculation
            total_credits += semester_credit

            total_weighted_grades += (
                semester_weighted_grades
            )

        # Calculate final CGPA
        if total_credits == 0:
            cgpa = 0
        else:
            cgpa = total_weighted_grades / total_credits

        # Prepare result
        result_message = "\n".join(semester_results)

        result_message += (
            "-----------------------------\n"
            f"Total Completed Credits: {total_credits:g}\n"
            f"Final CGPA: {cgpa:.2f}"
        )

        messagebox.showinfo(
            "GPA & CGPA Results",
            result_message
        )


# Main program execution
if __name__ == "__main__":

    app = CGPAApp()
    app.mainloop()
