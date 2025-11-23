GEMINI.md (Prompt for Gemini-CLI)
Bank Transfer System — UV + FastAPI + Streamlit
________________________________________
1. Project Goal
•	Build a bank transfer system using FastAPI (backend) and Streamlit (frontend).
•	Users can create accounts, authenticate with name + pin, and transfer money to each other.
•	Balances must update correctly (sender- → receiver+).
________________________________________
2. Backend Specification (FastAPI)
API Endpoints
1.	POST /create-account
o	Inputs: name, pin_number, initial_balance
o	Creates a new user account.
2.	POST /authenticate
o	Inputs: name, pin_number
o	Returns: authentication result + current bank_balance.
3.	POST /bank-transfer
o	Inputs: sender_name, pin_number, recipients_name, amount
o	Logic:
	Authenticate sender.
	Check sufficient balance.
	Deduct from sender.
	Add to recipient.
o	Returns updated balances.
Data Storage
•	Use an in-memory dictionary:
•	accounts = {
•	  "sami": {"pin": "1234", "balance": 1000},
•	  "wahab": {"pin": "1111", "balance": 2000}
•	}
Business Logic Requirements
•	Name must be unique when creating accounts.
•	Sender must have enough funds.
•	After transfer, balances must persist in memory.
•	Re-authentication should show updated balance.
Backend Run Command
uv run uvicorn main:app --reload
________________________________________
3. Frontend Specification (Streamlit)
Required Pages
1.	Create Account Page
2.	Authenticate/Login Page
3.	Bank Transfer Page
4.	View Updated Balance Page
UI Requirements
•	Use requests to call FastAPI API endpoints.
•	Use st.session_state to store:
o	logged-in username
o	last transfer info
o	updated balance
Frontend Run Command
streamlit run app.py
________________________________________
4. UV Project Setup
Commands
•	Create environment:
•	uv venv
•	Activate:
•	.venv\Scripts\activate
•	Install dependencies:
•	uv pip install fastapi "uvicorn[standard]" streamlit python-dotenv requests
________________________________________
5. Development Workflow (Gemini-CLI should follow)
1.	Generate main.py containing:
o	FastAPI app
o	Data store
o	All endpoints
o	All business logic
2.	Generate app.py containing:
o	Streamlit UI pages
o	Forms for creating accounts
o	Login/authentication UI
o	Transfer UI
o	Balance view UI
3.	Ensure code follows:
o	Clean structure
o	Readability
o	SOLID principles
o	Error handling
4.	Produce testable, production-ready code.
5.	Confirm all APIs follow the homework rules:
o	Authenticate
o	Transfer
o	Re-authenticate receiver
o	Verify updated balance
