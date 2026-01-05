import streamlit as st
from abc import ABC, abstractmethod
from typing import Optional
from state import SessionManager


class BasePage(ABC):
    """Base class cho tất cả các page trong ứng dụng"""
    
    def __init__(self, session_manager: SessionManager):
        self.session = session_manager
    
    @abstractmethod
    def render(self):
        """Render nội dung của page"""
        pass
    
    @abstractmethod
    def render_sidebar(self):
        """Render sidebar controls"""
        pass
    
    def configure_page(self, title: str, layout: str = "centered"):
        """Cấu hình page"""
        st.set_page_config(page_title=title, layout=layout)
