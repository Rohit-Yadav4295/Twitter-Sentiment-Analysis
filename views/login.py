import streamlit as st
from controllers.auth_controller import authenticate, register_user

import streamlit as st
from controllers.auth_controller import authenticate, register_user

def login_page():
    st.title("🔒 Twitter Sentiment Analysis - Login / Sign Up")
    menu = ["Login","Sign Up"]
    choice = st.selectbox("Menu", menu)

    if choice == "Login":
        username = st.text_input("Username", key="login_username")
        password = st.text_input("Password", type="password", key="login_password")
        if st.button("Login"):
            if authenticate(username, password):
                st.session_state['logged_in'] = True
                st.session_state['username'] = username
                st.session_state['page'] = 'Dashboard'  # Automatically go to Dashboard after login

            else:
                st.error("Invalid credentials")

    elif choice == "Sign Up":
        username = st.text_input("Choose Username", key="signup_username")
        password = st.text_input("Choose Password", type="password", key="signup_password")
        if st.button("Sign Up"):
            if register_user(username, password):
                st.success("User created successfully! Please log in.")
            else:
                st.error("Username already exists")
