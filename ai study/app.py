import re
import json
import streamlit as st
from urllib.parse import quote_plus

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Study Recommender",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Cached loaders ─────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    with open("data.json", "r", encoding="utf-8") as f:
        return json.load(f)

@st.cache_data
def load_resources():
    return {
        # Python
        "variables":           {"url": "https://www.youtube.com/watch?v=cQT33yu9pY8", "duration": "12 min"},
        "loops":               {"url": "https://www.youtube.com/watch?v=94UHCEmprCY", "duration": "18 min"},
        "functions":           {"url": "https://www.youtube.com/watch?v=NSbOtYzIQI0", "duration": "20 min"},
        "oop":                 {"url": "https://www.youtube.com/watch?v=JeznW_7DlB0", "duration": "60 min"},
        "file handling":       {"url": "https://www.youtube.com/watch?v=Uh2ebFW8OYM", "duration": "20 min"},
        "modules":             {"url": "https://www.youtube.com/watch?v=1RuMJ53Tq-E", "duration": "15 min"},
        "decorators":          {"url": "https://www.youtube.com/watch?v=FsAPt_9Bf3U", "duration": "31 min"},
        "multithreading":      {"url": "https://www.youtube.com/watch?v=IEEhzQoKtQU", "duration": "25 min"},
        "apis":                {"url": "https://www.youtube.com/watch?v=qriL9Qe8pJc", "duration": "20 min"},
        # Physics
        "motion":              {"url": "https://www.youtube.com/watch?v=ZM8ECpBuQYE", "duration": "14 min"},
        "force":               {"url": "https://www.youtube.com/watch?v=ou9YY5AvkSo", "duration": "10 min"},
        "energy":              {"url": "https://www.youtube.com/watch?v=w4QFJb9a8vo", "duration": "12 min"},
        "waves":               {"url": "https://www.youtube.com/watch?v=tIKAiGSYBDY", "duration": "17 min"},
        "thermodynamics":      {"url": "https://www.youtube.com/watch?v=8N6HSCM_Pf0", "duration": "14 min"},
        "quantum physics":     {"url": "https://www.youtube.com/watch?v=IOYyCHGWJq4", "duration": "30 min"},
        "relativity":          {"url": "https://www.youtube.com/watch?v=ev9zrt8Ww08", "duration": "20 min"},
        # Math
        "arithmetic":          {"url": "https://www.youtube.com/watch?v=AMLSMCjVaLs", "duration": "16 min"},
        "fractions":           {"url": "https://www.youtube.com/watch?v=VfMzjBv6Imw", "duration": "18 min"},
        "percentages":         {"url": "https://www.youtube.com/watch?v=JezmjJD8XeY", "duration": "10 min"},
        "algebra":             {"url": "https://www.youtube.com/watch?v=grnP3mduZkM", "duration": "40 min"},
        "geometry":            {"url": "https://www.youtube.com/watch?v=302eJ3TzJQU", "duration": "22 min"},
        "trigonometry":        {"url": "https://www.youtube.com/watch?v=PUB0TaZ7bhA", "duration": "35 min"},
        "calculus":            {"url": "https://www.youtube.com/watch?v=WUvTyaaNkzM", "duration": "20 min"},
        "linear algebra":      {"url": "https://www.youtube.com/watch?v=ZK3O402wf1c", "duration": "45 min"},
        "probability":         {"url": "https://www.youtube.com/watch?v=uzkc-qNVoOk", "duration": "20 min"},
        # Chemistry
        "atoms":               {"url": "https://www.youtube.com/watch?v=FSyAehMdpyI", "duration": "12 min"},
        "periodic table":      {"url": "https://www.youtube.com/watch?v=z6E8p77JCDg", "duration": "18 min"},
        "chemical bonds":      {"url": "https://www.youtube.com/watch?v=QXT4OLQX-Y8", "duration": "15 min"},
        "stoichiometry":       {"url": "https://www.youtube.com/watch?v=UL1jmJaUkaQ", "duration": "20 min"},
        "solutions":           {"url": "https://www.youtube.com/watch?v=piXZ6T365B8", "duration": "16 min"},
        "acids & bases":       {"url": "https://www.youtube.com/watch?v=AcLBMnKmFh8", "duration": "14 min"},
        "organic chemistry":   {"url": "https://www.youtube.com/watch?v=bSMx0NS0XfY", "duration": "30 min"},
        "thermochemistry":     {"url": "https://www.youtube.com/watch?v=SV7U4yAXL5I", "duration": "18 min"},
        "chemical kinetics":   {"url": "https://www.youtube.com/watch?v=wYqQCojggyM", "duration": "22 min"},
        # C
        "c syntax":            {"url": "https://www.youtube.com/watch?v=KJgsSFOSQv0", "duration": "45 min"},
        "data types":          {"url": "https://www.youtube.com/watch?v=87SH2Cn0s9A", "duration": "14 min"},
        "control flow":        {"url": "https://www.youtube.com/watch?v=ngG16TR1oR8", "duration": "18 min"},
        "pointers":            {"url": "https://www.youtube.com/watch?v=zuegQmMdy8M", "duration": "35 min"},
        "structures":          {"url": "https://www.youtube.com/watch?v=3pdncyk4E_0", "duration": "20 min"},
        "memory management":   {"url": "https://www.youtube.com/watch?v=sC5lhwT9Mvk", "duration": "22 min"},
        "file i/o":            {"url": "https://www.youtube.com/watch?v=khoXd2352IM", "duration": "18 min"},
        "concurrency":         {"url": "https://www.youtube.com/watch?v=FZG4UJSZjkQ", "duration": "28 min"},
        # Java
        "java syntax":         {"url": "https://www.youtube.com/watch?v=eIrMbAQSU34", "duration": "50 min"},
        "oop basics":          {"url": "https://www.youtube.com/watch?v=V6mKVRU1evU", "duration": "40 min"},
        "collections":         {"url": "https://www.youtube.com/watch?v=rzA7UJ-hQoI", "duration": "25 min"},
        "exceptions":          {"url": "https://www.youtube.com/watch?v=1XAfapkBQjk", "duration": "20 min"},
        "streams":             {"url": "https://www.youtube.com/watch?v=t1-YZ6bF-g0", "duration": "30 min"},
        "jvm internals":       {"url": "https://www.youtube.com/watch?v=G1ubVOl9IBw", "duration": "25 min"},
        "design patterns":     {"url": "https://www.youtube.com/watch?v=v9ejT8FO-7I", "duration": "60 min"},
        "network programming": {"url": "https://www.youtube.com/watch?v=bM2PQlBd-8M", "duration": "35 min"},
    }

SUBJECT_INTROS = {
    "python":    {"url": "https://www.youtube.com/watch?v=rfscVS0vtbw", "label": "Python Full Course"},
    "physics":   {"url": "https://www.youtube.com/watch?v=b1t41Q3xRM8", "label": "Physics Crash Course"},
    "math":      {"url": "https://www.youtube.com/watch?v=OmJ-4B-mS-Y", "label": "Math Full Course"},
    "chemistry": {"url": "https://www.youtube.com/watch?v=FSyAehMdpyI", "label": "Chemistry Basics"},
    "c":         {"url": "https://www.youtube.com/watch?v=KJgsSFOSQv0", "label": "C Programming"},
    "java":      {"url": "https://www.youtube.com/watch?v=eIrMbAQSU34", "label": "Java Full Course"},
}

SUBJECT_EMOJIS = {
    "python": "🐍", "physics": "⚛️", "math": "📐",
    "chemistry": "🧪", "c": "💻", "java": "☕",
}

# ── Session state ──────────────────────────────────────────────────────────────
def init_state():
    defaults = {
        "completed_topics": [],
        "messages": [{
            "role": "assistant",
            "text": (
                "👋 <strong>Hello! I'm your AI Study Assistant.</strong><br><br>"
                "➊ Pick a <strong>Subject</strong> and <strong>Level</strong> above<br>"
                "➋ Click <strong>⚡ Get My Study Plan</strong><br>"
                "➌ Or type any question below — I'm here to help!"
            ),
        }],
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()
data            = load_data()
topic_resources = load_resources()

# ── Helpers ────────────────────────────────────────────────────────────────────
def md_to_html(text: str) -> str:
    text = text.replace("\n", "<br>")
    text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', text)
    return text

def build_resource_cards(topics: list) -> str:
    cards = []
    for t in topics:
        key  = t.lower()
        info = topic_resources.get(key, {
            "url":      "https://www.youtube.com/results?search_query=" + quote_plus(f"{t} tutorial"),
            "duration": "~45 min",
        })
        cards.append(
            f"<a class='res-card' href='{info['url']}' target='_blank'>"
            f"<span class='res-name'>{t}</span>"
            f"<span class='res-meta'>▶ {info['duration']}</span>"
            f"</a>"
        )
    return "<div class='res-grid'>" + "".join(cards) + "</div>"

def rule_based_reply(query: str, subject: str, level: str) -> str:
    q = query.lower()
    if any(w in q for w in ("hello", "hi", "hey")):
        return f"Hey! 👋 You're set up for <strong>{subject.capitalize()}</strong> · <strong>{level}</strong>. Click <strong>⚡ Get My Study Plan</strong> to begin!"
    if any(w in q for w in ("next", "recommend", "suggest", "what should", "plan")):
        topics = data.get(subject, {}).get(level, [])
        if topics:
            return f"For <strong>{subject.capitalize()} ({level})</strong>, study: <strong>{', '.join(topics)}</strong>. Click <strong>⚡ Get My Study Plan</strong> for video links!"
        return "Select a subject and level above, then click <strong>⚡ Get My Study Plan</strong>."
    if any(w in q for w in ("weak", "hard", "difficult", "struggle", "confus")):
        return "No worries! 💪 Type your weak topic in the <strong>Weak Topic</strong> box above, then click <strong>⚡ Get My Study Plan</strong> for a focused session."
    if any(w in q for w in ("progress", "done", "completed", "finish", "how many")):
        n = len(st.session_state.completed_topics)
        if n == 0:
            return "No topics covered yet this session. Click <strong>⚡ Get My Study Plan</strong> to start! 🚀"
        topics_str = ", ".join(t.capitalize() for t in sorted(st.session_state.completed_topics))
        return f"You've covered <strong>{n} topic(s)</strong> this session: {topics_str}. Keep going! 🔥"
    if any(w in q for w in ("link", "video", "watch", "resource", "youtube")):
        return "Click <strong>⚡ Get My Study Plan</strong> — it gives you curated YouTube videos for every topic! 🎥"
    return (
        f"Good question about <strong>{subject.capitalize()}</strong>! "
        "Use <strong>⚡ Get My Study Plan</strong> for your personalised resource list, "
        "or ask me about your progress, weak topics, or what to study next. 📚"
    )

# ── CSS ────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=Plus+Jakarta+Sans:wght@300;400;500;600&display=swap');

:root {
    --bg:      #080c14;
    --surface: #0f1520;
    --surf2:   #161e2e;
    --border:  #1e2d45;
    --accent:  #3b82f6;
    --accent2: #8b5cf6;
    --text:    #e2e8f6;
    --muted:   #64748b;
    --r:       14px;
}

html, body, .stApp { background: var(--bg) !important; color: var(--text);
                     font-family: 'Plus Jakarta Sans', sans-serif; }
.block-container   { padding: 1.4rem 2rem !important; max-width: 1100px; }

/* ── Hide sidebar completely ── */
#MainMenu, footer, header,
section[data-testid="stSidebar"],
button[data-testid="baseButton-headerNoPadding"],
[data-testid="collapsedControl"] { display: none !important; visibility: hidden !important; }

h1 { font-family:'Syne',sans-serif !important; font-weight:800 !important; font-size:2rem !important;
     background:linear-gradient(100deg,var(--accent),var(--accent2) 55%,#f472b6);
     -webkit-background-clip:text; -webkit-text-fill-color:transparent; margin-bottom:.1rem !important; }

/* ── Widgets ── */
.stSelectbox > div > div,
.stTextInput > div > div > input {
    background: var(--surf2) !important; border: 1px solid var(--border) !important;
    border-radius: 10px !important; color: var(--text) !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
}
.stSelectbox > div > div:focus-within,
.stTextInput > div > div > input:focus { border-color: var(--accent) !important; outline: none !important; }

/* Primary button */
div[data-testid="stButton"]:not(.reset-wrap) button {
    background: linear-gradient(135deg, var(--accent), var(--accent2)) !important;
    color: #fff !important; border: none !important; border-radius: 10px !important;
    font-weight: 600 !important; font-family: 'Plus Jakarta Sans', sans-serif !important;
    transition: opacity .2s, transform .1s;
}
div[data-testid="stButton"]:not(.reset-wrap) button:hover { opacity:.86; transform:translateY(-1px); }

/* Reset button */
.reset-wrap div[data-testid="stButton"] button {
    background: var(--surf2) !important; border: 1px solid var(--border) !important;
    color: var(--muted) !important; border-radius: 10px !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    transition: border-color .2s, color .2s;
}
.reset-wrap div[data-testid="stButton"] button:hover {
    border-color: #ef4444 !important; color: #ef4444 !important; }

/* ── Stats bar ── */
.stats-bar { display:flex; gap:10px; flex-wrap:wrap; margin:1rem 0 .8rem; }
.stat-chip { background:var(--surface); border:1px solid var(--border);
             border-radius:30px; padding:5px 16px; font-size:.82rem;
             display:flex; align-items:center; gap:7px; }
.stat-chip .num { font-family:'Syne',sans-serif; font-weight:700;
                  color:var(--accent); font-size:1rem; }

/* ── Chat ── */
.chat-box { background:var(--surface); border:1px solid var(--border);
            border-radius:var(--r); padding:1.2rem 1.4rem;
            min-height:360px; max-height:440px; overflow-y:auto;
            display:flex; flex-direction:column; gap:12px; }
.msg-row       { display:flex; align-items:flex-end; gap:9px; }
.msg-row.usr   { flex-direction:row-reverse; }
.av            { width:32px; height:32px; border-radius:50%;
                 display:flex; align-items:center; justify-content:center;
                 font-size:.9rem; flex-shrink:0; }
.av.bot        { background:linear-gradient(135deg,var(--accent),var(--accent2)); }
.av.usr        { background:#1e40af; }
.bub           { padding:10px 15px; border-radius:16px; max-width:80%;
                 font-size:.91rem; line-height:1.65; }
.bub.bot       { background:var(--surf2); border:1px solid var(--border);
                 border-bottom-left-radius:4px; color:var(--text); }
.bub.usr       { background:#1e3a8a; color:#dbeafe; border-bottom-right-radius:4px; }

/* ── Resource cards ── */
.res-grid { display:flex; flex-wrap:wrap; gap:8px; margin-top:10px; }
.res-card { display:flex; flex-direction:column; gap:3px;
            background:var(--surf2); border:1px solid var(--border);
            border-radius:10px; padding:8px 14px; text-decoration:none !important;
            transition:border-color .2s, transform .15s; min-width:130px; }
.res-card:hover  { border-color:var(--accent); transform:translateY(-2px); }
.res-name        { color:var(--text) !important; font-weight:600; font-size:.85rem; }
.res-meta        { color:var(--accent) !important; font-size:.76rem; }

/* ── Section label ── */
.sec-lbl { font-family:'Syne',sans-serif; font-weight:700; font-size:.78rem;
           color:var(--muted); letter-spacing:.09em; text-transform:uppercase;
           margin:1.3rem 0 .5rem; }

/* ── Subject intro cards ── */
.subj-grid { display:flex; gap:10px; flex-wrap:wrap; margin-top:.4rem; }
.subj-card { background:var(--surface); border:1px solid var(--border);
             border-radius:12px; padding:14px 16px; text-align:center;
             flex:1; min-width:120px; }
.subj-card .em   { font-size:1.5rem; }
.subj-card .nm   { font-family:'Syne',sans-serif; font-weight:700;
                   font-size:.88rem; margin:6px 0 8px; }
.subj-card a     { background:var(--accent); color:#fff !important;
                   padding:4px 14px; border-radius:20px; font-size:.77rem;
                   text-decoration:none !important; display:inline-block;
                   transition:background .2s; }
.subj-card a:hover { background:var(--accent2); }

/* ── Divider ── */
hr { border-color: var(--border) !important; margin: 1.2rem 0 !important; }
</style>
""", unsafe_allow_html=True)

# ── Header ─────────────────────────────────────────────────────────────────────
st.markdown("<h1>📚 AI Study Recommender</h1>", unsafe_allow_html=True)
st.markdown(
    "<p style='color:#64748b;margin-top:-.3rem;margin-bottom:1rem'>"
    "Choose subject → Get a plan → Watch curated videos → Chat for help</p>",
    unsafe_allow_html=True,
)

# ── Inline control panel ───────────────────────────────────────────────────────
c1, c2, c3, c4, c5 = st.columns([2, 2, 2, 2, 1])
with c1:
    subject = st.selectbox(
        "Subject",
        list(data.keys()),
        format_func=lambda x: f"{SUBJECT_EMOJIS.get(x,'')} {x.capitalize()}",
    )
with c2:
    level = st.selectbox("Level", ["beginner", "intermediate", "advanced"])
with c3:
    weak_topic = st.text_input("Weak Topic (optional)", placeholder="e.g. Pointers")
with c4:
    get_rec = st.button("⚡ Get My Study Plan", use_container_width=True)
with c5:
    st.markdown("<div class='reset-wrap'>", unsafe_allow_html=True)
    reset = st.button("🗑 Reset", use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# ── Reset ──────────────────────────────────────────────────────────────────────
if reset:
    st.session_state.completed_topics = []
    st.session_state.messages = [{
        "role": "assistant",
        "text": "Session cleared! 🗑 Pick a subject and level above to start fresh.",
    }]
    st.rerun()

# ── Get Recommendation ─────────────────────────────────────────────────────────
if get_rec:
    topics = data.get(subject, {}).get(level, [])
    if not topics:
        answer = "⚠️ No topics configured for this combination yet."
    else:
        emoji  = SUBJECT_EMOJIS.get(subject, "")
        header = (
            f"🎯 <strong>Focusing on weak area: '{weak_topic}'</strong> + full plan:<br><br>"
            if weak_topic else
            f"{emoji} <strong>{subject.capitalize()} · {level.capitalize()} Study Plan</strong><br><br>"
        )
        topics_line = "Topics covered: " + " · ".join(f"<strong>{t}</strong>" for t in topics)
        answer = header + topics_line + build_resource_cards(topics)
        st.session_state.completed_topics = list(
            set(st.session_state.completed_topics + [t.lower() for t in topics])
        )

    user_msg = (
        f"{SUBJECT_EMOJIS.get(subject,'')} {subject.capitalize()} ({level})"
        + (f" — weak: {weak_topic}" if weak_topic else "")
    )
    st.session_state.messages.append({"role": "user",      "text": user_msg})
    st.session_state.messages.append({"role": "assistant", "text": answer})

# ── Stats bar ─────────────────────────────────────────────────────────────────
n        = len(st.session_state.completed_topics)
done_str = (", ".join(t.capitalize() for t in sorted(st.session_state.completed_topics))
            if n else "none yet")
st.markdown(
    f"""<div class='stats-bar'>
        <div class='stat-chip'>{SUBJECT_EMOJIS.get(subject,'')}
            Subject: <span class='num'>{subject.capitalize()}</span></div>
        <div class='stat-chip'>🎯 Level: <span class='num'>{level.capitalize()}</span></div>
        <div class='stat-chip'>✅ Done: <span class='num'>{n}</span></div>
        <div class='stat-chip' style='color:#64748b;font-size:.78rem'>{done_str}</div>
    </div>""",
    unsafe_allow_html=True,
)

# ── Chat display ───────────────────────────────────────────────────────────────
st.markdown("<div class='sec-lbl'>💬 Chat</div>", unsafe_allow_html=True)
chat_html = "<div class='chat-box'>"
for msg in st.session_state.messages:
    is_usr  = msg["role"] == "user"
    row_cls = "usr" if is_usr else ""
    av_cls  = "usr" if is_usr else "bot"
    icon    = "👤" if is_usr else "🤖"
    bub_cls = "usr" if is_usr else "bot"
    text    = md_to_html(msg["text"])
    chat_html += (
        f"<div class='msg-row {row_cls}'>"
        f"<div class='av {av_cls}'>{icon}</div>"
        f"<div class='bub {bub_cls}'>{text}</div>"
        f"</div>"
    )
chat_html += "</div>"
st.markdown(chat_html, unsafe_allow_html=True)

# ── Chat input ────────────────────────────────────────────────────────────────
ci1, ci2 = st.columns([7, 1])
with ci1:
    user_input = st.text_input(
        "msg", label_visibility="collapsed",
        placeholder="Ask anything… e.g. 'what should I study next?' or 'show my progress'",
        key="chat_input",
    )
with ci2:
    send = st.button("Send ➤", use_container_width=True)

if send and user_input.strip():
    q = user_input.strip()
    st.session_state.messages.append({"role": "user",      "text": q})
    st.session_state.messages.append({"role": "assistant", "text": rule_based_reply(q, subject, level)})
    st.rerun()

# ── Subject intro cards ────────────────────────────────────────────────────────
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("<div class='sec-lbl'>🎬 Full Intro Videos by Subject</div>", unsafe_allow_html=True)
card_html = "<div class='subj-grid'>"
for subj, info in SUBJECT_INTROS.items():
    card_html += (
        f"<div class='subj-card'>"
        f"<div class='em'>{SUBJECT_EMOJIS.get(subj,'📖')}</div>"
        f"<div class='nm'>{subj.capitalize()}</div>"
        f"<a href='{info['url']}' target='_blank'>▶ Watch</a>"
        f"</div>"
    )
card_html += "</div>"
st.markdown(card_html, unsafe_allow_html=True)
