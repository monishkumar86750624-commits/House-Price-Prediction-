import pandas as pd
import pickle as pk
import streamlit as st

# Load model
with open(r"C:\Users\saran\Downloads\house prediction price\House_prediction_model.pk1", "rb") as f:
    model = pk.load(f)

st.header('Bangalore House Prices Predictor')

# Load cleaned data
data = pd.read_csv(r"C:\Users\saran\Downloads\house prediction price\Cleaned_data.xls")

# Location dropdown
loc = st.selectbox('Choose the location', sorted(data['location'].unique()))

# User inputs
sqft = st.number_input('Enter total sqft', min_value=300)
beds = st.number_input('Enter no. of Bedrooms', min_value=1)
bath = st.number_input('Enter no. of Bathrooms', min_value=1)
balc = st.number_input('Enter no. of Balconies', min_value=0)

# Prepare input for model
input_data = pd.DataFrame([[loc, sqft, bath, balc, beds]],
                          columns=['location', 'total_sqft', 'bath', 'balcony', 'bedrooms'])

# Predict
if st.button("Predict price"):
    output = model.predict(input_data)
    price = output[0] * 100000  # Convert Lakhs to Rupees
    st.success(f"🏠 Price of the House is: ₹{price:,.2f}")
