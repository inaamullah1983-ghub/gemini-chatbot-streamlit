# Gemini Chatbot

A simple AI chatbot built with [Streamlit](https://streamlit.io) and Google Gemini. Type a question and get an answer.

**[Try it online](https://chatbot-app-first-nlkj4fdl9cafv4b7sswxbh.streamlit.app/)**

Each question is answered on its own. The chatbot does not remember earlier questions.

## Free questions

On the online version:

1. You can ask 3 questions straight away.
2. Enter your email address to get 3 more.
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

The free question limits are set at the top of `app.py`. The counts are kept in memory, so they reset when the app restarts.

## Privacy

- Questions are sent to Google Gemini to be answered.
- Email addresses are only used to count free questions. They are held in memory and are not saved to a file or database.
- A key you type in is kept only for your current visit.

## License

Copyright (c) 2026 Inaam Ullah. All rights reserved. See [LICENSE](LICENSE).
