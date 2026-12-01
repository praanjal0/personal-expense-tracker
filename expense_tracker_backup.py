print("====================================")
print("       PERSONAL EXPENSE TRACKER")
print("====================================")

# Monthly Budget
# Monthly Budget Validation

while True:
    try:
        budget = float(input("\nEnter your monthly budget (₹): "))

        if budget > 0:
            break
        else:
            print("Invalid budget! Please enter a positive amount.")

    except ValueError:
        print("Invalid input! Please enter a valid number.")

# Number of expenses
# Number of Expenses Validation

while True:
    try:
        number_of_expenses = int(
            input("How many expenses do you want to enter? ")
        )

        if number_of_expenses > 0:
            break
        else:
            print("Please enter at least 1 expense.")

    except ValueError:
        print("Invalid input! Please enter a whole number.")

expenses = []

# Taking expense details
for i in range(number_of_expenses):

    print(f"\nExpense {i + 1}")

    # Validate Expense Name
    while True:
        expense_name = input("Enter expense name: ").strip()
        if expense_name:
            break
        print("Expense name cannot be empty!")

    # Validate Expense Amount
    while True:
        try:
            expense_amount = float(input("Enter expense amount (₹): "))
            if expense_amount > 0:
                break
            print("Amount must be greater than zero.")
        except ValueError:
            print("Invalid amount! Please enter a number.")

    # Validate Category
    valid_categories = ["Food", "Travel", "Education", "Shopping", "Other"]

    while True:
        category = input(
            "Enter category (Food/Travel/Education/Shopping/Other): "
        ).strip().title()

        if category in valid_categories:
            break
        print("Invalid category! Please choose from the given options.")

    expenses.append([
        expense_name,
        expense_amount,
        category
    ])


# Expense Summary
print("\n====================================")
print("          EXPENSE SUMMARY")
print("====================================")

total_spending = 0

for expense in expenses:

    name = expense[0]
    amount = expense[1]
    category = expense[2]

    print(f"{name} | ₹{amount:.2f} | {category}")

    total_spending += amount


print("------------------------------------")
print(f"Total Spending: ₹{total_spending:.2f}")
print(f"Monthly Budget: ₹{budget:.2f}")


# Remaining Budget
remaining_budget = budget - total_spending

print(f"Remaining Budget: ₹{remaining_budget:.2f}")


# Budget Status
print("\n====================================")
print("          BUDGET STATUS")
print("====================================")

if remaining_budget > 0:

    print("Status: Within Budget")
    print(f"You still have ₹{remaining_budget:.2f} available.")

elif remaining_budget == 0:

    print("Status: Budget Fully Used")
    print("You have used your entire monthly budget.")

else:

    overspent = abs(remaining_budget)

    print("Status: Budget Exceeded")
    print(f"You exceeded your budget by ₹{overspent:.2f}")


# Category Analysis
print("\n====================================")
print("          CATEGORY ANALYSIS")
print("====================================")

categories = {}

for expense in expenses:

    category = expense[2]
    amount = expense[1]

    if category in categories:

        categories[category] += amount

    else:

        categories[category] = amount


for category, amount in categories.items():

    print(f"{category}: ₹{amount:.2f}")


# Highest Expense
highest_expense = expenses[0]

for expense in expenses:

    if expense[1] > highest_expense[1]:

        highest_expense = expense


# Spending Percentage
spending_percentage = (total_spending / budget) * 100


# Insights
print("\n====================================")
print("             INSIGHTS")
print("====================================")

print(
    f"Highest Expense: {highest_expense[0]} "
    f"₹{highest_expense[1]:.2f}"
)

print(f"Total Spending: ₹{total_spending:.2f}")
print(f"Spending Percentage: {spending_percentage:.2f}%")
print(f"Number of Expenses: {len(expenses)}")


print("\n====================================")
print("     PERSONAL EXPENSE TRACKER")
print("====================================")

print("Thank you for using the application!")
# Save expenses to CSV file

import csv

with open("expenses.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Expense Name", "Amount", "Category"])

    for expense in expenses:
        writer.writerow(expense)

print("\nExpenses saved successfully to expenses.csv!")
# ==============================
# DATA ANALYSIS USING PANDAS
# ==============================

import pandas as pd
import matplotlib.pyplot as plt

# Read expense data
df = pd.read_csv("expenses.csv")

print("\n========== DATA ANALYSIS ==========")

# Display all expenses
print("\nExpense Data:")
print(df)

# Total spending
total_spending = df["Amount"].sum()
print(f"\nTotal Spending: ₹{total_spending:.2f}")


remaining_budget = budget - total_spending

print(f"Remaining Budget: ₹{remaining_budget:.2f}")

if remaining_budget >= 0:
    print("You are within your budget!")
else:
    print("You have exceeded your budget!")

# Average expense
average_expense = df["Amount"].mean()
print(f"Average Expense: ₹{average_expense:.2f}")

# Category-wise spending
category_spending = df.groupby("Category")["Amount"].sum()

print("\nCategory-wise Spending:")
print(category_spending)
# Category-wise Spending Chart

category_spending = df.groupby("Category")["Amount"].sum()

category_spending.plot(kind="bar")

plt.title("Category-wise Expense Analysis")
plt.xlabel("Category")
plt.ylabel("Amount Spent (₹)")

plt.tight_layout()
plt.show()
# Category-wise Expense Pie Chart

plt.figure(figsize=(7, 7))

category_spending.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Expense Distribution by Category")
plt.ylabel("")
plt.tight_layout()
plt.show()