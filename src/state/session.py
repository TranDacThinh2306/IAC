import streamlit as st
from typing import Any, Optional
from skiplists import SkipList


class SessionManager:
    """Quản lý session state cho ứng dụng Streamlit"""
    
    SCHEMA = {
        "skiplist": None,
        "last_operation": None,
        "operation_key": None,
        "search_path": [],
        "range_result": [],
    }
    
    def __init__(self):
        """Khởi tạo SessionManager và thiết lập session state"""
        self._init_session_state()
    
    def _init_session_state(self):
        """Khởi tạo các giá trị mặc định cho session state"""
        for key, default_value in self.SCHEMA.items():
            if key not in st.session_state:
                if key == "skiplist":
                    st.session_state[key] = SkipList()
                elif key in ["search_path", "range_result"]:
                    st.session_state[key] = []
                else:
                    st.session_state[key] = default_value
    
    def get(self, key: str, default: Any = None) -> Any:
        """Lấy giá trị từ session state"""
        return st.session_state.get(key, default)
    
    def set(self, key: str, value: Any) -> None:
        """Cập nhật giá trị trong session state"""
        st.session_state[key] = value
    
    def reset(self) -> None:
        """Reset toàn bộ session state về giá trị mặc định"""
        st.session_state.skiplist = SkipList()
        st.session_state.last_operation = None
        st.session_state.operation_key = None
        st.session_state.search_path = []
        st.session_state.range_result = []
    
    def reset_operation(self) -> None:
        """Reset trạng thái của operation"""
        st.session_state.last_operation = None
        st.session_state.operation_key = None
        st.session_state.search_path = []
        st.session_state.range_result = []
    
    @property
    def skiplist(self) -> SkipList:
        """Truy cập skiplist từ session state"""
        return st.session_state.skiplist
    
    @property
    def last_operation(self) -> Optional[str]:
        """Truy cập last_operation từ session state"""
        return st.session_state.last_operation
    
    @property
    def operation_key(self) -> Optional[int]:
        """Truy cập operation_key từ session state"""
        return st.session_state.operation_key
    
    @property
    def search_path(self) -> list:
        """Truy cập search_path từ session state"""
        return st.session_state.search_path
    
    @property
    def range_result(self) -> list:
        """Truy cập range_result từ session state"""
        return st.session_state.range_result