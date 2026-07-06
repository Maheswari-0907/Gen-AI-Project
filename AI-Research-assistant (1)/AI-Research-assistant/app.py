import streamlit as st

from config import APP_NAME

# ===========================
# Import Pages
# ===========================

from app_pages.dashboard import show_dashboard
from app_pages.documents import show_documents
from app_pages.chat import show_chat
from app_pages.summary import show_summary
from app_pages.notes import show_notes
from app_pages.quiz import show_quiz
from app_pages.flashcards import show_flashcards
from app_pages.interview import show_interview
from app_pages.semantic_search import show_semantic_search
from app_pages.embeddings_view import show_embeddings
from app_pages.vector_database import show_vector_database
from app_pages.analytics import show_analytics
from app_pages.settings import show_settings
from app_pages.sustainability_awareness import show_sustainability_awareness

# ===========================
# Streamlit Config
# ===========================

st.set_page_config(

    page_title=APP_NAME,

    page_icon="🌱",

    layout="wide",

    initial_sidebar_state="expanded"

)

# ===========================
# Sidebar
# ===========================

st.sidebar.title(f"🌱 {APP_NAME}")

pages = {

    "🏠 Dashboard": show_dashboard,

    "📂 Documents": show_documents,

    "💬 AI Chat": show_chat,

    "📄 Summary": show_summary,

    "📝 Notes": show_notes,

    "🎯 Quiz": show_quiz,

    "🃏 Flashcards": show_flashcards,

    "❓ Interview Questions": show_interview,

    "🔍 Semantic Search": show_semantic_search,

    "🧠 Embeddings": show_embeddings,

    "🗄 Vector Database": show_vector_database,

    "📊 Analytics": show_analytics,

    "⚙ Settings": show_settings,

    "🌱 Sustainable Purchasing Awareness": show_sustainability_awareness

}

selected_page = st.sidebar.radio(

    "Navigation",

    list(pages.keys())

)

# ===========================
# Load Page
# ===========================

pages[selected_page]()