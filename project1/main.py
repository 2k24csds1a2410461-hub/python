import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:5000"

st.title("🔑 Login Portal")
st.write("Welcome! Use the sidebar to choose Login or Signup.")

choice = st.sidebar.selectbox("Menu", ["Login", "Signup"])

if choice == "Signup":
    st.subheader("📝 Create Account")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    role = st.selectbox("Role", ["user", "admin"])
    if st.button("Create Account"):
        try:
            res = requests.post(f"{BASE_URL}/signup", json={
                "username": username,
                "password": password,
                "role": role
            })
            st.write("Response:", res.status_code, res.text)  # Debug output
            if res.status_code == 200:
                st.success(res.json()["message"])
            else:
                st.error("Signup failed")
        except Exception as e:
            st.error(f"Error: {e}")

elif choice == "Login":
    st.subheader("🔐 Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        try:
            res = requests.post(f"{BASE_URL}/login", json={
                "username": username,
                "password": password
            })
            st.write("Response:", res.status_code, res.text)  # Debug output
            if res.status_code == 200:
                role = res.json()["role"]
                st.success("Login successful!")
                if role == "admin":
                    st.subheader("📊 Admin Dashboard")
                    st.write("Manage users, view analytics, etc.")
                else:
                    st.subheader("👤 User Dashboard")
                    st.write("Welcome to your personal dashboard!")
            else:
                st.error("Invalid credentials")
        except Exception as e:
            st.error(f"Error: {e}")