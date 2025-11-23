# main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict

app = FastAPI(title="Bank Transfer System")

# In-memory storage for user accounts
accounts: Dict[str, Dict[str, float]] = {}

# ----------------------------
# Models
# ----------------------------
class CreateAccountModel(BaseModel):
    name: str
    pin_number: str
    initial_balance: float

class AuthenticateModel(BaseModel):
    name: str
    pin_number: str

class BankTransferModel(BaseModel):
    sender_name: str
    pin_number: str
    recipients_name: str
    amount: float

# ----------------------------
# Helper Functions (SOLID + Golden Rules)
# ----------------------------
def authenticate_user(name: str, pin_number: str):
    user = accounts.get(name)
    if not user or user["pin"] != pin_number:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return user

def validate_transfer(sender: Dict, amount: float):
    if sender["balance"] < amount:
        raise HTTPException(status_code=400, detail="Insufficient balance")

# ----------------------------
# API Endpoints
# ----------------------------

@app.post("/create-account")
def create_account(data: CreateAccountModel):
    if data.name in accounts:
        raise HTTPException(status_code=400, detail="User already exists")
    accounts[data.name] = {
        "pin": data.pin_number,
        "balance": data.initial_balance
    }
    return {"message": f"Account created successfully for {data.name}"}

@app.post("/authenticate")
def authenticate(data: AuthenticateModel):
    user = authenticate_user(data.name, data.pin_number)
    return {"authenticated": True, "balance": user["balance"]}

@app.post("/bank-transfer")
def bank_transfer(data: BankTransferModel):
    # Authenticate sender
    sender = authenticate_user(data.sender_name, data.pin_number)

    # Validate recipient exists
    recipient = accounts.get(data.recipients_name)
    if not recipient:
        raise HTTPException(status_code=404, detail="Recipient not found")

    # Validate sender has sufficient funds
    validate_transfer(sender, data.amount)

    # Perform transfer
    sender["balance"] -= data.amount
    recipient["balance"] += data.amount

    return {
        "message": "Transfer successful",
        "sender_balance": sender["balance"],
        "receiver_balance": recipient["balance"]
    }