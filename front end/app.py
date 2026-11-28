
import requests
import streamlit as st

st.title("Employee Attrition Prediction")
st.write("Enter employee details below.")

age = st.number_input("Age", 18, 65, 30)
distance_from_home = st.number_input("Distance From Home", 0, 100, 10)
education = st.selectbox("Education Level", [1, 2, 3, 4, 5], index=2)
environment_satisfaction = st.selectbox("Environment Satisfaction", [1, 2, 3, 4], index=2)
job_involvement = st.selectbox("Job Involvement", [1, 2, 3, 4], index=2)
job_level = st.selectbox("Job Level", [1, 2, 3, 4, 5], index=2)
job_satisfaction = st.selectbox("Job Satisfaction", [1, 2, 3, 4], index=2)
monthly_income = st.number_input("Monthly Income", 1000, 100000, 5000)
num_companies_worked = st.number_input("Number of Companies Worked", 0, 20, 3)
percent_salary_hike = st.number_input("Percent Salary Hike", 0, 100, 10)
performance_rating = st.selectbox("Performance Rating", [1, 2, 3, 4], index=2)
relationship_satisfaction = st.selectbox("Relationship Satisfaction", [1, 2, 3, 4], index=2)
stock_option_level = st.selectbox("Stock Option Level", [0, 1, 2, 3], index=1)
total_working_years = st.number_input("Total Working Years", 0, 50, 5)
training_times_last_year = st.number_input("Training Times Last Year", 0, 10, 2)
work_life_balance = st.selectbox("Work Life Balance", [1, 2, 3, 4], index=2)
years_at_company = st.number_input("Years at Company", 0, 50, 3)
years_in_current_role = st.number_input("Years in Current Role", 0, 50, 2)
years_since_last_promotion = st.number_input("Years Since Last Promotion", 0, 50, 1)
years_with_curr_manager = st.number_input("Years with Current Manager", 0, 50, 2)

if st.button("Predict Attrition"):

    input_data = {
        "Age": age,
        "DistanceFromHome": distance_from_home,
        "Education": education,
        "EnvironmentSatisfaction": environment_satisfaction,
        "JobInvolvement": job_involvement,
        "JobLevel": job_level,
        "JobSatisfaction": job_satisfaction,
        "MonthlyIncome": monthly_income,
        "NumCompaniesWorked": num_companies_worked,
        "PercentSalaryHike": percent_salary_hike,
        "PerformanceRating": performance_rating,
        "RelationshipSatisfaction": relationship_satisfaction,
        "StockOptionLevel": stock_option_level,
        "TotalWorkingYears": total_working_years,
        "TrainingTimesLastYear": training_times_last_year,
        "WorkLifeBalance": work_life_balance,
        "YearsAtCompany": years_at_company,
        "YearsInCurrentRole": years_in_current_role,
        "YearsSinceLastPromotion": years_since_last_promotion,
        "YearsWithCurrManager": years_with_curr_manager
    }

    try:
        response = requests.post(
            "http://127.0.0.1:5000/predict",
            json=input_data,
            timeout=15
        )

        if response.status_code == 200:
            result = response.json()
            prediction = result["attrition_prediction"]

            if prediction == 1:
                st.error("Employee is likely to leave the company.")
            else:
                st.success("Employee is likely to stay with the company.")

        else:
            st.error(f"API Error: {response.status_code} - {response.text}")

    except requests.exceptions.RequestException as e:
        st.error(f"Error connecting to prediction API: {e}")
