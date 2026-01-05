import streamlit as st
from state import SessionManager
from internals.skiplist_page import SkipListPage

# Khởi tạo session manager
session_manager = SessionManager()

# Cấu hình page
st.set_page_config(page_title="Skip List Demo", layout="centered")

# Khởi tạo page
page = SkipListPage(session_manager)

# Render sidebar và nội dung chính
page.render_sidebar()
page.render()
