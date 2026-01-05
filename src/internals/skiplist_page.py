import streamlit as st
from state import SessionManager
from visualize.visualize import visualize_skiplist
from internals.base_page import BasePage


class SkipListPage(BasePage):
    """Page cho Skip List Interactive Demo"""
    
    def __init__(self, session_manager: SessionManager):
        super().__init__(session_manager)
        self.sample_values = [3, 6, 7, 9, 12, 19, 17, 26, 21, 25]
    
    def render_sidebar(self):
        """Render sidebar controls cho Skip List"""
        with st.sidebar:
            st.header("Controls")
            
            if st.button("Load Sample Data", use_container_width=True):
                self.load_sample_data()
            
            if st.button("Clear All", use_container_width=True):
                self.clear_all()
            
            st.divider()
            
            st.subheader("Single Key Operations")
            value = st.number_input("Key", step=1)
            
            if st.button("Insert", use_container_width=True):
                self.insert(value)
            
            if st.button("Search", use_container_width=True):
                self.search(value)
            
            if st.button("Delete", use_container_width=True):
                self.delete(value)
            
            st.divider()
            
            st.subheader("Range Query")
            col1, col2 = st.columns(2)
            with col1:
                start_key = st.number_input("Start Key", step=1, key="start_key")
            with col2:
                end_key = st.number_input("End Key", step=1, key="end_key")
            
            if st.button("Range Query", use_container_width=True):
                self.range_query(start_key, end_key)
    
    def render(self):
        """Render nội dung chính của page"""
        st.title("🔗 Skip List Interactive Demo")
        
        sl = self.session.skiplist
        
        if self.session.range_result:
            st.success(f"Range Query Result: {self.session.range_result}")
            st.info(f"Found {len(self.session.range_result)} keys in range")
        
        # Main content area
        if sl.head.forward[0]:
            fig = visualize_skiplist(
                sl,
                operation=self.session.last_operation,
                operation_key=self.session.operation_key,
                search_path=self.session.search_path
            )
            if fig:
                st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Skip List is empty")
    
    def load_sample_data(self):
        """Load sample data vào skip list"""
        self.session.reset()
        for val in self.sample_values:
            self.session.skiplist.insert(val)
        st.success(f"Loaded {len(self.sample_values)} sample values")
    
    def clear_all(self):
        """Xóa toàn bộ skip list"""
        self.session.reset()
        st.success("Skip list cleared")
    
    def insert(self, value: int):
        """Insert một giá trị vào skip list"""
        result, path = self.session.skiplist.insert(value)
        if result:
            self.session.set("last_operation", "insert")
            self.session.set("operation_key", value)
            self.session.set("search_path", path)
            self.session.set("range_result", [])
            st.success(f"Inserted {value}")
        else:
            st.warning(f"Key {value} already exists")
    
    def search(self, value: int):
        """Tìm kiếm một giá trị trong skip list"""
        sl = self.session.skiplist
        path = []  
        cur = sl.head
        
        for i in range(sl.level, -1, -1):
            if cur.key != -float("inf"):
                path.append((cur.key, i))
            
            while cur.forward[i] and cur.forward[i].key < value:
                cur = cur.forward[i]
                if cur.key != -float("inf"):
                    path.append((cur.key, i))
        
        cur = cur.forward[0]
        
        if cur and cur.key == value:
            path.append((value, 0))
            self.session.set("last_operation", "search")
            self.session.set("operation_key", value)
            self.session.set("search_path", path)
            st.success(f"Found {value}")
        else:
            self.session.set("last_operation", "search_fail")
            self.session.set("operation_key", value)
            self.session.set("search_path", path)
            st.error("Not found")
    
    def delete(self, value: int):
        """Xóa một giá trị khỏi skip list"""
        result, path = self.session.skiplist.delete(value)
        if result:
            self.session.set("last_operation", "delete")
            self.session.set("operation_key", value)
            self.session.set("search_path", path)
            self.session.set("range_result", [])
            st.success(f"Deleted {value}")
        else:
            st.error(f"Key {value} not found")
    
    def range_query(self, start_key: int, end_key: int):
        """Thực hiện range query trong skip list"""
        if start_key > end_key:
            st.error("Start key must be <= End key")
            return
        
        result, path = self.session.skiplist.range_query(start_key, end_key)
        
        self.session.set("last_operation", "range_query")
        self.session.set("operation_key", None)
        self.session.set("search_path", path)
        self.session.set("range_result", result)
        
        if result:
            st.success(f"Found keys: {result}")
        else:
            st.warning(f"No keys found in range [{start_key}, {end_key}]")
