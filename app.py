import streamlit as st
import time
from datetime import datetime
from chat import show_chat_ui 
from lesson_plan import show_lesson_plan_ui
from assessment import show_assessment_ui
from data.translations import TRANSLATIONS
from auth.authentication import require_auth, logout, get_current_user

with open("assets/styles.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ==================== PAGE CONFIG ====================
st.set_page_config(
    page_title="TeachPal",
    page_icon=":material/school:",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==================== AUTHENTICATION ====================
# This must be called before anything else
if not require_auth():
    st.stop()  

# ==================== SESSION STATE ====================
if "language" not in st.session_state:
    st.session_state.language = "en"
if "generated_lesson" not in st.session_state:
    st.session_state.generated_lesson = None
if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = []
if "usage_stats" not in st.session_state:
    st.session_state.usage_stats = {
        "lessons_generated": 0,
        "assessments_generated": 0,
        "questions_asked": 0,
    }

# ==================== SIDEBAR ====================
with st.sidebar:
    # Display current user info
    user_info = get_current_user()
    if user_info:
        st.markdown(f"""
            <div style='background: #f3f4f6; padding: 12px; border-radius: 8px; margin-bottom: 16px;'>
                <div style='font-weight: 600; color: #1f2937; margin-bottom: 8px; text-transform: capitalize'>{user_info['name']}</div>
                <div style='font-size: 12px; color: #6b7280; margin-bottom: 8px;'>{user_info['email']}</div>
                {f"<div style='font-size: 11px; color: #9ca3af; margin-top: 4px; text-transform: capitalize''>{user_info['school']}</div>" if user_info.get('school') else ""}
            </div>
        """, unsafe_allow_html=True)
    
    # Logout button
    if st.button("Logout", use_container_width=True, type="primary"):
        logout()
    
    st.markdown("---")

# ==================== HELPER FUNCTION ====================
def t(key):
    """Get translated text"""
    return TRANSLATIONS[st.session_state.language].get(key, key)


# ==================== HEADER ====================
col1, col2 = st.columns([4, 1])

with col2:
    language = st.selectbox(
        t('language'),
        options=["en", "ha", "yo", "ig"],
        format_func=lambda x: {
            "en": "English",
            "ha": "Hausa",
            "yo": "Yoruba",
            "ig": "Igbo",
        }[x],
        key="language_selector",
        label_visibility="collapsed",
    )
    st.session_state.language = language

with col1:
    st.markdown(f"# {t('app_name')}")
    st.caption(f"{t('tagline')}")


# ==================== NAVIGATION BAR (TABS) ====================
# Define your tabs


tabs = [
    {"key": "Home", "label": t("tab_home")},
    {"key": "Lesson Planner", "label": t("tab_lesson")},
    {"key": "Quiz Builder", "label": t("tab_assessment")},
]


current_page = st.query_params.get("page", "Home")

# Render tabs as buttons
tab_cols = st.columns(len(tabs))
for i, tab in enumerate(tabs):
    is_active = tab["key"] == current_page
    with tab_cols[i]:
        container = st.container()
        with container:
            if st.button(tab["label"], 
                        key=f"tab_{tab['key']}",
                        type="primary" if is_active else "secondary",
            use_container_width=True):
                if tab["key"] == "Home":
                    st.query_params.clear()
                else:
                    st.query_params["page"] = tab["key"]
                    st.rerun()




# ==================== PAGE ROUTING ====================
page = current_page.lower()

if page == "home":
    show_chat_ui()

elif page == "lesson planner":
    show_lesson_plan_ui()

elif page == "quiz builder":
    show_assessment_ui()

# ==================== FOOTER ====================
st.markdown("---")
st.caption(f"TeachPal v1.0 | Made for Educators | 2025")
