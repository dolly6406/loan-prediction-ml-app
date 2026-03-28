import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open("model.pkl", "rb"))

st.title("Loan Approval Prediction App")

st.write("Fill all details:")

# ----------- NUMERICAL INPUTS -----------
credit_score = st.number_input("Credit Score")
income = st.number_input("Applicant Income")
co_income = st.number_input("Coapplicant Income")
collateral = st.number_input("Collateral Value")
dti = st.number_input("DTI Ratio")
age = st.number_input("Age")
dependents = st.number_input("Dependents")
existing_loans = st.number_input("Existing Loans")
loan_amount = st.number_input("Loan Amount")
loan_term = st.number_input("Loan Term")
savings = st.number_input("Savings")

# ----------- CATEGORICAL INPUTS -----------

gender = st.selectbox("Gender", ["Male", "Female"])
marital = st.selectbox("Marital Status", ["Single", "Married"])

property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])

employment_status = st.selectbox(
    "Employment Status",
    ["Salaried", "Self-employed", "Unemployed"]
)

employer_category = st.selectbox(
    "Employer Category",
    ["MNC", "Private", "Government", "Unemployed"]
)

loan_purpose = st.selectbox(
    "Loan Purpose",
    ["Personal", "Home", "Education", "Car"]
)

education = st.selectbox("Education Level", ["Graduate", "Not Graduate"])

# ----------- ENCODING (IMPORTANT) -----------

Gender_Male = 1 if gender == "Male" else 0
Marital_Status_Single = 1 if marital == "Single" else 0

Property_Area_Urban = 1 if property_area == "Urban" else 0
Property_Area_Semiurban = 1 if property_area == "Semiurban" else 0

Employment_Status_Salaried = 1 if employment_status == "Salaried" else 0
Employment_Status_Self_employed = 1 if employment_status == "Self-employed" else 0
Employment_Status_Unemployed = 1 if employment_status == "Unemployed" else 0

Employer_Category_MNC = 1 if employer_category == "MNC" else 0
Employer_Category_Private = 1 if employer_category == "Private" else 0
Employer_Category_Government = 1 if employer_category == "Government" else 0
Employer_Category_Unemployed = 1 if employer_category == "Unemployed" else 0

Loan_Purpose_Personal = 1 if loan_purpose == "Personal" else 0
Loan_Purpose_Home = 1 if loan_purpose == "Home" else 0
Loan_Purpose_Education = 1 if loan_purpose == "Education" else 0
Loan_Purpose_Car = 1 if loan_purpose == "Car" else 0

Education_Level = 1 if education == "Graduate" else 0

# ----------- FINAL INPUT ARRAY (ORDER MATTERS) -----------

data = np.array([[
    credit_score,
    income,
    Employer_Category_MNC,
    Loan_Purpose_Personal,
    Marital_Status_Single,
    Property_Area_Urban,
    collateral,
    co_income,
    Loan_Purpose_Home,
    Employment_Status_Self_employed,
    Employer_Category_Private,
    Property_Area_Semiurban,
    savings,
    Loan_Purpose_Education,
    Employer_Category_Unemployed,
    age,
    dependents,
    existing_loans,
    Employer_Category_Government,
    Employment_Status_Salaried,
    Employment_Status_Unemployed,
    Education_Level,
    Gender_Male,
    Loan_Purpose_Car,
    loan_term,
    loan_amount,
    dti
]])

# ----------- PREDICTION -----------

if st.button("Predict"):
    result = model.predict(data)

    if result[0] == 1:
        st.success("Loan Approved ✅")
    else:
        st.error("Loan Rejected ❌")