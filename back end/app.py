
from flask import Flask, request, jsonify
import pandas as pd
import joblib

app = Flask(__name__)


model = joblib.load('emp_att.pkl')
scaler = joblib.load('emp_scaler.pkl')

@app.route('/')
def home():
    return "Welcome to the Employee Attrition Prediction API!"

@app.route('/predict', methods=['POST'])
def predict():

    try:
        data = request.get_json()

        if not data:
            return jsonify({'error': 'No input data received'}), 400

        
        features = pd.DataFrame([{
            'Age': data['Age'],
            'DistanceFromHome': data['DistanceFromHome'],
            'Education': data['Education'],
            'EnvironmentSatisfaction': data['EnvironmentSatisfaction'],
            'JobInvolvement': data['JobInvolvement'],
            'JobLevel': data['JobLevel'],
            'JobSatisfaction': data['JobSatisfaction'],
            'MonthlyIncome': data['MonthlyIncome'],
            'NumCompaniesWorked': data['NumCompaniesWorked'],
            'PercentSalaryHike': data['PercentSalaryHike'],
            'PerformanceRating': data['PerformanceRating'],
            'RelationshipSatisfaction': data['RelationshipSatisfaction'],
            'StockOptionLevel': data['StockOptionLevel'],
            'TotalWorkingYears': data['TotalWorkingYears'],
            'TrainingTimesLastYear': data['TrainingTimesLastYear'],
            'WorkLifeBalance': data['WorkLifeBalance'],
            'YearsAtCompany': data['YearsAtCompany'],
            'YearsInCurrentRole': data['YearsInCurrentRole'],
            'YearsSinceLastPromotion': data['YearsSinceLastPromotion'],
            'YearsWithCurrManager': data['YearsWithCurrManager']
        }])

        
        if hasattr(scaler, 'feature_names_in_'):
            features = features.reindex(
                columns=scaler.feature_names_in_,
                fill_value=0
            )

        
        scaled_data = scaler.transform(features)

        
        prediction = model.predict(scaled_data)

        result = int(prediction[0])

        return jsonify({
            'status': 'success',
            'attrition_prediction': result,
            'message': 'Employee likely to leave' if result == 1
                       else 'Employee likely to stay'
        })

    except Exception as e:
        return jsonify({
            'status': 'error',
            'error': str(e)
        }), 500


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=False)
