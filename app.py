import streamlit as st
import numpy as np
import joblib
from tensorflow.keras.models import load_model

# -------------------- PAGE CONFIG --------------------

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏡",
    layout="wide"
)

# -------------------- LOAD MODEL --------------------

model = load_model("house_price_model.keras")
scaler = joblib.load("scaler.pkl")

# -------------------- CSS --------------------

st.markdown("""
<style>

.main{
background:#f4f7fc;
}

h1{
text-align:center;
color:#0d47a1;
}

.card{
background:white;
padding:20px;
border-radius:15px;
box-shadow:0px 3px 12px rgba(0,0,0,.15);
}

.result{
background:#d4edda;
padding:20px;
border-radius:15px;
font-size:28px;
font-weight:bold;
text-align:center;
color:green;
}

.footer{
text-align:center;
font-size:15px;
color:gray;
padding-top:30px;
}

</style>
""", unsafe_allow_html=True)

# -------------------- TITLE --------------------

st.title("🏡 House Price Prediction System")

st.write(
"""
Predict house prices using an Artificial Neural Network (ANN).

Enter the property details below and click **Predict Price**.
"""
)

# -------------------- SIDEBAR --------------------

st.sidebar.header("Project Information")

st.sidebar.info("""
Model : ANN

Task : Regression

Target : House Price
""")

# -------------------- INPUT --------------------

col1, col2 = st.columns(2)

with col1:

    area = st.number_input(
        "Area",
        min_value=100,
        value=1500
    )

    bedrooms = st.number_input(
        "Bedrooms",
        min_value=1,
        value=3
    )

    bathrooms = st.number_input(
        "Bathrooms",
        min_value=1,
        value=2
    )

    floors = st.number_input(
        "Floors",
        min_value=1,
        value=1
    )

with col2:

    year = st.number_input(
        "Year Built",
        min_value=1900,
        max_value=2030,
        value=2015
    )

    garage = st.selectbox(
        "Garage",
        ["Yes","No"]
    )

    condition = st.selectbox(
        "Condition",
        [
            "Excellent",
            "Good",
            "Fair",
            "Poor"
        ]
    )

    location = st.selectbox(
        "Location",
        [
            "Downtown",
            "Rural",
            "Suburban",
            "Urban"
        ]
    )

# -------------------- ENCODING --------------------

garage = 1 if garage=="Yes" else 0

Condition_Excellent = 1 if condition=="Excellent" else 0
Condition_Fair = 1 if condition=="Fair" else 0
Condition_Good = 1 if condition=="Good" else 0
Condition_Poor = 1 if condition=="Poor" else 0

Location_Downtown = 1 if location=="Downtown" else 0
Location_Rural = 1 if location=="Rural" else 0
Location_Suburban = 1 if location=="Suburban" else 0
Location_Urban = 1 if location=="Urban" else 0

# -------------------- BUTTON --------------------

if st.button("Predict Price", use_container_width=True):

    data = np.array([[

        area,
        bedrooms,
        bathrooms,
        floors,
        year,
        garage,

        Condition_Excellent,
        Condition_Fair,
        Condition_Good,
        Condition_Poor,

        Location_Downtown,
        Location_Rural,
        Location_Suburban,
        Location_Urban

    ]])

    data = scaler.transform(data)

    prediction = model.predict(data)

    price = prediction[0][0]

    st.markdown(
        f"""
        <div class='result'>
        Predicted House Price

        <br><br>

        ${price:,.2f}

        </div>
        """,
        unsafe_allow_html=True
    )

# -------------------- FOOTER --------------------

st.markdown(
"""
<div class='footer'>

Developed using Streamlit • TensorFlow • ANN

</div>
""",
unsafe_allow_html=True
)