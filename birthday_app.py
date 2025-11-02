# birthday_romantic.py
import streamlit as st
import random
import time

# --- Page setup ---
st.set_page_config(page_title="💖 Happy Birthday My Love 💋", page_icon="💞", layout="centered")

# --- CSS Styling & Animation ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Great+Vibes&family=Poppins:wght@400;600&display=swap');

    body {
        margin: 0;
        background: radial-gradient(circle at top left, #ff9a9e, #fad0c4, #fbc2eb, #a18cd1);
        background-size: 400% 400%;
        animation: gradientFlow 12s ease infinite;
        color: white;
        text-align: center;
        font-family: 'Poppins', sans-serif;
    }

    @keyframes gradientFlow {
        0% {background-position: 0% 50%;}
        50% {background-position: 100% 50%;}
        100% {background-position: 0% 50%;}
    }

    .title {
        font-family: 'Great Vibes', cursive;
        font-size: 4em;
        margin-top: 1.5em;
        text-shadow: 2px 4px 15px rgba(255, 100, 150, 0.6);
        animation: glow 2s ease-in-out infinite alternate, fadeIn 3s ease-in;
    }

    @keyframes glow {
        from { text-shadow: 0 0 10px #ffb6c1, 0 0 20px #ff69b4, 0 0 30px #ff1493; }
        to { text-shadow: 0 0 20px #ff69b4, 0 0 40px #ff1493, 0 0 60px #db7093; }
    }

    .subtitle {
        font-size: 1.6em;
        margin: 1em auto;
        max-width: 700px;
        line-height: 1.6;
        animation: fadeIn 4s ease-in;
    }

    .emoji {
        font-size: 3em;
        margin-top: 1em;
        animation: float 3s ease-in-out infinite;
    }

    @keyframes fadeIn {
        from {opacity: 0; transform: translateY(20px);}
        to {opacity: 1; transform: translateY(0);}
    }

    @keyframes float {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-15px); }
        100% { transform: translateY(0px); }
    }

    .hearts {
        position: fixed;
        bottom: -10px;
        left: 50%;
        transform: translateX(-50%);
        animation: rise 10s linear infinite;
        font-size: 2em;
        opacity: 0.8;
    }

    @keyframes rise {
        0% { bottom: -10px; opacity: 0; }
        10% { opacity: 1; }
        100% { bottom: 100vh; opacity: 0; }
    }
    </style>

    <div class="title">💖 Happy Birthday My Love 💋</div>
    <div class="title">🥰 My Pretty Lady 🥰</div>
    <div class="title">🎂 CheeseCake 🎂</div>
    <div class="subtitle">
        You are my sunshine, my dream, my heartbeat.<br>
        Today, I celebrate *you* — your smile, your soul, your love. 💞<br>
        Wishing you endless kisses, hugs, and laughter. 💋🎂
    </div>
    <div class="emoji">💋💞💖🥰🎂🎉</div>
""", unsafe_allow_html=True)

# --- Streamlit Balloons animation ---
time.sleep(1)
st.balloons()

# --- Floating heart & kiss animation loop ---
placeholder = st.empty()
romantic_emojis = ["💖", "💞", "💋", "❤️", "💕", "💓", "💗", "💘"]

for _ in range(30):
    row = " ".join(random.choices(romantic_emojis, k=10))
    placeholder.markdown(f"<p style='text-align:center; font-size:1.8em;'>{row}</p>", unsafe_allow_html=True)
    time.sleep(0.3)

placeholder.empty()
