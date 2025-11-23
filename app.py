# app.py
import streamlit as st
import requests

BASE_URL = "http://localhost:8000"

st.set_page_config(page_title="Bank Transfer System", layout="wide")

# ----------------------------
# Session State
# ----------------------------
if "user" not in st.session_state:
    st.session_state.user = None

# ----------------------------
# Helper Functions
# ----------------------------
def create_account(name, pin, balance):
    payload = {"name": name, "pin_number": pin, "initial_balance": balance}
    response = requests.post(f"{BASE_URL}/create-account", json=payload)
    return response.json()

def authenticate(name, pin):
    payload = {"name": name, "pin_number": pin}
    response = requests.post(f"{BASE_URL}/authenticate", json=payload)
    return response.json()

def bank_transfer(sender, pin, recipient, amount):
    payload = {
        "sender_name": sender,
        "pin_number": pin,
        "recipients_name": recipient,
        "amount": amount
    }
    response = requests.post(f"{BASE_URL}/bank-transfer", json=payload)
    return response.json()

# ----------------------------
# Streamlit Pages
# ----------------------------
st.title("💰 Bank Transfer System")

menu = ["Create Account", "Login / Authenticate", "Bank Transfer", "View Balance"]
choice = st.sidebar.selectbox("Menu", menu)

# ----------------------------
# 1. Create Account
# ----------------------------
if choice == "Create Account":
    st.header("Create New Account")
    name = st.text_input("Name")
    pin = st.text_input("PIN", type="password")
    balance = st.number_input("Initial Balance", min_value=0.0, value=0.0)

    if st.button("Create Account"):
        try:
            result = create_account(name, pin, balance)
            st.success(result["message"])
        except Exception as e:
            st.error(e)

# ----------------------------
# 2. Authenticate
# ----------------------------
elif choice == "Login / Authenticate":
    st.header("Login / Authenticate")
    name = st.text_input("Name", key="auth_name")
    pin = st.text_input("PIN", type="password", key="auth_pin")

    if st.button("Authenticate"):
        try:
            result = authenticate(name, pin)
            if result.get("authenticated"):
                st.session_state.user = name
                st.success(f"Authenticated! Current Balance: ${result['balance']}")
        except Exception as e:
            st.error(e)

# ----------------------------
# 3. Bank Transfer
# ----------------------------
elif choice == "Bank Transfer":
    st.header("Transfer Money")
    if not st.session_state.user:
        st.warning("Please authenticate first!")
    else:
        recipient = st.text_input("Recipient Name")
        amount = st.number_input("Amount to Transfer", min_value=0.0, value=0.0)
        pin = st.text_input("Your PIN", type="password", key="transfer_pin")

        if st.button("Transfer"):
            try:
                result = bank_transfer(st.session_state.user, pin, recipient, amount)
                st.success(result["message"])
                st.info(f"Your New Balance: ${result['sender_balance']}\nRecipient Balance: ${result['receiver_balance']}")
            except Exception as e:
                st.error(e)

# ----------------------------
# 4. View Updated Balance
# ----------------------------
elif choice == "View Balance":
    st.header("Your Account Balance")
    if not st.session_state.user:
        st.warning("Please authenticate first!")
    else:
        pin = st.text_input("Enter PIN to view balance", type="password", key="view_balance_pin")
        if st.button("View Balance"):
            try:
                result = authenticate(st.session_state.user, pin)
                st.success(f"Current Balance: ${result['balance']}")
            except Exception as e:
                st.error(e)
