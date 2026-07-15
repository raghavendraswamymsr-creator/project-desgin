class InvalidMarksError(Exception):
    def __init__(self, marks):
        self.marks = marks
        super().__init__(f"Invalid marks: {marks}. Marks should be between 0 and 100.")


print("=" * 60)
print("student result management system")
print("=")

try:
    # student details
    roll_no = input("Enter roll number: ")
    name = input("Enter student name: ")

    marks = []
    print("\nEnter marks of 5 subjects:")

    # read marks with validation
    for i in range(1, 6):
        while True:
            try:
                mark = int(input(f"Enter marks for subject {i} (0-100): "))
                if mark < 0 or mark > 100:
                    raise InvalidMarksError(mark)

                marks.append(mark)
                break

            except InvalidMarksError as e:
                print(e)

            except ValueError:
                print("Please enter only numeric values")

    # calculate total
    total = sum(marks)

    # calculate average
    average = total / 5

    # grade calculation
    if average >= 90:
        grade = "A"
    elif average >= 80:
        grade = "B"
    elif average >= 70:
        grade = "C"
    elif average >= 60:
        grade = "D"
    else:
        grade = "F"

    print(f"Roll Number: {roll_no}")
    print(f"Name: {name}")
    print(f"Marks: {marks}")
    print(f"Total: {total}")
    print(f"Average: {average}")
    print(f"Grade: {grade}")

except Exception as e:
    print("An error occurred:", e)
    file.write(f"subject {i+1} marks: {marks[i]}\n")
    file.write("total marks: " + str(total) + "\n")
    file.write("average: " + str(round(average, 2)) + "\n")
    file.write("grade: " + grade + "\n")
    print("\n student record saved successfully")
    #read stored records
    print("\n")
    print("="*60)
    print("-------- stored student records ----")
    print("="*60)
    with open("student.txt","r")as file:
     print(file .read())
except FileNotFoundError:
    print("error: file not found.")
except PermissionError:
    print("error: permission denied.")
except Exception as e:
    print("unexpected error:",e)
finally:
    print("\n")
    print("="*60)
    print("thank you ")
    print("="*60)