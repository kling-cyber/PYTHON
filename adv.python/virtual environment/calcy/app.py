import streamlit as st


class Calculator:

    def __init__(self):
        pass

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b


calc = Calculator()

choice = st.text_input(
    "Enter operation (1. add, 2. subtract, 3. multiply, 4. divide): "
)

if choice in ["1", "2", "3", "4"]:
    num1 = st.number_input("Enter first number: ", value=0.0)
    num2 = st.number_input("Enter second number: ", value=0.0)

    if choice == "1":
        st.write(f"The result is: {calc.add(num1, num2)}")
    elif choice == "2":
        st.write(f"The result is: {calc.subtract(num1, num2)}")
    elif choice == "3":
        st.write(f"The result is: {calc.multiply(num1, num2)}")
    elif choice == "4":
        result = calc.divide(num1, num2)
        st.write(f"The result is: {result}")
        
elif choice:
    st.warning("Invalid operation selected. Please enter 1, 2, 3, or 4.")
