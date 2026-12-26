import streamlit as st
import os
from datetime import datetime, timezone
from google import genai
from dotenv import load_dotenv


# 1. Load local .env (Only works on your laptop)
load_dotenv()

# Questions per day (all visitors combined) that may use the owner's web key.
# After that, visitors are asked for their own key.
DAILY_FREE_LIMIT = 20


@st.cache_resource
def shared_usage():
    # One counter shared by every visitor; it resets if the app restarts
    return {"day": None, "count": 0}


def free_questions_left():
    usage = shared_usage()
    today = datetime.now(timezone.utc).date()
    if usage["day"] != today:
        usage["day"] = today
        usage["count"] = 0
    return DAILY_FREE_LIMIT - usage["count"]


# 2. THE FAIL-SAFE KEY CHECK
# A key typed in by the visitor always comes first
api_key = st.session_state.get("user_api_key")
using_shared_key = False
limit_reached = False

# First: Try the Web Secrets (Streamlit Cloud)
try:
    if not api_key and "GEMINI_API_KEY" in st.secrets:
        if free_questions_left() > 0:
            api_key = st.secrets["GEMINI_API_KEY"]
            using_shared_key = True
        else:
            limit_reached = True
except Exception:
    # If secrets.toml is missing (Local Dev), we ignore the error
    pass

# Second: If there are no Web Secrets, check Local .env
# (Streamlit also exposes web secrets here, so skip it once the limit is reached)
if not api_key and not limit_reached:
    api_key = os.getenv("GEMINI_API_KEY")

# 3. USER INPUT FALLBACK (The Friend Fix)
if not api_key:
    if limit_reached:
        st.warning("🔑 Today's free questions are used up. You can continue with your own Gemini API key.")
    else:
        st.warning("🔑 Gemini API Key not found.")
    user_input = st.text_input("Please enter your API Key to continue:", type="password")
    if user_input:
        st.session_state.user_api_key = user_input
        st.rerun()
    else:
        st.info("You can get a free key at [Google AI Studio](https://aistudio.google.com)")
        st.stop()


# 4. INITIALIZE CLIENT
try:
    client = genai.Client(api_key=api_key)
except Exception as e:
    st.error(f"❌ Failed to initialize Gemini client: {e}")
    st.stop()



st.title("Talk to Your Chatbot! 🤖💬")
st.write("This app demonstrates a conversational agent using Google Gemini. The agent can answer questions, provide information and engage in a dialogue with the user. The agent will become autonomous with upgrades over time.")
user_input = st.text_input("Ask Your Question Here")
if st.button("Click Enter"):
    if using_shared_key:
        shared_usage()["count"] += 1
    with st.spinner("Thinking for response..."):
        response = client.models.generate_content(
            model="gemini-2.5-flash", contents=user_input
        )    
    st.write(response.text)