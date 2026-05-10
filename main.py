import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import random

# -----------------------------
# CREATE SYNTHETIC EXPENSE DATA
# -----------------------------

categories = [
    "Food",
    "Transport",
    "Shopping",
    "Bills",
    "Entertainment",
    "Health"
]

payment_methods = [
    "Cash",
    "UPI",
    "Credit Card",
    "Debit Card"
]

data = []

for i in range(200):

    expense = {
        "Date": pd.Timestamp("2025-01-01") +
                pd.to_timedelta(random.randint(0, 180), unit='d'),

        "Category": random.choice(categories),

        "Amount": random.randint(100, 5000),

        "Payment_Method": random.choice(payment_methods),

        "Description": "Expense Item"
    }

    data.append(expense)

# CREATE DATAFRAME
df = pd.DataFrame(data)

# SAVE CSV
df.to_csv("data/expenses.csv", index=False)

print("Expense dataset created successfully!")

# -----------------------------
# LOAD DATA
# -----------------------------

df = pd.read_csv("data/expenses.csv")

print("\nDATASET PREVIEW")
print(df.head())

# -----------------------------
# CLEAN DATA
# -----------------------------

df.drop_duplicates(inplace=True)

df.dropna(inplace=True)

df['Date'] = pd.to_datetime(df['Date'])

df['Month'] = df['Date'].dt.strftime('%B')

print("\nData cleaned successfully!")

# -----------------------------
# CATEGORY ANALYSIS
# -----------------------------

category_analysis = df.groupby('Category')['Amount'].sum()

print("\nCategory-wise Spending")
print(category_analysis)

# HIGHEST CATEGORY
highest_category = category_analysis.idxmax()

print(f"\nHighest Spending Category: {highest_category}")

# -----------------------------
# MONTHLY ANALYSIS
# -----------------------------

monthly_analysis = df.groupby('Month')['Amount'].sum()

print("\nMonthly Spending")
print(monthly_analysis)

# -----------------------------
# PAYMENT METHOD ANALYSIS
# -----------------------------

payment_analysis = df.groupby('Payment_Method')['Amount'].sum()

print("\nPayment Method Analysis")
print(payment_analysis)

# -----------------------------
# AVERAGE SPENDING
# -----------------------------

average_spending = df['Amount'].mean()

print(f"\nAverage Spending: ₹{average_spending:.2f}")

# -----------------------------
# TOTAL SPENDING
# -----------------------------

total_spending = df['Amount'].sum()

print(f"\nTotal Spending: ₹{total_spending}")

# -----------------------------
# VISUALIZATION
# -----------------------------

sns.set(style="whitegrid")

# CATEGORY BAR CHART
plt.figure(figsize=(8,5))

category_analysis.plot(kind='bar')

plt.title("Category-wise Spending")

plt.xlabel("Category")

plt.ylabel("Amount")

plt.tight_layout()

plt.savefig("images/category_spending.png")

plt.close()

# MONTHLY LINE CHART
plt.figure(figsize=(10,5))

monthly_analysis.plot(marker='o')

plt.title("Monthly Spending Trend")

plt.xlabel("Month")

plt.ylabel("Amount")

plt.tight_layout()

plt.savefig("images/monthly_trend.png")

plt.close()

# PAYMENT METHOD PIE CHART
plt.figure(figsize=(7,7))

payment_analysis.plot(
    kind='pie',
    autopct='%1.1f%%'
)

plt.ylabel("")

plt.title("Payment Method Usage")

plt.tight_layout()

plt.savefig("images/payment_method.png")

plt.close()

# DAILY TREND
daily_spending = df.groupby('Date')['Amount'].sum()

plt.figure(figsize=(12,5))

daily_spending.plot()

plt.title("Daily Spending Trend")

plt.xlabel("Date")

plt.ylabel("Amount")

plt.tight_layout()

plt.savefig("images/daily_spending.png")

plt.close()

print("\nCharts generated successfully!")

# -----------------------------
# REPORT GENERATION
# -----------------------------

report = {
    "Total Spending": [total_spending],
    "Average Spending": [average_spending],
    "Highest Category": [highest_category]
}

report_df = pd.DataFrame(report)

report_df.to_csv(
    "reports/expense_summary_report.csv",
    index=False
)

print("\nReport generated successfully!")

print("\nPROJECT COMPLETED SUCCESSFULLY!")