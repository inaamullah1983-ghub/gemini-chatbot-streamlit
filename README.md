# Gemini Chatbot

A simple AI chatbot built with [Streamlit](https://streamlit.io) and Google Gemini. Type a question and get an answer.

**[Try it online](https://chatbot-app-first-nlkj4fdl9cafv4b7sswxbh.streamlit.app/)**

Each question is answered on its own. The chatbot does not remember earlier questions.

## Free questions

On the online version:

1. You can ask 3 questions straight away.
2. Sign in to get 3 more.
3. After that, add your own Gemini API key from [Google AI Studio](https://aistudio.google.com).

All visitors share a limit of 20 free questions a day. Once it is reached, you need your own key to continue.

## Run it on Windows

1. Install [Python](https://www.python.org) 3.11 or newer and tick **Add Python to PATH**.
2. Download this project with **Code > Download ZIP** and extract it.
3. Double-click `start_chatbot.bat`. The first run installs the required packages.
4. Enter your Gemini API key when asked.

To avoid entering the key every time, create a file named `.env` in the project folder:

```
GEMINI_API_KEY=your-key-here
```

Never share or upload this file.

## Run it on macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Host it on Streamlit Community Cloud

Deploy `app.py` with Python 3.11 or newer, then add your key under **Settings > Secrets**:

```toml
GEMINI_API_KEY = "your-key-here"
```

### Google sign-in

Without this setup, the app asks for an email address and does not verify it. To use Google sign-in instead:

1. In the [Google Auth Platform](https://console.cloud.google.com/auth/overview), create a client of type **Web application**.
2. Add `https://your-app.streamlit.app/oauth2callback` as an authorized redirect URI.
3. Add this to your secrets, **below** `GEMINI_API_KEY`:

```toml
[auth]
redirect_uri = "https://your-app.streamlit.app/oauth2callback"
cookie_secret = "a-long-random-string"
client_id = "your-client-id"
client_secret = "your-client-secret"
server_metadata_url = "https://accounts.google.com/.well-known/openid-configuration"
```

### Limits

The free question limits are set at the top of `app.py`. The counts are kept in memory, so they reset when the app restarts.

## Privacy

- Questions are sent to Google Gemini to be answered.
- Email addresses are only used to count free questions. They are held in memory and are not saved to a file or database.
- If you sign in with Google, a cookie keeps you signed in on your browser for up to 30 days, or until you sign out.
- A key you type in is kept only for your current visit.

## License

Copyright (c) 2026 Inaam Ullah. All rights reserved. See [LICENSE](LICENSE).
