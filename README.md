# Student-Performance-Analyzer
README – Student Marks Processing Program (Python)

📌 Description

This Python program takes marks of students as input, adjusts the marks based on a registration number, checks whether the updated marks are valid, and then classifies each student’s performance.

⚙️ How the Program Works

1. The user enters the number of students.
2. The program asks for each student's marks.
3. It stores the marks in a list.
4. Based on the registration number:
   - If the registration number is even → 2 marks are deducted.
   - If the registration number is odd → 2 marks are added.
5. The updated marks are stored in another list.
6. Each student is classified into performance categories.
7. The program counts:
   - Total valid students (marks between 0 and 100)
   - Total failed students (marks below 40)

🧾 Performance Categories

Marks Range| Grade
90 – 100| Excellent
75 – 89| Very Good
60 – 74| Good
40 – 59| Average
0 – 39| Fail
Others| Invalid

🧮 Variables Used

- "N" → Number of students
- "marks" → List storing original marks
- "temp" → List storing updated marks
- "regno" → Registration number used to modify marks
- "valid" → Count of valid marks (0–100)
- "validf" → Count of failed students

▶️ How to Run

1. Open a Python editor or terminal.
2. Copy and paste the code.
3. Run the program.
4. Enter:
   - Number of students
   - Marks for each student

📊 Output

The program will display:

- Marks before modification
- Marks after adding/deducting 2 marks
- Performance grade for each student
- Total valid students
- Total failed students

📝 Example

If "regno = 617" (odd):

- Each student's marks will increase by 2.

If "regno" was even:

- Each student's marks would decrease by 2.

🎯 Purpose

This program helps in:

- Practicing Python lists
- Using conditions and loops
- Classifying student performance
- Validating input marks
