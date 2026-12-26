import streamlit as st


# Add one expense to the list.
def add_expense(expenses, name, category, amount):
    expense = {
        "name": name.strip().title(),
        "category": category.strip().title(),
        "amount": amount,
    }
    expenses.append(expense)
    return expenses


# Add all amounts to find the total.
def calculate_total(expenses):
    total = 0
    for expense in expenses:
        total = total + expense["amount"]
    return total


# Find the category with the biggest total.
def get_highest_category(expenses):
    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category not in category_totals:
            category_totals[category] = 0
        category_totals[category] = category_totals[category] + amount

    if len(category_totals) == 0:
        return "None", 0

    categories = list(category_totals.keys())
    highest_category = categories[0]
    index = 1

    while index < len(categories):
        category = categories[index]
        if category_totals[category] > category_totals[highest_category]:
            highest_category = category
        index = index + 1

    return highest_category, category_totals[highest_category]


st.title("Simple Expense Tracker")
st.write("Add your expenses and see where your money goes.")

# Keep the expense list while the user uses the app.
if "expenses" not in st.session_state:
    st.session_state.expenses = []

budget_text = st.text_input("Monthly budget in JOD", value="100")
name = st.text_input("Expense name")
category = st.text_input("Category", placeholder="Food, transport, bills...")
amount_text = st.text_input("Amount in JOD")

if st.button("Add expense"):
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

# Check that the budget is a valid number.
try:
    budget = float(budget_text)
    if budget < 0:
        st.error("Budget cannot be negative.")
        budget = 0
except ValueError:
    st.error("Please enter a valid number for the budget.")
    budget = 0

total = calculate_total(st.session_state.expenses)
best_category, best_amount = get_highest_category(st.session_state.expenses)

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
if len(st.session_state.expenses) == 0:
    st.write("No expenses added yet.")
else:
    st.table(st.session_state.expenses)
