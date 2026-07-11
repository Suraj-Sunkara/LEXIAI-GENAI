import streamlit as st

from config import APP_NAME

# Import Pages
from modules.dashboard import show_dashboard
from modules.upload import show_upload
from modules.summary import show_summary
from modules.chat import show_chat
from modules.clause_explainer import show_clause_explainer
from modules.risk_analysis import show_risk_analysis
from modules.entities import show_entities
from modules.semantic_search import show_semantic_search
from modules.analytics import show_analytics
from modules.settings import show_settings

# -----------------------------
# Streamlit Configuration
# -----------------------------
st.set_page_config(
    page_title=APP_NAME,
    page_icon="⚖️",
    layout="wide",
)

# Sidebar
st.sidebar.title("⚖️ AI Legal Assistant")

pages = {
    "🏠 Dashboard": show_dashboard,
    "📂 Upload Document": show_upload,
    "📄 Summary": show_summary,
    "💬 Chat": show_chat,
    "📜 Clause Explainer": show_clause_explainer,
    "⚠️ Risk Analysis": show_risk_analysis,
    "👥 Entity Extraction": show_entities,
    "🔍 Semantic Search": show_semantic_search,
    "📊 Analytics": show_analytics,
    "⚙️ Settings": show_settings,
}

choice = st.sidebar.radio("Navigation", list(pages.keys()))

pages[choice]()