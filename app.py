import streamlit as st


def add_expense(expenses, name, category, amount):
    """Add one expense and return the updated list."""
    new_expenses = expenses.copy()
    new_expenses.append({
        "name": name.strip().title(),
        "category": category.strip().title(),
        "amount": amount,
    })
    return new_expenses


def calculate_total(expenses):
    """Return the total amount spent."""
    total = 0
    for expense in expenses:
        total = total + expense["amount"]
    return total


def totals_by_category(expenses):
    """Return a dictionary with the total for each category."""
    totals = {}
    for expense in expenses:
        category = expense["category"]
        if category in totals:
            totals[category] = totals[category] + expense["amount"]
        else:
            totals[category] = expense["amount"]
    return totals


def highest_category(totals):
    """Return the category with the highest spending."""
    if len(totals) == 0:
        return "None", 0

    categories = list(totals.keys())
    best_category = categories[0]
    index = 0

    while index < len(categories):
        category = categories[index]
        if totals[category] > totals[best_category]:
            best_category = category
        index = index + 1

    return best_category, totals[best_category]


st.title("Simple Expense Tracker")
st.write("Add your expenses and see where your money goes.")

if "expenses" not in st.session_state:
    st.session_state.expenses = []

budget_text = st.text_input("Monthly budget in JOD", value="100")

with st.form("expense_form"):
    name = st.text_input("Expense name")
    category = st.text_input("Category", placeholder="Food, transport, bills...")
    amount_text = st.text_input("Amount in JOD")
    submitted = st.form_submit_button("Add expense")

if submitted:
    try:
        amount = float(amount_text)
        if name.strip() == "" or category.strip() == "":
            st.error("Please enter a name and a category.")
        elif amount <= 0:
            st.error("The amount must be greater than zero.")
        else:
            st.session_state.expenses = add_expense(
                st.session_state.expenses, name, category, amount
            )
            st.success("Expense added.")
    except ValueError:
        st.error("Please enter a valid number for the amount.")

try:
    budget = float(budget_text)
    if budget < 0:
        st.error("Budget cannot be negative.")
        budget = 0
except ValueError:
    st.error("Please enter a valid number for the budget.")
    budget = 0

total = calculate_total(st.session_state.expenses)
category_totals = totals_by_category(st.session_state.expenses)
best_category, best_amount = highest_category(category_totals)

st.subheader("Summary")
st.write(f"Total spent: {total:.2f} JOD")
if best_category == "None":
    st.write("Highest spending category: None yet")
else:
    st.write(f"Highest spending category: {best_category} ({best_amount:.2f} JOD)")

if budget > 0 and total > budget:
    st.warning("You have exceeded your budget.")
elif budget > 0 and total >= budget * 0.8:
    st.warning("You are close to your budget limit.")
else:
    st.info("Your spending is within budget.")

st.subheader("Expenses")
if st.session_state.expenses:
    st.table(st.session_state.expenses)
else:
    st.write("No expenses added yet.")
