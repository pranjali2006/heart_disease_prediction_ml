import streamlit  as st
import joblib
import numpy as np
import pandas as pd

model=joblib.load('heart_model.pkl')
scaler=joblib.load('scaler.pkl')

st.title('Heart Disease Prediction App')
st.write("Model Accuracy: 85.86%")
st.markdown("This ML app predicts the likelihood of heart disease using a Decision Tree model.")
age=st.number_input('Age',min_value=1,max_value=100)
bp=st.number_input('RestingBP',min_value=1,max_value=300)  
chol=st.number_input('Cholesterol',min_value=1,max_value=1000)
maxhr=st.number_input('MaxHR',min_value=1,max_value=300)
fbs=st.number_input("fasting bs",min_value=0,max_value=1)
oldpeak=st.number_input("oldpeak",min_value=0.0,max_value=10.0)
sex=st.selectbox('sex',['M','F'])
cp=st.selectbox("chest pain type",['ATA','NAP','TA'])
ecg=st.selectbox("resting ecg",['normal','ST'])
angina=st.selectbox('excercise angina',['Y','N'])
slope=st.selectbox("st slope",['flat','up'])

if st.button('Predict'):
    input_data = pd.DataFrame([{
        'Age': age,
        'RestingBP': bp,
        'Cholesterol': chol,
        'FastingBS': fbs,
        'MaxHR': maxhr,
        'Oldpeak': oldpeak,
        'Sex_M': 1 if sex == 'M' else 0,
        'ChestPainType_ATA': 1 if cp == 'ATA' else 0,
        'ChestPainType_NAP': 1 if cp == 'NAP' else 0,
        'ChestPainType_TA': 1 if cp == 'TA' else 0,
        'RestingECG_Normal': 1 if ecg == 'Normal' else 0,
        'RestingECG_ST': 1 if ecg == 'ST' else 0,
        'ExerciseAngina_Y': 1 if angina == 'Y' else 0,
        'ST_Slope_Flat': 1 if slope == 'Flat' else 0,
        'ST_Slope_Up': 1 if slope == 'Up' else 0
        }])

    num_cols = ['Age', 'RestingBP', 'Cholesterol', 'MaxHR']

    input_data[num_cols] = scaler.transform(input_data[num_cols])

    result = model.predict(input_data)

    if result[0] == 1:
        st.error("⚠️ Prediction: The person may be at risk of heart disease. Please consult a medical professional.")
    else:
        st.success("✅ Prediction: Low likelihood of heart disease based on provided data.")

        
    