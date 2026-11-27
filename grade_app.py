
import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="📚",
    layout="centered"
)

st.title("📚 Student Grade Manager")

# Initialize session state
if "students" not in st.session_state:
    st.session_state.students = [
        {"Name": "Priya", "Mark": 92},
        {"Name": "Arun", "Mark": 59}
    ]


# Grade calculation (Day 2 grading scale)
def calculate_grade(mark):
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


# Student entry form
st.subheader("Add Student")

with st.form("student_form"):
    name = st.text_input("Name")
    mark = st.number_input(
        "Mark",
        min_value=0,
        max_value=100,
        step=1
    )

    submitted = st.form_submit_button("Add Student")

    if submitted:
        if not name.strip():
            st.error("Please enter student name.")

        else:
            st.session_state.students.append({
                "Name": name.strip(),
                "Mark": int(mark)
            })

            st.success(f"{name} added successfully!")
            st.rerun()


# Display student records
st.subheader("Student Results")

if st.session_state.students:

    # Calculate grades
    student_data = []

    for student in st.session_state.students:
        student_data.append({
            "Name": student["Name"],
            "Mark": student["Mark"],
            "Grade": calculate_grade(student["Mark"])
        })

    # Convert to DataFrame
    df = pd.DataFrame(student_data)

    # Display table
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    # Calculate class statistics
    marks = [student["Mark"] for student in st.session_state.students]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    # Display metrics
    st.subheader("Class Performance")

    col1, col2, col3 = st.columns(3)

    col1.metric("Average", f"{average:.1f}")
    col2.metric("Highest", highest)
    col3.metric("Lowest", lowest)

else:
    st.info("No students added yet.")
