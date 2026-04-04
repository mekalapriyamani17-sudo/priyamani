# 📚 AI Smart Study Recommender

A Streamlit-based personal study assistant that recommends topics and YouTube resources based on your subject, level, and weak areas.

## 🚀 Quick Start

```bash
pip install -r requirements.txt
streamlit run app.py
```

## ✨ Features

| Feature | Description |
|---|---|
| Subject + Level selection | Python, Physics, Math, Chemistry, C, Java × Beginner / Intermediate / Advanced |
| Weak topic focus | Highlight a struggling area and get a targeted plan |
| YouTube resource links | Pre-mapped curated links per topic; falls back to YouTube search for unmapped ones |
| Chat assistant | Rule-based smart replies for common study questions |
| Session progress tracker | See and clear topics covered this session |
| Quick resource panel | One-click intro video per subject |

## 🐛 Bugs Fixed vs Original

- `topic_resources` was referenced **before its definition** in the sidebar button handler — caused a `NameError` crash on first click.
- Broken YouTube URL for `percentages` (`9X5hB.dp`) replaced with a working search link.
- `st.session_state.chat_input = ""` after send had no effect (Streamlit widget state is read-only post-render) — replaced with `st.rerun()`.
- CSS `float`-based chat bubbles replaced with proper flexbox rows to avoid layout overflow.

## 📁 File Structure

```
ai_study/
├── app.py            # Main Streamlit application
├── data.json         # Topic curriculum data
├── requirements.txt  # Python dependencies
└── README.md
```
