
import streamlit as st

st.set_page_config(page_title="My Calculator")

st.title("🧮 My Python Calculator")
st.write("Welcome to my first Python project!")

num1 = st.number_input("Enter first number")
num2 = st.number_input("Enter second number")

choice = st.selectbox(
    "Choose operation",
    ["Addition", "Subtraction", "Multiplication", "Division"]
)

if st.button("Calculate"):

    if choice == "Addition":
        result = num1 + num2

    elif choice == "Subtraction":
        result = num1 - num2

    elif choice == "Multiplication":
        result = num1 * num2

    elif choice == "Division":
        if num2 == 0:
            st.error("Cannot divide by zero!")
            st.stop()
        result = num1 / num2

    st.success(f"Result: {result}")

