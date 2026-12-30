import joblib
import pandas as pd
import streamlit as st

model_data = joblib.load("Models/smartcart_pipeline.pkl")
model = model_data["model"]
feature_columns = model_data["feature_columns"]
segment_names = model_data["segment_names"]
cluster_profiles = model_data["cluster_profiles"]

st.title("Smartcart clustering system")
st.write("Enter the customers details to find which customer segment they belong to")

# Customer inputs
income = st.number_input("Income", min_value=0, value=50000, step=1000)
age = st.number_input("Age", min_value=18, max_value=100, value=55)
total_spending = st.number_input("Total Spending (last 2 years)", min_value=0, value=600, step=50)
total_children = st.number_input("Total Children", min_value=0, max_value=10, value=1)
recency = st.number_input("Recency (days since last purchase)", min_value=0, value=50)
tenure = st.number_input("Customer Tenure (days)", min_value=0, value=350)

num_deals = st.number_input("Number of Deals Purchases", min_value=0, value=2)
num_web = st.number_input("Number of Web Purchases", min_value=0, value=4)
num_catalog = st.number_input("Number of Catalog Purchases", min_value=0, value=2)
num_store = st.number_input("Number of Store Purchases", min_value=0, value=5)
num_web_visits = st.number_input("Web Visits per Month", min_value=0, value=5)

education = st.selectbox("Education", ["Undergraduate", "Graduate", "Postgraduate"])
living_with = st.selectbox("Living With", ["Alone", "Partner"])
complain = st.selectbox("Complained in the last 2 years?", ["No", "Yes"])
response = st.selectbox("Responded to the last campaign?", ["No", "Yes"])

if st.button("Find Segment"):
    # Build one row with the same 18 features used in training
    customer = {
        "Income": income,
        "Recency": recency,
        "NumDealsPurchases": num_deals,
        "NumWebPurchases": num_web,
        "NumCatalogPurchases": num_catalog,
        "NumStorePurchases": num_store,
        "NumWebVisitsMonth": num_web_visits,
        "Complain": 1 if complain == "Yes" else 0,
        "Response": 1 if response == "Yes" else 0,
        "Age": age,
        "Customer_Tenure_Days": tenure,
        "Total_Spending": total_spending,
        "Total_Children": total_children,
        "Education_Graduate": 1 if education == "Graduate" else 0,
        "Education_Postgraduate": 1 if education == "Postgraduate" else 0,
        "Education_Undergraduate": 1 if education == "Undergraduate" else 0,
        "Living_With_Alone": 1 if living_with == "Alone" else 0,
        "Living_With_Partner": 1 if living_with == "Partner" else 0,
    }

    input_df = pd.DataFrame([customer], columns=feature_columns)
    segment = int(model.predict(input_df)[0])

    st.success(f"Segment {segment}: {segment_names[segment]}")

    profile = cluster_profiles[segment]
    st.subheader("Segment profile (average values)")
    st.write(f"- Average Income: {profile['Income']:,.0f}")
    st.write(f"- Average Total Spending: {profile['Total_Spending']:,.0f}")
    st.write(f"- Average Age: {profile['Age']:.1f} years")
    st.write(f"- Average Total Children: {profile['Total_Children']:.2f}")
    st.write(f"- Campaign Response Rate: {profile['Response'] * 100:.0f}%")