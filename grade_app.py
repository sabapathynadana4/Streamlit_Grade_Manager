import streamlit as st

def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "F"

if "students" not in st.session_state:
    st.session_state.students = []

# 3. Student input form
with st.form("student_form"):

    name = st.text_input("Student Name")

    mark = st.number_input(
        "Student Mark",
        min_value=0,
        max_value=100,
        step=1
    )

    submitted = st.form_submit_button("Add Student")

    if submitted:
        if name.strip() == "":
            st.error("Please enter a student name.")
        else:
            grade = get_grade(mark)

            student = {
                "name": name,
                "mark": mark,
                "grade": grade
            }

            st.session_state.students.append(student)

            st.success(f"Student {name} added successfully!")

# 4. Display student results
st.subheader("Student Results")

if st.session_state.students:

    st.table(st.session_state.students)

    # Extract marks
    marks = [student["mark"] for student in st.session_state.students]

    # Calculate class statistics
    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    # Display metrics
    col1, col2, col3 = st.columns(3)

    col1.metric("Class Average", f"{average:.2f}")
    col2.metric("Highest Mark", highest)
    col3.metric("Lowest Mark", lowest)

else:
    st.info("No students have been added yet.")