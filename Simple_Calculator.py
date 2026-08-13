import streamlit as st

st.title("🧮 Simple Calculator")

operator = st.selectbox(
    "Choose an operator:",
    ["+", "-", "*", "/"]
)

if operator == "+":
    values = st.text_input(
        "Enter numbers separated by comma:",
        placeholder="10,20,30,40"
    )

    if st.button("Calculate"):
        try:
            new_list = [float(val.strip()) for val in values.split(",")]
            result = sum(new_list)

            st.success(f"Sum of all numbers is {result:.2f}")

        except ValueError:
            st.error("Please enter valid numbers.")


elif operator == "-":
    value_1 = st.number_input("Enter first number:")
    value_2 = st.number_input("Enter second number:")

    if st.button("Calculate"):
        if value_1 > value_2:
            result = value_1 - value_2
            st.success(f"{value_1} - {value_2} = {result:.2f}")
        else:
            result = value_2 - value_1
            st.success(f"{value_2} - {value_1} = {result:.2f}")


elif operator == "*":
    values = st.text_input(
        "Enter numbers separated by comma:",
        placeholder="2,3,4,5"
    )

    if st.button("Calculate"):
        try:
            new_list = [float(val.strip()) for val in values.split(",")]

            result = 1
            for val in new_list:
                result = result * val

            st.success(f"Multiplication of all numbers is {result:.2f}")

        except ValueError:
            st.error("Please enter valid numbers.")


elif operator == "/":
    value_1 = st.number_input("Enter first number:")
    value_2 = st.number_input("Enter second number:")

    if st.button("Calculate"):
        if value_2 == 0:
            st.error("You can't divide by 0")
        else:
            result = value_1 / value_2
            st.success(f"{value_1} / {value_2} = {result:.2f}")