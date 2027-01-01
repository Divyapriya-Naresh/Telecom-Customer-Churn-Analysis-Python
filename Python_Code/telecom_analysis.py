import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("telecom_customers.csv")

print(df.head())
print(df.shape)
print(df.info())

#Convert data types and check missing values

print(df.isnull().sum())

print(df.duplicated().sum())

#Churn customer count(customer who stopped using the service)

churn_count = df["Churn"].value_counts()

print(churn_count)

#Calculate Churn Rate

churn_rate = (df["Churn"].value_counts()["Yes"] / len(df)) * 100

print("Churn Rate:", round(churn_rate, 2), "%")

#Churn by Contract Type (Active | Churn)

contract_churn = df.groupby("Contract")["Churn"].value_counts()

print(contract_churn)

#Churn Rate by Contract Type (%)

contract_churn_rate = pd.crosstab(
    df["Contract"],
    df["Churn"],
    normalize="index"
) * 100

print(contract_churn_rate.round(2))

#Churn by Tenure(how long the customer has been with the company)

df["Tenure_Group"] = pd.cut(
    df["Tenure_Months"],
    bins=[0, 12, 36, 72],
    labels=["0-12 Months", "13-36 Months", "37-72 Months"]
)

tenure_churn = pd.crosstab(
    df["Tenure_Group"],
    df["Churn"],
    normalize="index"
) * 100

print(tenure_churn.round(2))

#Churn by Internet Service

internet_churn = pd.crosstab(
    df["Internet_Service"],
    df["Churn"],
    normalize="index"
) * 100

print(internet_churn.round(2))

#Churn by Tech Support

support_churn = pd.crosstab(
    df["Tech_Support"],
    df["Churn"],
    normalize="index"
) * 100

print(support_churn.round(2))

#Average Monthly Charges by Churn

print(df[df["Churn"] == "No"]["Monthly_Charges"].mean())

print(df[df["Churn"] == "Yes"]["Monthly_Charges"].mean())

#Average Total Charges

print("Average Total Charges by Churn")

print("Not Churned:",
      round(df[df["Churn"] == "No"]["Total_Charges"].mean(), 2))

print("Churned:",
      round(df[df["Churn"] == "Yes"]["Total_Charges"].mean(), 2))

#Churn Count by Gender

print("Customer Churn by Gender")

print("Male Customers:")
print(df[df["Gender"] == "Male"]["Churn"].value_counts())

print("Female Customers:")
print(df[df["Gender"] == "Female"]["Churn"].value_counts())

#Churn by Payment Method

print("Customer Churn by Payment Method")

print("Cash:")
print(df[df["Payment_Method"] == "Cash"]["Churn"].value_counts())

print("Debit Card:")
print(df[df["Payment_Method"] == "Debit Card"]["Churn"].value_counts())

print("Credit Card:")
print(df[df["Payment_Method"] == "Credit Card"]["Churn"].value_counts())

print("UPI:")
print(df[df["Payment_Method"] == "UPI"]["Churn"].value_counts())

#Churn Analysis Chart

print("Customer Churn Distribution")

churn_counts = df["Churn"].value_counts()

churn_counts.plot(kind="bar")

plt.title("Customer Churn Distribution")
plt.xlabel("Churn Status")
plt.ylabel("Number of Customers")

plt.show()

#Churn by Contract Chart

print("Churn by Contract Type")

contract_churn = df.groupby("Contract")["Churn"].value_counts().unstack()

contract_churn.plot(kind="bar")

plt.title("Customer Churn by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Number of Customers")
plt.legend(title="Churn Status")

plt.show()

#Churn by Tenure Chart

print("Customer Churn by Tenure")

tenure_churn = df.groupby("Tenure_Group")["Churn"].value_counts().unstack()

tenure_churn.plot(kind="bar")

plt.title("Customer Churn by Tenure Group")
plt.xlabel("Tenure Group")
plt.ylabel("Number of Customers")
plt.legend(title="Churn Status")

plt.show()

#Churn by Internet Service Chart

print("Customer Churn by Internet Service")

internet_churn = df.groupby("Internet_Service")["Churn"].value_counts().unstack()

internet_churn.plot(kind="bar")

plt.title("Customer Churn by Internet Service")
plt.xlabel("Internet Service")
plt.ylabel("Number of Customers")
plt.legend(title="Churn Status")

plt.show()

#Churn by Tech Support Chart

print("Customer Churn by Tech Support")

support_churn = df.groupby("Tech_Support")["Churn"].value_counts().unstack()

support_churn.plot(kind="bar")

plt.title("Customer Churn by Tech Support")
plt.xlabel("Tech Support")
plt.ylabel("Number of Customers")
plt.legend(title="Churn Status")

plt.show()

#Average Monthly Charges by Churn Chart

print("Average Monthly Charges by Churn")

monthly_charges = df.groupby("Churn")["Monthly_Charges"].mean()

monthly_charges.plot(kind="bar")

plt.title("Average Monthly Charges by Churn")
plt.xlabel("Churn Status")
plt.ylabel("Average Monthly Charges")
plt.show()

#Average Total Charges by Churn Chart

print("Average Total Charges by Churn")

total_charges = df.groupby("Churn")["Total_Charges"].mean()

total_charges.plot(kind="bar")

plt.title("Average Total Charges by Churn")
plt.xlabel("Churn Status")
plt.ylabel("Average Total Charges")
plt.show()

#Export Churn Analysis Results to CSV

print("Exporting Churn Analysis Results")

churn_summary = df.groupby("Churn").agg(
    Total_Customers=("Customer_ID", "count"),
    Average_Monthly_Charges=("Monthly_Charges", "mean"),
    Average_Total_Charges=("Total_Charges", "mean")
)

churn_summary.to_csv("churn_analysis_summary.csv")

print("Churn analysis summary exported successfully!")

#Export Contract Analysis

print("Exporting Contract Analysis")

contract_summary = df.groupby("Contract")["Churn"].value_counts().unstack()

contract_summary.to_csv("contract_churn_analysis.csv")

print("Contract analysis exported successfully!")

#Export Tenure Analysis

print("Exporting Tenure Analysis")

tenure_summary = df.groupby("Tenure_Group")["Churn"].value_counts().unstack()

tenure_summary.to_csv("tenure_churn_analysis.csv")

print("Tenure analysis exported successfully!")

#Export Internet Service Analysis

print("Exporting Internet Service Analysis")

internet_summary = df.groupby("Internet_Service")["Churn"].value_counts().unstack()

internet_summary.to_csv("internet_churn_analysis.csv")

print("Internet service analysis exported successfully!")

#Export Tech Support Analysis

print("Exporting Tech Support Analysis")

support_summary = df.groupby("Tech_Support")["Churn"].value_counts().unstack()

support_summary.to_csv("tech_support_churn_analysis.csv")

print("Tech support analysis exported successfully!")

#Summary

print("\n========== TELECOM CUSTOMER CHURN ANALYSIS ==========")

print("Total Customers:", len(df))

print("Churned Customers:", len(df[df["Churn"] == "Yes"]))

print("Active Customers:", len(df[df["Churn"] == "No"]))

print("Overall Churn Rate:",
      round((len(df[df["Churn"] == "Yes"]) / len(df)) * 100, 2), "%")

print("Highest Churn Contract: Month-to-Month")

print("Highest Churn Tenure Group: 0-12 Months")

print("Highest Churn Internet Group: No Internet")

print("Highest Churn Tech Support Group: No")

print("=====================================================")