import pandas as pd
import numpy as np

np.random.seed(42)

n = 500

data = {
    "Customer_ID": range(1001, 1001 + n),

    "Gender": np.random.choice(
        ["Male", "Female"], n
    ),

    "Senior_Citizen": np.random.choice(
        ["Yes", "No"], n, p=[0.2, 0.8]
    ),

    "Tenure_Months": np.random.randint(1, 73, n),

    "Monthly_Charges": np.random.randint(200, 1501, n),

    "Contract": np.random.choice(
        ["Month-to-Month", "One Year", "Two Year"],
        n, p=[0.55, 0.25, 0.20]
    ),

    "Internet_Service": np.random.choice(
        ["DSL", "Fiber Optic", "No"], n
    ),

    "Tech_Support": np.random.choice(
        ["Yes", "No"], n
    ),

    "Payment_Method": np.random.choice(
        ["UPI", "Credit Card", "Debit Card", "Cash"],
        n
    )
}

df = pd.DataFrame(data)

df["Total_Charges"] = (
    df["Tenure_Months"] * df["Monthly_Charges"]
)

churn_probability = (
    np.where(df["Contract"] == "Month-to-Month", 0.35,
    np.where(df["Contract"] == "One Year", 0.15, 0.08))
)

churn_probability += np.where(df["Tenure_Months"] < 12, 0.08, 0)
churn_probability += np.where(df["Tech_Support"] == "No", 0.08, 0)

df["Churn"] = np.where(
    np.random.random(n) < churn_probability,
    "Yes",
    "No"
)

df.to_csv("telecom_customers.csv", index=False)

print("Telecom dataset created successfully!")
print(df.head())
print(df.shape)
