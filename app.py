import streamlit as st
import pandas as pd
import random
from database import signup_user, login_user

st.set_page_config(page_title="AQI Predictor - Islamabad", layout="wide")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# --- LOGIN / SIGNUP ---
if not st.session_state.logged_in:
    st.title("AQI Predictor - Islamabad")
    st.write("Predict Air Quality Index for Islamabad / Lahore")

    tab1, tab2 = st.tabs(["Login", "Signup"])

    with tab1:
        email = st.text_input("Email", key="login_email")
        pwd = st.text_input("Password", type="password", key="login_pwd")
        if st.button("Login"):
            if not email or not pwd:
                st.error("Please fill all fields")
            else:
                ok, msg = login_user(email, pwd)
                if ok:
                    st.session_state.logged_in = True
                    st.session_state.user = msg
                    st.rerun()
                else:
                    st.error(msg)

    with tab2:
        name = st.text_input("Full Name")
        email2 = st.text_input("Email", key="signup_email")
        pwd2 = st.text_input("Password", type="password", key="signup_pwd")
        if st.button("Create Account"):
            if not name or not email2 or not pwd2:
                st.error("Please fill all fields")
            elif len(pwd2) < 6:
                st.error("Password must be 6+ characters")
            elif "@" not in email2:
                st.error("Enter valid email")
            else:
                ok, msg = signup_user(name, email2, pwd2)
                if ok: st.success(msg)
                else: st.error(msg)
    st.stop()

# --- DASHBOARD AFTER LOGIN ---
st.sidebar.write(f"Welcome, {st.session_state.user}")
if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()

st.title("Islamabad AQI Dashboard")

col1, col2, col3 = st.columns(3)
col1.metric("Today's AQI", "165", "Unhealthy")
col2.metric("PM 2.5", "98 ug/m3", "+5")
col3.metric("Temperature", "22C", "-1C")

data = pd.DataFrame({
    "Day": ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"],
    "AQI": [140, 155, 165, 150, 178, 190, 165]
})
st.subheader("AQI Last 7 Days")
st.line_chart(data.set_index("Day"))

st.subheader("Predict AQI")
temp = st.slider("Temperature (C)", 0, 45, 22)
humidity = st.slider("Humidity (%)", 0, 100, 55)
pm25 = st.number_input("PM 2.5 value", 0, 500, 98)

if st.button("Predict AQI"):
    predicted = int(pm25 * 1.2 + random.randint(5, 20))
    if predicted < 100:
        st.success(f"Predicted AQI: {predicted} - Moderate")
    else:
        st.error(f"Predicted AQI: {predicted} - Unhealthy")