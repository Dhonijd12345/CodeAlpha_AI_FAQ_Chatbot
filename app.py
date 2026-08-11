
"""
Streamlit user interface for the Global Tech Knowledge Assistant.
Implements a premium ChatGPT-inspired interface with category filters, session caching, 
suggested questions, export operations, and metadata visualization.
"""

from datetime import datetime
import streamlit as st
from PIL import Image

import config
from logger import logger
from chatbot import FAQChatbot
from utils import export_chat_to_json, export_chat_to_csv


# ----------------------------------------------------
# PAGE CONFIGURATION
# ----------------------------------------------------
st.set_page_config(
    page_title=config.APP_TITLE,
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ----------------------------------------------------
# PREMIUM CUSTOM CSS INJECTION
# ----------------------------------------------------
def build_theme_css(light_mode: bool) -> str:
    if light_mode:
        bg1 = "#f0f2f5"
        bg2 = "#e8ecf1"
        text = "#1a1a2e"
        muted = "#2d3748"
        panel = "#ffffff"
        panel_alt = "#f7f8fa"
        border = "#d1d5db"
        input_bg = "#ffffff"
        card = "#ffffff"
        accent = "#6d28d9"
        sidebar_bg = "#ffffff"
        chat_user_bg = "linear-gradient(135deg, #6d28d9, #4f46e5)"
        chat_user_text = "#ffffff"
        chat_bot_bg = "#f3f4f6"
        chat_bot_text = "#1a1a2e"
        hero_bg = "linear-gradient(135deg, #ede9fe 0%, #dbeafe 50%, #fce7f3 100%)"
        hero_text = "#1a1a2e"
        hero_sub = "#374151"
        meta_bg = "#f9fafb"
        input_text = "#1a1a2e"
        placeholder_color = "#6b7280"
        badge_text_high = "#065f46"
        badge_bg_high = "#d1fae5"
        badge_text_mid = "#92400e"
        badge_bg_mid = "#fef3c7"
        badge_text_low = "#991b1b"
        badge_bg_low = "#fee2e2"
    else:
        bg1 = "#0f0f23"
        bg2 = "#1a1a3e"
        text = "#e8eaed"
        muted = "#b0b8c4"
        panel = "#1e1e3f"
        panel_alt = "#252547"
        border = "#3a3a5c"
        input_bg = "#252547"
        card = "#1e1e3f"
        accent = "#a78bfa"
        sidebar_bg = "#16163a"
        chat_user_bg = "linear-gradient(135deg, #7c3aed, #6366f1)"
        chat_user_text = "#ffffff"
        chat_bot_bg = "#252547"
        chat_bot_text = "#e8eaed"
        hero_bg = "linear-gradient(135deg, rgba(124,58,237,0.25), rgba(99,102,241,0.20), rgba(236,72,153,0.15))"
        hero_text = "#f1f5f9"
        hero_sub = "#cbd5e1"
        meta_bg = "#252547"
        input_text = "#e8eaed"
        placeholder_color = "#94a3b8"
        badge_text_high = "#34d399"
        badge_bg_high = "rgba(52,211,153,0.15)"
        badge_text_mid = "#fbbf24"
        badge_bg_mid = "rgba(251,191,36,0.15)"
        badge_text_low = "#f87171"
        badge_bg_low = "rgba(248,113,113,0.15)"

    return f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Outfit:wght@400;600;700;800;900&display=swap');

        /* ======= GLOBAL RESET ======= */
        html, body, [class*="css"] {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            color: {text} !important;
        }}

        .stApp {{
            background: linear-gradient(160deg, {bg1} 0%, {bg2} 100%);
        }}

        .block-container {{
            padding-top: 1rem;
            padding-bottom: 2rem;
            max-width: 1200px;
        }}

        /* ======= TYPOGRAPHY ======= */
        h1, h2, h3, h4 {{
            font-family: 'Outfit', sans-serif;
            color: {text} !important;
            font-weight: 800 !important;
        }}

        p, span, div, li, label {{
            color: {text} !important;
        }}

        /* ======= HEADER BANNER ======= */
        .header-banner {{
            background: {hero_bg};
            border: 1px solid {border};
            border-radius: 20px;
            padding: 2rem 2.2rem;
            margin-bottom: 1.2rem;
            box-shadow: 0 8px 32px rgba(0,0,0,0.12);
        }}

        .header-title {{
            color: {accent} !important;
            font-family: 'Outfit', sans-serif;
            font-size: 2.4rem;
            font-weight: 900;
            margin: 0;
            letter-spacing: -0.03em;
        }}

        .header-subtitle {{
            color: {hero_sub} !important;
            font-size: 1.05rem;
            margin-top: 0.5rem;
            margin-bottom: 0;
            font-weight: 600;
            line-height: 1.7;
        }}

        /* ======= HERO WELCOME CARD ======= */
        .hero-card {{
            display: grid;
            grid-template-columns: 1.5fr 1fr;
            gap: 1.5rem;
            background: {hero_bg};
            border: 1px solid {border};
            border-radius: 20px;
            padding: 1.8rem 2rem;
            margin-bottom: 1.2rem;
            box-shadow: 0 8px 32px rgba(0,0,0,0.10);
            position: relative;
            overflow: hidden;
        }}

        .hero-pill {{
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            background: {accent};
            color: #ffffff !important;
            padding: 0.4rem 0.85rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 700;
            margin-bottom: 0.8rem;
            letter-spacing: 0.02em;
            text-transform: uppercase;
        }}

        .hero-title {{
            font-family: 'Outfit', sans-serif;
            font-size: 1.6rem;
            font-weight: 900;
            margin: 0 0 0.5rem 0;
            color: {hero_text} !important;
            line-height: 1.3;
        }}

        .hero-copy {{
            color: {hero_sub} !important;
            line-height: 1.7;
            font-size: 1rem;
            margin: 0;
            font-weight: 500;
        }}

        .hero-metrics {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.6rem;
            margin-top: 1rem;
        }}

        .hero-metric {{
            background: {card};
            border: 1px solid {border};
            border-radius: 12px;
            padding: 0.55rem 0.85rem;
            font-size: 0.85rem;
            font-weight: 700;
            color: {text} !important;
        }}

        .hero-panel {{
            background: {card};
            border: 1px solid {border};
            border-radius: 16px;
            padding: 1.1rem 1.2rem;
        }}

        .hero-panel-title {{
            font-size: 0.85rem;
            font-weight: 800;
            color: {accent} !important;
            margin-bottom: 0.6rem;
            letter-spacing: 0.04em;
            text-transform: uppercase;
        }}

        .hero-panel-list {{
            display: grid;
            gap: 0.5rem;
            font-size: 0.92rem;
            color: {text} !important;
            font-weight: 600;
        }}

        .hero-panel-list div {{
            color: {text} !important;
        }}

        /* ======= FLOATING AVATAR ======= */
        .floating-avatar {{
            position: fixed;
            right: 24px;
            bottom: 24px;
            z-index: 9999;
            display: flex;
            align-items: center;
            gap: 0.6rem;
            background: linear-gradient(135deg, #7c3aed, #6366f1);
            color: #ffffff !important;
            border-radius: 999px;
            padding: 0.55rem 0.9rem 0.55rem 0.55rem;
            box-shadow: 0 8px 24px rgba(124,58,237,0.35);
            animation: floaty 2.8s ease-in-out infinite;
        }}

        .floating-avatar-icon {{
            width: 42px;
            height: 42px;
            display: grid;
            place-items: center;
            border-radius: 50%;
            background: rgba(255,255,255,0.20);
            font-size: 1.15rem;
            animation: pulseGlow 2.2s infinite ease-in-out;
        }}

        .floating-avatar-label {{
            font-weight: 800;
            font-size: 0.88rem;
            color: #ffffff !important;
        }}

        /* ======= CONFIDENCE BADGES ======= */
        .metric-badge {{
            display: inline-flex;
            align-items: center;
            padding: 0.35rem 0.9rem;
            border-radius: 9999px;
            font-size: 0.8rem;
            font-weight: 700;
            text-transform: uppercase;
            margin-right: 0.5rem;
            letter-spacing: 0.03em;
        }}

        .badge-high {{
            background: {badge_bg_high};
            color: {badge_text_high} !important;
            border: 1px solid {badge_text_high};
        }}

        .badge-mid {{
            background: {badge_bg_mid};
            color: {badge_text_mid} !important;
            border: 1px solid {badge_text_mid};
        }}

        .badge-low {{
            background: {badge_bg_low};
            color: {badge_text_low} !important;
            border: 1px solid {badge_text_low};
        }}

        /* ======= METADATA BOX ======= */
        .metadata-box {{
            background: {meta_bg};
            border: 1px solid {border};
            border-radius: 12px;
            padding: 0.75rem 1rem;
            margin-top: 0.5rem;
            font-size: 0.9rem;
            color: {text} !important;
            line-height: 1.6;
        }}

        .metadata-box span, .metadata-box em, .metadata-box strong {{
            color: {text} !important;
        }}

        /* ======= SIDEBAR ======= */
        [data-testid="stSidebar"] {{
            background: {sidebar_bg} !important;
            border-right: 1px solid {border};
        }}

        .sidebar-header {{
            font-family: 'Outfit', sans-serif;
            font-weight: 800;
            font-size: 1.05rem;
            margin-bottom: 0.7rem;
            color: {text} !important;
        }}

        /* ======= BUTTONS ======= */
        div.stButton > button:first-child {{
            background: {card};
            color: {text} !important;
            border: 1px solid {border};
            border-radius: 12px;
            transition: all 0.2s ease;
            text-align: left;
            width: 100%;
            padding: 0.7rem 1rem;
            font-size: 0.92rem;
            font-weight: 700;
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
        }}

        div.stButton > button:first-child:hover {{
            background: {accent};
            color: #ffffff !important;
            border-color: {accent};
            transform: translateY(-1px);
            box-shadow: 0 4px 16px rgba(124,58,237,0.25);
        }}

        div.stButton > button:first-child span {{
            color: inherit !important;
        }}

        /* ======= INPUT FIELDS ======= */
        .stTextInput > div > div > input,
        .stSelectbox > div > div {{
            background: {input_bg} !important;
            color: {input_text} !important;
            border: 1px solid {border} !important;
            font-weight: 600;
            font-size: 0.95rem;
        }}

        .stTextInput > div > div > input::placeholder {{
            color: {placeholder_color} !important;
            font-weight: 500;
        }}

        /* Selectbox text */
        .stSelectbox > div > div > div {{
            color: {input_text} !important;
            font-weight: 700 !important;
        }}

        .stSelectbox [role='listbox'],
        .stSelectbox [data-baseweb='menu'],
        .stSelectbox [data-baseweb='popover'] {{
            background: {card} !important;
            border: 1px solid {border} !important;
            box-shadow: 0 8px 24px rgba(0,0,0,0.15) !important;
        }}

        .stSelectbox [role='option'],
        .stSelectbox [role='option'] span,
        .stSelectbox [role='option'] div {{
            color: {text} !important;
            font-weight: 600 !important;
            background: {card} !important;
        }}

        .stSelectbox [role='option']:hover {{
            background: {accent} !important;
            color: #ffffff !important;
        }}

        /* ======= LABELS & TEXT FORCE VISIBILITY ======= */
        .stMarkdownContainer,
        .stMarkdownContainer p,
        .stMarkdownContainer li,
        .stMarkdownContainer h1,
        .stMarkdownContainer h2,
        .stMarkdownContainer h3,
        .stMarkdownContainer h4,
        .stMarkdownContainer strong,
        .stMarkdownContainer em,
        .stSelectbox label,
        .stTextInput label,
        .stCheckbox label,
        .stRadio label,
        .stSlider label,
        .stToggle label,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] span,
        [data-testid="stSidebar"] div {{
            color: {text} !important;
            opacity: 1 !important;
        }}

        /* ======= TOPIC CARDS ======= */
        .topic-card {{
            background: {card};
            border: 1px solid {border};
            border-radius: 16px;
            padding: 1rem 1.1rem;
            margin-bottom: 0.75rem;
            box-shadow: 0 4px 16px rgba(0,0,0,0.06);
            color: {text} !important;
            font-weight: 600;
            line-height: 1.6;
            transition: transform 200ms ease, box-shadow 200ms ease, border-color 200ms ease;
        }}

        .topic-card:hover {{
            transform: translateY(-3px);
            border-color: {accent};
            box-shadow: 0 8px 24px rgba(124,58,237,0.15);
        }}

        .topic-card strong {{
            color: {text} !important;
        }}

        /* ======= CHAT BUBBLES ======= */
        .chat-thread {{
            margin: 0.4rem 0 0.7rem;
            animation: fadeIn 0.35s ease-out;
        }}

        .chat-bubble {{
            border-radius: 18px;
            padding: 1rem 1.2rem;
            line-height: 1.65;
            max-width: 90%;
        }}

        .chat-bubble.user {{
            background: {chat_user_bg};
            margin-left: auto;
            color: {chat_user_text} !important;
            font-weight: 600;
            box-shadow: 0 4px 16px rgba(124,58,237,0.20);
        }}

        .chat-bubble.user .chat-meta,
        .chat-bubble.user .chat-meta span,
        .chat-bubble.user .chat-content {{
            color: {chat_user_text} !important;
        }}

        .chat-bubble.bot {{
            background: {chat_bot_bg};
            margin-right: auto;
            color: {chat_bot_text} !important;
            font-weight: 500;
            border: 1px solid {border};
            box-shadow: 0 4px 16px rgba(0,0,0,0.08);
        }}

        .chat-bubble.bot .chat-meta,
        .chat-bubble.bot .chat-meta span,
        .chat-bubble.bot .chat-content {{
            color: {chat_bot_text} !important;
        }}

        .chat-meta {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 0.7rem;
            font-size: 0.75rem;
            font-weight: 700;
            margin-bottom: 0.4rem;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            opacity: 0.85;
        }}

        .chat-content {{
            white-space: pre-wrap;
            font-size: 0.95rem;
        }}

        /* ======= TYPING INDICATOR ======= */
        .typing-indicator {{
            display: inline-flex;
            align-items: center;
            gap: 0.3rem;
            padding: 0.6rem 0.85rem;
            border-radius: 999px;
            background: {card};
            border: 1px solid {border};
            box-shadow: 0 4px 12px rgba(0,0,0,0.08);
            margin: 0.35rem 0 0.7rem;
        }}

        .typing-indicator span {{
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background: {accent};
            animation: bounce 1.2s infinite ease-in-out;
        }}

        .typing-indicator span:nth-child(2) {{ animation-delay: 0.16s; }}
        .typing-indicator span:nth-child(3) {{ animation-delay: 0.32s; }}

        /* ======= FOOTER ======= */
        .footer-text {{
            text-align: center;
            font-size: 0.84rem;
            color: {muted} !important;
            margin-top: 2rem;
            padding-top: 1rem;
            border-top: 1px solid {border};
        }}

        /* ======= ABOUT BOX (Sidebar) ======= */
        .about-box {{
            font-size: 0.92rem;
            color: {text} !important;
            line-height: 1.7;
            font-weight: 600;
            padding: 0.9rem 1rem;
            border: 1px solid {border};
            border-radius: 14px;
            background: {card};
        }}

        .about-box strong {{
            color: {accent} !important;
        }}

        .about-box span {{
            color: {text} !important;
        }}

        /* ======= CHIP ROW ======= */
        .chip-row {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.6rem;
            margin-top: 0.7rem;
        }}

        .chip {{
            background: {card};
            color: {text} !important;
            border: 1px solid {border};
            border-radius: 999px;
            padding: 0.5rem 0.85rem;
            font-size: 0.84rem;
            cursor: pointer;
            font-weight: 600;
            transition: all 200ms ease;
        }}

        .chip:hover {{
            background: {accent};
            color: #ffffff !important;
            border-color: {accent};
            transform: translateY(-2px);
        }}

        /* ======= ANIMATIONS ======= */
        @keyframes fadeIn {{
            from {{ opacity: 0; transform: translateY(6px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}

        @keyframes floaty {{
            0%, 100% {{ transform: translateY(0px); }}
            50% {{ transform: translateY(-6px); }}
        }}

        @keyframes pulseGlow {{
            0%, 100% {{ transform: scale(1); box-shadow: 0 0 0 0 rgba(255,255,255,0.18); }}
            50% {{ transform: scale(1.05); box-shadow: 0 0 0 8px rgba(255,255,255,0.06); }}
        }}

        @keyframes bounce {{
            0%, 80%, 100% {{ transform: translateY(0); opacity: 0.6; }}
            40% {{ transform: translateY(-5px); opacity: 1; }}
        }}

        /* ======= DOWNLOAD BUTTONS ======= */
        div.download-btn-container div.stButton > button {{
            background: linear-gradient(135deg, #7c3aed, #6366f1) !important;
            color: #ffffff !important;
            border: none !important;
            font-weight: 700 !important;
            text-align: center !important;
        }}

        div.download-btn-container div.stButton > button:hover {{
            box-shadow: 0 0 16px rgba(99,102,241,0.4);
        }}

        /* ======= CHAT INPUT OVERRIDE ======= */
        [data-testid="stChatInput"] textarea {{
            color: {input_text} !important;
            background: {input_bg} !important;
        }}

        [data-testid="stChatInput"] {{
            border-color: {border} !important;
        }}

        /* ======= STREAMLIT TOGGLE FIX ======= */
        .stToggle label span {{
            color: {text} !important;
        }}
    </style>
    """


if "light_mode" not in st.session_state:
    st.session_state.light_mode = False

st.markdown(build_theme_css(st.session_state.light_mode), unsafe_allow_html=True)


# ----------------------------------------------------
# ORCHESTRATOR LAZY INITIALIZATION
# ----------------------------------------------------
@st.cache_resource(show_spinner="Initializing Semantic Intelligence Engine...")
def get_cached_chatbot() -> FAQChatbot:
    """Instantiates the FAQ chatbot instance once and caches it."""
    return FAQChatbot()

chatbot = get_cached_chatbot()


# ----------------------------------------------------
# APP SESSION STATE MANAGEMENT
# ----------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "active_query" not in st.session_state:
    st.session_state.active_query = None

if "selected_category" not in st.session_state:
    st.session_state.selected_category = "All"


# ----------------------------------------------------
# ACTION ROUTE: EXECUTE QUERY
# ----------------------------------------------------
def submit_query(query_text: str, category: str) -> None:
    """
    Submits a query to the chatbot engine, creates message representations,
    and updates session histories.
    """
    if not query_text.strip():
        return

    # 1. Store User query in session
    user_time = datetime.now().strftime("%I:%M %p")
    st.session_state.messages.append({
        "role": config.AVATAR_USER,
        "content": query_text,
        "timestamp": user_time,
        "category": category
    })

    typing_placeholder = st.empty()
    typing_placeholder.markdown(
        """
        <div class="typing-indicator">
            <span></span><span></span><span></span>
            <span style="margin-left:0.3rem; font-size:0.8rem; font-weight:800;">Assistant is thinking…</span>
        </div>
        """,
        unsafe_allow_html=True
    )

    # 2. Query chatbot with custom loading spinner
    with st.spinner("Processing semantics..."):
        result = chatbot.query(query_text, category_filter=category)

    typing_placeholder.empty()

    # 3. Store Assistant answer in session
    bot_time = datetime.now().strftime("%I:%M %p")
    st.session_state.messages.append({
        "role": config.AVATAR_BOT,
        "content": result["answer"],
        "timestamp": bot_time,
        "confidence": result["confidence"],
        "matched_faq": result["matched_question"],
        "category": result["category"],
        "status": result["status"]
    })


# ----------------------------------------------------
# SIDEBAR NAVIGATION & CONTROLS
# ----------------------------------------------------
selected_category = st.session_state.selected_category

with st.sidebar:
    # 1. Professional Logo
    try:
        logo_img = Image.open(config.ASSETS_DIR / "logo.jpg")
        st.image(logo_img, width=220)
    except Exception:
        st.markdown(
            "<div style='font-size: 2.2rem; text-align: center; margin-bottom: 1rem; font-weight: 900;'>"
            "🤖 Tech Assistant</div>",
            unsafe_allow_html=True
        )

    st.markdown("<div class='sidebar-header'>Navigation & Filters</div>", unsafe_allow_html=True)

    st.toggle("☀️ Light mode", key="light_mode", help="Switch between dark and light themes.")
    
    # 2. Category selection
    selected_category = st.selectbox(
        "Select Category Focus",
        options=config.FAQ_CATEGORIES,
        index=config.FAQ_CATEGORIES.index(selected_category) if selected_category in config.FAQ_CATEGORIES else 0,
        help="Filter chatbot answers to a specific technology domain."
    )
    st.session_state.selected_category = selected_category

    # 3. Dynamic suggested questions based on category
    st.markdown("<div class='sidebar-header' style='margin-top: 1.5rem;'>Suggested Questions</div>", unsafe_allow_html=True)
    
    if selected_category == "All":
        suggestions = [
            "What is Artificial Intelligence (AI)?",
            "How does quantum computing work?",
            "What is Zero Trust Architecture?",
            "Explain the Transformer architecture.",
        ]
    else:
        cat_faqs = [faq["question"] for faq in chatbot.faqs if faq["category"] == selected_category]
        suggestions = cat_faqs[:4]

    for sug_q in suggestions:
        if st.button(sug_q, key=f"sug_{hash(sug_q)}", help=f"Click to query: {sug_q}"):
            st.session_state.active_query = sug_q
            st.rerun()

    # 4. Export & Management Actions
    st.markdown("<div class='sidebar-header' style='margin-top: 1.5rem;'>Export & Session Controls</div>", unsafe_allow_html=True)
    
    # Clear Session
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.session_state.active_query = None
        logger.info("Chat history cleared by user.")
        st.rerun()

    # Exports
    if st.session_state.messages:
        st.markdown("<div style='height: 5px;'></div>", unsafe_allow_html=True)
        
        # JSON Export
        json_data = export_chat_to_json(st.session_state.messages)
        st.download_button(
            label="📥 Export Chat (JSON)",
            data=json_data,
            file_name=f"chat_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json",
            use_container_width=True
        )

        # CSV Export
        csv_data = export_chat_to_csv(st.session_state.messages)
        st.download_button(
            label="📥 Export Chat (CSV)",
            data=csv_data,
            file_name=f"chat_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv",
            use_container_width=True
        )

    # 5. Professional About Block
    st.markdown("<hr style='margin-top: 2rem; border-color: rgba(148,163,184,0.2);'>", unsafe_allow_html=True)
    st.markdown(
        "<div class='about-box'>"
        "<strong>Global Tech Knowledge Assistant</strong><br>"
        "<span>A modern multi-domain AI assistant for all technology concepts — "
        "AI, ML, deep learning, NLP, computer vision, quantum computing, "
        "cybersecurity, blockchain, cloud, robotics, biotech, and more.</span><br><br>"
        "<strong>Key Features:</strong><br>"
        "<span>• Hybrid semantic + keyword retrieval<br>"
        "• 500+ curated technology Q&As<br>"
        "• 37+ domain categories<br>"
        "• High-accuracy confidence scoring</span><br><br>"
        "<strong>Built by:</strong> <span>DHONI</span>"
        "</div>",
        unsafe_allow_html=True
    )


# ----------------------------------------------------
# MAIN CHAT AREA
# ----------------------------------------------------

# Header Banner
st.markdown(
    f"""
    <div class="header-banner">
        <h1 class="header-title">{config.APP_TITLE}</h1>
        <p class="header-subtitle">{config.APP_SUBTITLE}</p>
    </div>
    """,
    unsafe_allow_html=True
)

# Floating assistant avatar
st.markdown(
    """
    <div class="floating-avatar">
        <div class="floating-avatar-icon">🤖</div>
        <div class="floating-avatar-label">Assistant ready</div>
    </div>
    """,
    unsafe_allow_html=True
)

# Landing page welcome instruction if history is empty
if not st.session_state.messages:
    st.markdown(
        """
        <div class="hero-card">
            <div>
                <div class="hero-pill">✨ PREMIUM TECH COPILOT</div>
                <h3 class="hero-title">Welcome to the Global Tech Knowledge Assistant</h3>
                <p class="hero-copy">
                    Ask about AI, machine learning, deep learning, NLP, computer vision, quantum computing, biotechnology, edge computing, cloud, cybersecurity, blockchain, robotics, and all modern technologies. Get detailed, accurate answers instantly.
                </p>
                <div class="hero-metrics">
                    <div class="hero-metric">🧠 500+ curated answers</div>
                    <div class="hero-metric">⚡ Hybrid semantic + keyword search</div>
                    <div class="hero-metric">🌐 37+ domain categories</div>
                    <div class="hero-metric">🎯 High accuracy scoring</div>
                </div>
            </div>
            <div class="hero-panel">
                <div class="hero-panel-title">Quick Start Guide</div>
                <div class="hero-panel-list">
                    <div>💬 Type any tech question below</div>
                    <div>🔍 Use category filters to focus</div>
                    <div>💡 Click suggested questions for ideas</div>
                    <div>📥 Export your chat history anytime</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

# Topic cards panel
st.markdown("<div class='sidebar-header' style='margin-top: 0.2rem; margin-bottom: 0.6rem;'>Popular Topics</div>", unsafe_allow_html=True)
card_topics = [
    ("🤖", "AI Foundations", "Understand agents, generative AI, and multimodal systems."),
    ("🧠", "Machine Learning", "Explore modeling, training, evaluation, and deployment."),
    ("☁️", "Cloud & DevOps", "Learn about scalable architecture and modern engineering."),
    ("🔐", "Cybersecurity", "Discover zero trust, encryption, and defense strategies."),
    ("⛓️", "Blockchain", "Smart contracts, DeFi, consensus, and crypto."),
    ("🔬", "Quantum Computing", "Qubits, quantum gates, and quantum machine learning."),
]
cols = st.columns(3)
for idx, (icon, title, desc) in enumerate(card_topics):
    with cols[idx % 3]:
        if st.button(f"{icon} {title}", key=f"topic_{idx}", use_container_width=True):
            st.session_state.active_query = {
                "AI Foundations": "What is Agentic AI and how does it differ from traditional AI?",
                "Machine Learning": "Explain supervised, unsupervised, and reinforcement learning.",
                "Cloud & DevOps": "What is cloud computing and how do modern DevOps practices work?",
                "Cybersecurity": "What is Zero Trust Architecture?",
                "Blockchain": "What are smart contracts in blockchain?",
                "Quantum Computing": "How does quantum computing differ from classical computing?",
            }[title]
            st.rerun()
        st.markdown(f"<div class='topic-card'><strong>{title}</strong><br>{desc}</div>", unsafe_allow_html=True)

# Smart suggestions panel
smart_suggestions = []
if selected_category == "All":
    smart_suggestions = [
        "What is Artificial Intelligence (AI)?",
        "How does quantum computing differ from classical computing?",
        "What is Agentic AI?",
        "How does edge computing help IoT devices?",
    ]
else:
    smart_suggestions = [faq["question"] for faq in chatbot.faqs if faq["category"] == selected_category][:4]

st.markdown("<div class='sidebar-header' style='margin-top: 1rem;'>Smart Suggestions</div>", unsafe_allow_html=True)
chip_cols = st.columns(2)
for idx, suggestion in enumerate(smart_suggestions):
    with chip_cols[idx % 2]:
        if st.button(f"💡 {suggestion}", key=f"chip_{idx}", use_container_width=True):
            st.session_state.active_query = suggestion
            st.rerun()

# Render Chat History
for msg in st.session_state.messages:
    if msg["role"] == config.AVATAR_USER:
        st.markdown(
            f"""
            <div class="chat-thread">
                <div class="chat-bubble user">
                    <div class="chat-meta"><span>👤 You</span><span>{msg['timestamp']}</span></div>
                    <div class="chat-content">{msg['content']}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"""
            <div class="chat-thread">
                <div class="chat-bubble bot">
                    <div class="chat-meta"><span>🤖 Tech Assistant</span><span>{msg['timestamp']}</span></div>
                    <div class="chat-content">{msg['content']}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        if "confidence" in msg:
            conf_score = msg["confidence"]
            matched_faq = msg["matched_faq"]
            category = msg["category"]
            status = msg["status"]
            percent = conf_score * 100

            if status == "success":
                badge_class = "badge-high" if conf_score >= 0.60 else "badge-mid"
                badge_text = f"Confidence: {percent:.1f}%"
                st.markdown(
                    f"""
                    <div class="metadata-box">
                        <span class="metric-badge {badge_class}">{badge_text}</span>
                        <span>Matched FAQ: <em>"{matched_faq}"</em> | Category: <strong>{category}</strong></span>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
            elif status == "low_confidence":
                st.markdown(
                    f"""
                    <div class="metadata-box">
                        <span class="metric-badge badge-low">Low Confidence ({percent:.1f}%)</span>
                        <span>Could not match question with confidence above {config.SIMILARITY_THRESHOLD * 100}%. Falling back.</span>
                    </div>
                    """,
                    unsafe_allow_html=True
                )


# ----------------------------------------------------
# USER INTERACTION & LOGIC GATE
# ----------------------------------------------------
# Grab any active query from suggest click or default chat_input
user_input = None

if st.session_state.active_query:
    user_input = st.session_state.active_query
    st.session_state.active_query = None
else:
    user_input = st.chat_input("Ask about AI, cloud, cybersecurity, blockchain, quantum computing, and more...")

# Run query workflow if input is triggered
if user_input:
    submit_query(user_input, selected_category)
    st.rerun()


# ----------------------------------------------------
# FOOTER
# ----------------------------------------------------
st.markdown(
    """
    <div class="footer-text">
        Global Tech Knowledge Assistant • A modern multi-domain chatbot for technology learning and exploration • Built by DHONI • © 2026
    </div>
    """,
    unsafe_allow_html=True
)

# ----------------------------------------------------
# TERMINAL URL OUTPUT
# ----------------------------------------------------
if __name__ == "__main__":
    # Streamlit prints the local URL automatically, but we add an explicit message for clarity.
    print("\n🚀 Streamlit app is running at http://localhost:8501\n")
