import streamlit as st
import plotly.express as px

from chatbox.emotion import detect_emotion
from chatbox.safety import check_crisis, crisis_response
from chatbox.responder import generate_response
from analytics.mood_tracker import log_mood, get_mood_dataframe

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Mental Health Chatbot",
    page_icon="🧠",
    layout="wide"
)

# ---------------- SIDEBAR ----------------
st.sidebar.title("📌 Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Chatbot", "Mood Analytics"]
)

# ---------------- CHATBOT PAGE ----------------
if page == "Chatbot":
    st.title("🧠 Mental Health Chatbot")
    st.write("Talk freely. I'm here to listen 💙")

    user_text = st.chat_input("Type how you're feeling...")

    if user_text:
        # Safety check FIRST
        if check_crisis(user_text):
            st.markdown("**🧍 You:** " + user_text)
            st.error(crisis_response())
        else:
            # Emotion detection
            result = detect_emotion(user_text)
            emotion = result["emotion"]
            confidence = result["confidence"]

            # Log mood
            log_mood(user_text, emotion, confidence)

            # Generate response
            bot_reply = generate_response(emotion)

            st.markdown(f"**🧍 You:** {user_text}")
            st.markdown(f"**🤖 Bot:** {bot_reply}")
            st.markdown(
                f"🧠 *Detected emotion:* `{emotion}` "
                f"(confidence: {confidence:.2f})"
            )

# ---------------- ANALYTICS PAGE ----------------
if page == "Mood Analytics":
    st.title("📊 Mood Analytics Dashboard")

    df = get_mood_dataframe()

    if df.empty:
        st.info("No mood data available yet. Start chatting first!")
    else:
        # Emotion frequency chart
        emotion_counts = df["emotion"].value_counts().reset_index()
        emotion_counts.columns = ["emotion", "count"]

        fig1 = px.bar(
            emotion_counts,
            x="emotion",
            y="count",
            title="Emotion Frequency"
        )
        st.plotly_chart(fig1, use_container_width=True)

        # Mood timeline
        fig2 = px.scatter(
            df,
            x="timestamp",
            y="emotion",
            color="emotion",
            title="Mood Timeline"
        )
        st.plotly_chart(fig2, use_container_width=True)
