import pandas as pd
import matplotlib.pyplot as plt

print("Dashboard Program Started")
df = pd.read_csv("sales_dashboard.csv")

print("\nSALES DASHBOARD DATA")
print(df.head())

print("\nTotal Sales:", df["Sales"].sum())
print("Total Profit:", df["Profit"].sum())
print("Total Customers:", df["Customers"].sum())

plt.plot(df["Month"], df["Sales"], marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

df.plot(x="Month", y="Profit", kind="bar")

plt.title("Monthly Profit Performance")
plt.xlabel("Month")
plt.ylabel("Profit")
plt.show()


df.to_csv("dashboard_result.csv", index=False)

print("\nDashboard Project Completed Successfully")