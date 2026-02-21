import streamlit as st
import math

st.set_page_config(page_title="Scientific Calculator")

st.title("🧮 Scientific Calculator")

num1 = st.number_input("Enter first number", value=0.0)
num2 = st.number_input("Enter second number", value=0.0)

operation = st.selectbox(
    "Choose operation",
    [
        "Add",
        "Subtract",
        "Multiply",
        "Divide",
        "Power",
        "Square Root (num1)",
        "Log10 (num1)",
        "Natural Log (num1)",
        "Sin (num1)",
        "Cos (num1)",
        "Tan (num1)"
    ]
)

if st.button("Calculate"):

    try:
        if operation == "Add":
            result = num1 + num2

        elif operation == "Subtract":
            result = num1 - num2

        elif operation == "Multiply":
            result = num1 * num2

        elif operation == "Divide":
            if num2 == 0:
                st.error("Cannot divide by zero")
                result = None
            else:
                result = num1 / num2

        elif operation == "Power":
            result = math.pow(num1, num2)

        elif operation == "Square Root (num1)":
            if num1 < 0:
                st.error("Cannot take square root of negative number")
                result = None
            else:
                result = math.sqrt(num1)

        elif operation == "Log10 (num1)":
            result = math.log10(num1)

        elif operation == "Natural Log (num1)":
            result = math.log(num1)

        elif operation == "Sin (num1)":
            result = math.sin(math.radians(num1))

        elif operation == "Cos (num1)":
            result = math.cos(math.radians(num1))

        elif operation == "Tan (num1)":
            result = math.tan(math.radians(num1))

        if result is not None:
            st.success(f"Result: {result}")

    except:
        st.error("Invalid input for this operation")
