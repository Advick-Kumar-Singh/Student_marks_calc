
from bisect import bisect_right

GRADE_SCALE = (
    (0, "F"),
    (40, "E"),
    (50, "D"),
    (60, "C"),
    (70, "B"),
    (80, "A"),
    (90, "A+"),
)

GRADE_BOUNDARIES = tuple(
    boundary for boundary, grade in GRADE_SCALE
)


def calculate_grade(percentage):
    """Calculate grade using the grade scale."""

    grade_index = bisect_right(
        GRADE_BOUNDARIES, percentage
    ) - 1

    return GRADE_SCALE[grade_index][1]


def get_marks(num_subjects):
    """Take marks and store them in a list."""

    marks = []

    for subject_number in range(1, num_subjects + 1):
        mark = float(
            input(f"Enter marks for subject {subject_number}: ")
        )
        marks.append(mark)

    return marks


def main():
    """Run the student grade calculator."""

    print("       STUDENT GRADE CALCULATOR")
    
    try:
        num_subjects = int(
            input("Enter number of subjects: ")
        )

        if num_subjects <= 0:
            print("Number of subjects must be greater than zero.")
            return

        marks = get_marks(num_subjects)

    except ValueError:
        print("Invalid input! Please enter valid numbers.")
        return

    
    if not all(0 <= mark <= 100 for mark in marks):
        print("Invalid marks! Enter marks between 0 and 100.")
        return

    
    total_marks = sum(marks)
    percentage = total_marks / num_subjects
    highest_marks = max(marks)
    lowest_marks = min(marks)
    grade = calculate_grade(percentage)

    
    print("\n STUDENT RESULT ")
    print(f"Total Marks   : {total_marks:.2f}/{num_subjects * 100}")
    print(f"Percentage    : {percentage:.2f}%")
    print(f"Grade         : {grade}")
    print(f"Highest Marks : {highest_marks:.2f}")
    print(f"Lowest Marks  : {lowest_marks:.2f}")
    


if __name__ == "__main__":
    main()
