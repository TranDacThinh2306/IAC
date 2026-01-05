import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from tests.skiplist_benchmark import SkipListBenchmark, generate_random_data

st.set_page_config(page_title="SkipList Performance Tests", layout="wide")

st.title("SkipList Performance Tests")

# Sidebar controls
with st.sidebar:
    st.header("Test Configuration")
    
    test_mode = st.radio(
        "Test Mode",
        ["Single Test", "Multiple Tests"],
        help="Single Test: Test với một kích thước cụ thể\nMultiple Tests: Test với nhiều kích thước khác nhau"
    )
    
    st.divider()
    
    # Chart customization
    with st.expander("Chart Settings", expanded=False):
        chart_height = st.slider("Chart Height", 300, 800, 400, 50)
        font_size = st.slider("Font Size", 8, 20, 12, 1)
        line_width = st.slider("Line Width", 1, 5, 3, 1)
        marker_size = st.slider("Marker Size", 5, 20, 10, 1)
    
    st.divider()
    
    if test_mode == "Single Test":
        n = st.number_input(
            "Number of elements (n)",
            min_value=10,
            max_value=100000,
            value=1000,
            step=100
        )
        
        if st.button("Run Single Test", use_container_width=True):
            st.session_state.run_single = True
            st.session_state.single_n = n
    
    else:  # Multiple Tests
        st.subheader("Test Sizes")
        
        # Preset options
        preset = st.selectbox(
            "Preset sizes",
            ["Custom", "Small (100-1000)", "Medium (1000-10000)", "Large (10000-100000)"]
        )
        
        if preset == "Small (100-1000)":
            default_sizes = "100, 250, 500, 750, 1000"
        elif preset == "Medium (1000-10000)":
            default_sizes = "1000, 2500, 5000, 7500, 10000"
        elif preset == "Large (10000-100000)":
            default_sizes = "10000, 25000, 50000, 75000, 100000"
        else:
            default_sizes = "100, 500, 1000, 5000, 10000"
        
        sizes_input = st.text_input(
            "Sizes (comma-separated)",
            value=default_sizes
        )
        
        num_trials = st.slider(
            "Number of trials",
            min_value=1,
            max_value=10,
            value=3,
            help="Số lần chạy mỗi test để lấy trung bình"
        )
        
        if st.button("Run Multiple Tests", use_container_width=True):
            try:
                sizes = [int(s.strip()) for s in sizes_input.split(',')]
                st.session_state.run_multiple = True
                st.session_state.multiple_sizes = sizes
                st.session_state.num_trials = num_trials
            except ValueError:
                st.error("Invalid input! Please enter numbers separated by commas.")

# Main content area
if 'run_single' in st.session_state and st.session_state.run_single:
    n = st.session_state.single_n
    
    st.subheader(f"Running test with n={n}...")
    
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    # Generate data
    status_text.text("Generating random data...")
    progress_bar.progress(25)
    data = generate_random_data(n)
    
    # Run test
    status_text.text("Running benchmark...")
    progress_bar.progress(50)
    benchmark = SkipListBenchmark()
    result = benchmark.test_operations(n, data)
    progress_bar.progress(100)
    status_text.text("Test completed!")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Insert Time", f"{result['insert_time']:.6f}s")
    with col2:
        st.metric("Search Time", f"{result['search_time']:.6f}s")
    with col3:
        st.metric("Delete Time", f"{result['delete_time']:.6f}s")
    with col4:
        st.metric("Total Time", f"{result['total_time']:.6f}s")
    
    # Bar chart
    fig = go.Figure(data=[
        go.Bar(
            x=['Insert', 'Search', 'Delete'],
            y=[result['insert_time'], result['search_time'], result['delete_time']],
            marker_color=['#FF6B6B', '#4ECDC4', '#45B7D1'],
            text=[f"{result['insert_time']:.6f}s", 
                  f"{result['search_time']:.6f}s", 
                  f"{result['delete_time']:.6f}s"],
            textposition='auto',
            textfont=dict(size=font_size)
        )
    ])
    
    fig.update_layout(
        title=dict(text=f"Operation Times (n={n})", font=dict(size=font_size+4)),
        xaxis_title="Operation",
        yaxis_title="Time (seconds)",
        showlegend=False,
        height=chart_height,
        font=dict(size=font_size)
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Reset state
    st.session_state.run_single = False

elif 'run_multiple' in st.session_state and st.session_state.run_multiple:
    sizes = st.session_state.multiple_sizes
    num_trials = st.session_state.num_trials
    
    st.subheader(f"Running tests with sizes: {sizes}")
    st.info(f"Each test will run {num_trials} times and results will be averaged")
    
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    benchmark = SkipListBenchmark()
    
    # Run tests
    all_results = []
    for idx, n in enumerate(sizes):
        status_text.text(f"Testing n={n}... ({idx+1}/{len(sizes)})")
        progress = int((idx / len(sizes)) * 100)
        progress_bar.progress(progress)
        
        trial_results = []
        for trial in range(num_trials):
            data = generate_random_data(n)
            result = benchmark.test_operations(n, data)
            trial_results.append(result)
        
        # Calculate average
        avg_result = {
            'n': n,
            'insert_time': sum(r['insert_time'] for r in trial_results) / num_trials,
            'search_time': sum(r['search_time'] for r in trial_results) / num_trials,
            'delete_time': sum(r['delete_time'] for r in trial_results) / num_trials,
            'total_time': sum(r['total_time'] for r in trial_results) / num_trials,
        }
        all_results.append(avg_result)
    
    progress_bar.progress(100)
    status_text.text("All tests completed!")
    
    st.success("✅ All tests completed successfully!")
    
    # Create DataFrame
    df = pd.DataFrame(all_results)
    df['insert_time'] = df['insert_time'].apply(lambda x: f"{x:.6f}")
    df['search_time'] = df['search_time'].apply(lambda x: f"{x:.6f}")
    df['delete_time'] = df['delete_time'].apply(lambda x: f"{x:.6f}")
    df['total_time'] = df['total_time'].apply(lambda x: f"{x:.6f}")
    
    # Display table
    st.subheader("Results Table")
    st.dataframe(df, use_container_width=True)
    
    # Line chart
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=[r['n'] for r in all_results],
        y=[r['insert_time'] for r in all_results],
        mode='lines+markers',
        name='Insert',
        line=dict(color='#FF6B6B', width=line_width),
        marker=dict(size=marker_size)
    ))
    
    fig.add_trace(go.Scatter(
        x=[r['n'] for r in all_results],
        y=[r['search_time'] for r in all_results],
        mode='lines+markers',
        name='Search',
        line=dict(color='#4ECDC4', width=line_width),
        marker=dict(size=marker_size)
    ))
    
    fig.add_trace(go.Scatter(
        x=[r['n'] for r in all_results],
        y=[r['delete_time'] for r in all_results],
        mode='lines+markers',
        name='Delete',
        line=dict(color='#45B7D1', width=line_width),
        marker=dict(size=marker_size)
    ))
    
    fig.update_layout(
        title=dict(text="Performance Comparison Across Different Sizes", font=dict(size=font_size+4)),
        xaxis_title="Number of Elements (n)",
        yaxis_title="Time (seconds)",
        legend=dict(x=0.02, y=0.98, font=dict(size=font_size)),
        height=chart_height,
        hovermode='x unified',
        font=dict(size=font_size)
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Stacked bar chart
    fig2 = go.Figure()
    
    fig2.add_trace(go.Bar(
        x=[r['n'] for r in all_results],
        y=[r['insert_time'] for r in all_results],
        name='Insert',
        marker_color='#FF6B6B',
        textfont=dict(size=font_size)
    ))
    
    fig2.add_trace(go.Bar(
        x=[r['n'] for r in all_results],
        y=[r['search_time'] for r in all_results],
        name='Search',
        marker_color='#4ECDC4',
        textfont=dict(size=font_size)
    ))
    
    fig2.add_trace(go.Bar(
        x=[r['n'] for r in all_results],
        y=[r['delete_time'] for r in all_results],
        name='Delete',
        marker_color='#45B7D1',
        textfont=dict(size=font_size)
    ))
    
    fig2.update_layout(
        title=dict(text="Operation Time Breakdown", font=dict(size=font_size+4)),
        xaxis_title="Number of Elements (n)",
        yaxis_title="Time (seconds)",
        barmode='stack',
        height=chart_height,
        legend=dict(font=dict(size=font_size)),
        font=dict(size=font_size)
    )
    
    st.plotly_chart(fig2, use_container_width=True)
    
    # Reset state
    st.session_state.run_multiple = False

else:
    
    st.markdown("""
    ### Test Details:
    
    **Insert Test:**
    - Chèn tất cả n phần tử vào skip list rỗng
    - Đo tổng thời gian để hoàn thành
    
    **Search Test:**
    - Tìm kiếm n keys (bao gồm cả keys có trong list và không có)
    - 75% keys tồn tại, 25% keys không tồn tại
    - Đo tổng thời gian tìm kiếm
    
    **Delete Test:**
    - Xóa 50% số phần tử ngẫu nhiên
    - Đo tổng thời gian để xóa
    
    ### Time Complexity:
    - **Insert**: O(log n) trung bình
    - **Search**: O(log n) trung bình  
    - **Delete**: O(log n) trung bình
    """)
