# appemployee.py

import streamlit as st
from employee import Employee, SeniorEmployee

# --- Functions ---

def validate_inputs(name, phone, email, salary):
    if not name.strip():
        return "Employee name cannot be empty!"
    if not phone.strip() or not phone.replace("-", "").isdigit():
        return "Valid phone number required!"
    if not email.strip() or "@gmail.com" not in email:
        return "Valid Gmail required!"
    if salary <= 0:
        return "Salary must be more than 0!"
    return None

def calculate_salary(emp, bonus=0):
    return emp.calculate_total_salary(bonus)

def display_employee_info(emp, total):
    st.markdown(f"""
    <div style='background: #f0f8ff; padding: 20px; border-radius: 10px; border-left: 5px solid #003366;'>
        <h3>Employee Confirmed</h3>
        <p><b>Name:</b> {emp.name}</p>
        <p><b>Phone:</b> {emp.phone}</p>
        <p><b>Gmail:</b> {emp.email}</p>
        <p><b>Details:</b> {emp.get_details()}</p>
        <p><b>Total Salary:</b> <span style='color: green; font-size: 18px;'>RM{total:.2f}</span></p>
    </div>
    """, unsafe_allow_html=True)

# --- Main App ---

st.set_page_config(page_title="Employee Salary System", layout="centered")

st.title("Employee Salary Management System")
st.subheader("Employee Details")

name = st.text_input("Employee Name")
phone = st.text_input("Phone Number")
email = st.text_input("Gmail")

position = st.selectbox("Position", ["Executive", "Manager", "Supervisor", "Assistant"])

is_senior = st.checkbox("Senior Employee (Extra RM500 Seniority Bonus)")

basic_salary = st.number_input("Basic Salary (RM)", min_value=0.0, step=100.0)
allowance = st.number_input("Allowance (RM)", min_value=0.0, step=50.0)
bonus = st.number_input("Bonus (RM)", min_value=0.0, step=50.0)

if st.button("Calculate Salary", type="primary"):
    try:
        error = validate_inputs(name, phone, email, basic_salary)
        if error:
            st.error(f"Error: {error}")
        else:
            if is_senior:
                emp = SeniorEmployee(name, phone, email, position, basic_salary, allowance)
            else:
                emp = Employee(name, phone, email, position, basic_salary, allowance)

            total = calculate_salary(emp, bonus)

            st.success("Employee registered successfully!")

            col1, col2 = st.columns(2)
            with col1:
                st.write("**Name:**", name)
                st.write("**Phone:**", phone)
                st.write("**Gmail:**", email)
            with col2:
                st.write("**Position:**", position)
                st.write("**Basic Salary:**", f"RM{basic_salary:.2f}")
                st.write("**Allowance:**", f"RM{allowance:.2f}")

            display_employee_info(emp, total)

            st.info(str(emp))

    except Exception as e:
        st.error(f"An unexpected error occurred: {str(e)}")

st.markdown("---")