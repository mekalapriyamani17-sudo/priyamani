import json
import streamlit as st

# Load data
with open("data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

st.set_page_config(page_title="AI Smart Study Recommender", page_icon="📚", layout="wide")

if "completed_topics" not in st.session_state:
    st.session_state.completed_topics = []

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "text": "Hello! I am your study assistant. Choose a subject and level from the left, then ask or click Get Recommendation!"}
    ]

# Sidebar configuration
st.sidebar.header("🔧 Study Configuration")
subject = st.sidebar.selectbox("Choose Subject", list(data.keys()))
level = st.sidebar.selectbox("Choose Level", ["beginner", "intermediate", "advanced"])
weak_topic = st.sidebar.text_input("Weak topic (optional)")

st.sidebar.markdown("---")
if st.sidebar.button("Get Recommendation"):
    topics = data.get(subject, {}).get(level, [])
    if not topics:
        answer = "No data for this subject/level yet." 
    else:
        if weak_topic:
            answer = f"Focus more on '{weak_topic}' and revise: {', '.join(topics)}"
        else:
            answer = f"You should study: {', '.join(topics)}"
        st.session_state.completed_topics = list(set(st.session_state.completed_topics + topics))

    st.session_state.messages.append({"role": "user", "text": f"Recommend for {subject} ({level}). Weak: {weak_topic or 'none'}."})
    st.session_state.messages.append({"role": "assistant", "text": answer})

st.sidebar.markdown("---")
st.sidebar.subheader("📊 Session Progress")
st.sidebar.write(f"Completed topics: {len(st.session_state.completed_topics)}")
for t in sorted(st.session_state.completed_topics):
    st.sidebar.write(f"- {t}")

# Chat area
st.markdown("""
<style>
.chat-box {background:#f6f8fa; border-radius:12px; padding:16px; min-height:430px;}
.message {padding: 12px 16px; border-radius: 18px; margin-bottom: 10px; max-width: 70%; display: inline-block;}
.user {background: #0b93f6; color: white; border-bottom-right-radius: 4px; float: right;}
.assistant {background: #e5e5ea; color: black; border-bottom-left-radius: 4px; float: left;}
.clear {clear: both;}
</style>
""", unsafe_allow_html=True)

st.title("📚 AI Smart Study Recommender (ChatGPT Style)")

with st.container():
    st.markdown('<div class="chat-box">', unsafe_allow_html=True)
    for msg in st.session_state.messages:
        role_class = 'user' if msg['role'] == 'user' else 'assistant'
        st.markdown(f"<div class='message {role_class}'>{msg['text']}</div><div class='clear'></div>", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# Input area
user_input = st.text_input("Type your question, then press Enter:", key="chat_input")
if st.button("Send") or (user_input and st.session_state.get('chat_input') and st.session_state.chat_input != ""):
    if user_input.strip():
        st.session_state.messages.append({"role": "user", "text": user_input})
        query_lower = user_input.lower()
        if "next" in query_lower or "recommend" in query_lower:
            answer = "Use the left panel to select subject/level and click Get Recommendation."
        elif "weak" in query_lower or "hard" in query_lower:
            answer = "Identify your weak topic and we will focus your next study session there." 
        else:
            answer = "Great question! Start learning step-by-step and feel free to ask about topics or resource links."
        st.session_state.messages.append({"role": "assistant", "text": answer})
    st.session_state.chat_input = ""

st.info("Tip: Use the left sidebar to set context and then send messages in the chat window.")

# Add resources section below chat
st.markdown("---")
st.subheader("🔗 Recommended YouTube Resources")
resource_samples = {
    "python": "https://www.youtube.com/watch?v=rfscVS0vtbw",
    "physics": "https://www.youtube.com/watch?v=Q68A2NUuVbI",
    "math": "https://www.youtube.com/watch?v=5P769H0h5Rs",
    "chemistry": "https://www.youtube.com/watch?v=0MyUSqzmMNY",
    "c": "https://www.youtube.com/watch?v=KJgsSFOSQv0",
    "java": "https://www.youtube.com/watch?v=grEKMHGYyns"
}
for subj, link in resource_samples.items():
    st.markdown(f"- **{subj.capitalize()}**: [Watch on YouTube]({link})")

