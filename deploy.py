import streamlit as st 
import joblib as jb
st.title("Lab 1 Iris Species Prediction")
model = jb.load("model.joblib")
sp_length = st.number_input("Enter Sepal Length")
sp_width = st.number_input("Enter Sepal Width")
pt_length = st.number_input(" Enter Petal Length")
pt_width = st.number_input("Enter Petal Width") 
if st.button("Predict"):
    prediction = model.predict([[sp_length,sp_width,pt_length,pt_width]])[0]
    st.success(f"The predicted species is : {prediction}")