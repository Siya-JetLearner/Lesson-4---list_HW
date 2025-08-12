import random

marks = []

for i in range(20):
    mark = random.randint(0, 100)
    marks.append(mark)

low_marks = [mark for mark in marks if mark <= 30]
medium_marks = [mark for mark in marks if 31 <= mark <= 69]
high_marks = [mark for mark in marks if mark >= 70]

print("\nMarks <= 30:          ", low_marks)
print("Marks 31 to 69        :", medium_marks)
print("Marks >= 70          :", high_marks)