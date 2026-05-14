import streamlit as st
from predict_helper import predict

st.title("Predictions de risque de diabéte")

row1=st.columns(2)
row2=st.columns(2)
row3=st.columns(2)
row4=st.columns(2)

with row1[0]:
    pregnancies=st.number_input("Pregnancies",min_value=0,max_value=20,step=1)
with row1[1]:
    glucose=st.number_input("Glucose",min_value=40,max_value=199,step=1)
with row2[0]:
    bloodPressure=st.number_input("BloodPressure",min_value=24,max_value=122,step=1)
with row2[1]:
    skinThickness=st.number_input("SkinThickness",min_value=7,max_value=200,step=1)
with row3[0]:
    insulin=st.number_input("Insulin",min_value=14,max_value=900,step=1)
with row3[1]:
    bmi=st.number_input("BMI",min_value=18,max_value=70,step=1)
with row4[0]:
    diabetesPedigreeFunction=st.number_input("DiabetesPedigreeFunction",min_value=0.075,max_value=2.5,step=0.025)
with row4[1]:
    age=st.number_input("Age",min_value=18,max_value=100,step=1)

predict_inputs={
    "Pregnancies":pregnancies,
    "Glucose":glucose,
    "BloodPressure":bloodPressure,
    "SkinThickness":skinThickness,
    "Insulin":insulin,
    "BMI":bmi,
    "DiabetesPedigreeFunction":diabetesPedigreeFunction,
    "Age":age
}
if st.button("Predire"):
    try:
        prediction=predict(predict_inputs)
        st.success(f"le risque de diabete estimé est: {prediction:.2f}")

    except Exception as e:
        st.error(f"Une erreur inattendue s'est produite : {e}")
    
