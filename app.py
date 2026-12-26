import os
import re
from datetime import datetime, timezone

import streamlit as st
from dotenv import load_dotenv
from google import genai

# Load local .env (only exists on your own computer)
load_dotenv()

# --- SETTINGS ---
MODEL = "gemini-2.5-flash"
FREE_QUESTIONS = 3        # before a visitor is asked to sign in
SIGNED_IN_QUESTIONS = 3   # extra per email per day, before their own key is needed
DAILY_FREE_LIMIT = 20     # per day on the owner's key, all visitors combined


@st.cache_resource
def usage_store():
    # Shared by all visitors, kept in memory only; it resets if the app restarts
    return {"day": None, "total": 0, "emails": {}}


def todays_usage():
    usage = usage_store()
    today = datetime.now(timezone.utc).date()
    if usage["day"] != today:
        usage.update(day=today, total=0, emails={})
    return usage


# --- PAGE ---
st.title("Talk to Your Chatbot! 🤖💬")
st.write(
    "A simple AI chatbot powered by Google Gemini. Ask a question and get an answer. "
    "Each question is answered on its own, so include all the details you need."
)

# --- WHICH KEY TO USE, AND WHETHER THE VISITOR MUST DO SOMETHING FIRST ---
state = st.session_state
try:
    google_sign_in = "auth" in st.secrets  # see "Google sign-in" in README.md
except Exception:
    google_sign_in = False

if google_sign_in:
    email = st.user.email if st.user.is_logged_in else None
else:
    email = state.get("email")
api_key = state.get("user_api_key")  # a visitor's own key always comes first
using_owner_key = False
questions_left = None
gate = None

if not api_key:
    try:
        api_key = st.secrets["GEMINI_API_KEY"]  # Streamlit Cloud
        using_owner_key = True
    except Exception:
        api_key = os.getenv("GEMINI_API_KEY")  # local .env, no question limits

if using_owner_key:
    usage = todays_usage()
    if email:
        questions_left = SIGNED_IN_QUESTIONS - usage["emails"].get(email, 0)
    else:
        questions_left = FREE_QUESTIONS - state.get("free_used", 0)

    if usage["total"] >= DAILY_FREE_LIMIT:
        gate = "daily_limit"
    elif questions_left <= 0:
        gate = "own_key" if email else "sign_in"
elif not api_key:
    gate = "no_key"

# --- SIGN IN, OWN KEY, OR ASK A QUESTION ---
if gate == "sign_in" and google_sign_in:
    st.info(f"Sign in to get {SIGNED_IN_QUESTIONS} more free questions.")
    st.button("Sign in with Google", type="primary", on_click=st.login)
    st.caption("Your email is used only to count your free questions today.")

elif gate == "sign_in":
    st.info(f"Enter your email to get {SIGNED_IN_QUESTIONS} more free questions.")
    with st.form("sign_in"):
        entered = st.text_input("Email address")
        st.caption("Used only to count your free questions today. It is not saved or shared.")
        if st.form_submit_button("Continue"):
            entered = entered.strip().lower()
            if re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", entered):
                state.email = entered
                st.rerun()
            st.error("Please enter a valid email address.")

elif gate:
    st.info({
        "own_key": "You have used your free questions. Add your own Gemini API key to continue.",
        "daily_limit": "Today's free questions are used up. Add your own Gemini API key to continue.",
        "no_key": "Add your Gemini API key to start.",
    }[gate])
    with st.form("own_key"):
        entered = st.text_input("Gemini API key", type="password")
        st.caption(
            "Used only for this visit and not saved. "
            "Get a key at [Google AI Studio](https://aistudio.google.com)."
        )
        if st.form_submit_button("Continue"):
            if entered.strip():
                state.user_api_key = entered.strip()
                st.rerun()
            st.error("Please enter your API key.")

else:
    question = st.text_input("Ask Your Question Here")
    if st.button("Click Enter"):
        if not question.strip():
            st.warning("Please type a question first.")
        else:
            if using_owner_key:
                usage["total"] += 1
                if email:
                    usage["emails"][email] = usage["emails"].get(email, 0) + 1
                else:
                    state.free_used = state.get("free_used", 0) + 1
            with st.spinner("Thinking for response..."):
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(model=MODEL, contents=question)
            state.last_answer = response.text
            st.rerun()
    if questions_left is not None:
        st.caption(f"Free questions left: {questions_left}")

# Stays visible when the sign-in or key form appears
if state.get("last_answer"):
    st.write(state.last_answer)

if google_sign_in and email:
    with st.sidebar:
        st.caption(f"Signed in as {email}")
        st.button("Sign out", on_click=st.logout)
