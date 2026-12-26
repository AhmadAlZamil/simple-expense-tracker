import streamlit as st


def add_expense(expenses, name, category, amount):
    expense = {
        "name": name.strip(),
        "category": category.strip(),
        "amount": amount
    }
    expenses.append(expense)
    return expenses


def calculate_total(expenses):
    total = 0
    for expense in expenses:
        total = total + expense["amount"]
    return total


def get_highest_category(expenses):
    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in category_totals:
            category_totals[category] = category_totals[category] + amount
        else:
            category_totals[category] = amount

    if len(category_totals) == 0:
        return "", 0

    categories = list(category_totals.keys())
    highest_category = categories[0]
    highest_amount = category_totals[highest_category]
    index = 1

    while index < len(categories):
        category = categories[index]
        if category_totals[category] > highest_amount:
            highest_category = category
            highest_amount = category_totals[category]
        index = index + 1

    return highest_category, highest_amount


st.title("Simple Expense Tracker")
st.write("Add an expense and see your total spending.")

if "expenses" not in st.session_state:
    st.session_state.expenses = []

budget = st.number_input("Monthly budget in JOD", min_value=0.0, value=100.0)
name = st.text_input("Expense name")
category = st.text_input("Category")
amount_text = st.text_input("Amount in JOD")

if st.button("Add expense"):
    try:
        amount = float(amount_text)

        if name.strip() == "" or category.strip() == "":
            st.error("Enter the expense name and category.")
        elif amount <= 0:
            st.error("Amount must be more than zero.")
        else:
            st.session_state.expenses = add_expense(
                st.session_state.expenses, name, category, amount
            )
            st.success("Expense added.")
    except ValueError:
        st.error("Enter a number for the amount.")

total = calculate_total(st.session_state.expenses)
highest_category, highest_amount = get_highest_category(st.session_state.expenses)

st.subheader("Summary")
st.write("Total spent:", total, "JOD")

if highest_category == "":
    st.write("Highest category: None yet")
else:
    st.write("Highest category:", highest_category)
    st.write("Amount in this category:", highest_amount, "JOD")

if total > budget:
    st.warning("You have gone over your budget.")
elif total >= budget * 0.8:
    st.warning("You are close to your budget.")
else:
    st.info("You are within your budget.")

st.subheader("Expenses")
if len(st.session_state.expenses) == 0:
    st.write("No expenses added yet.")
else:
    st.table(st.session_state.expenses)
