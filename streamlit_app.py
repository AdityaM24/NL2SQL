import streamlit as st
import requests
import pandas as pd

st.set_page_config(
    page_title="NL2SQL",
    page_icon="🔷",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Compact CSS - black/blue theme
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    .stApp {
        background: linear-gradient(135deg, #000000 0%, #0a0a1a 50%, #0d1b2a 100%);
        font-family: 'Inter', sans-serif;
    }
    
    /* Hide Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display: none;}
    
    /* Hide ALL sidebar toggle buttons */
    [data-testid="collapsedControl"] {
        display: none !important;
    }
    
    button[kind="header"] {
        display: none !important;
    }
    
    [data-testid="stSidebarCollapseButton"] {
        display: none !important;
    }
    
    .stSidebar button[kind="header"] {
        display: none !important;
    }
    
    /* Remove top padding */
    .block-container {
        padding-top: 0.5rem !important;
        padding-bottom: 0 !important;
    }
    
    /* Sidebar - always visible, 30% width */
    [data-testid="stSidebar"] {
        background: #050510;
        border-right: 1px solid #1e3a5f;
        min-width: 280px !important;
        max-width: 300px !important;
        transform: translateX(0) !important;
        visibility: visible !important;
        display: block !important;
    }
    
    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1rem;
    }
    
    /* Force sidebar to stay open */
    section[data-testid="stSidebar"] {
        width: 280px !important;
        min-width: 280px !important;
    }
    
    /* Sidebar title */
    .sidebar-title {
        color: #1e90ff;
        font-size: 1.1rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
        padding-bottom: 0.5rem;
        border-bottom: 1px solid #1e3a5f;
        text-align: left;
    }
    
    /* Sample query buttons in sidebar */
    [data-testid="stSidebar"] .stButton > button {
        background: #0a1628;
        border: 1px solid #1e3a5f;
        color: #a0c4e8;
        font-size: 0.8rem;
        padding: 0.6rem;
        margin-bottom: 0.3rem;
        text-align: center;
    }
    
    [data-testid="stSidebar"] .stButton > button:hover {
        background: #1e3a5f;
        border-color: #1e90ff;
        color: white;
    }
    
    /* Main title */
    .main-title {
        text-align: center;
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #1e90ff 0%, #00bfff 50%, #4169e1 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }
    
    .subtitle {
        text-align: center;
        font-size: 0.75rem;
        color: #5c7a99;
        margin: 0.2rem 0 0.8rem 0;
        letter-spacing: 2px;
        text-transform: uppercase;
    }
    
    /* Messages */
    .success-msg {
        padding: 0.4rem 0.8rem;
        background: rgba(30, 144, 255, 0.15);
        border: 1px solid rgba(30, 144, 255, 0.4);
        border-radius: 6px;
        color: #1e90ff;
        font-size: 0.8rem;
        margin: 0.3rem 0;
    }
    
    .error-msg {
        padding: 0.4rem 0.8rem;
        background: rgba(255, 70, 70, 0.15);
        border: 1px solid rgba(255, 70, 70, 0.4);
        border-radius: 6px;
        color: #ff4646;
        font-size: 0.8rem;
        margin: 0.3rem 0;
    }
    
    /* Main area buttons */
    .stButton > button {
        background: linear-gradient(135deg, #1e90ff 0%, #0066cc 100%);
        color: white;
        border: none;
        border-radius: 6px;
        padding: 0.5rem 1rem;
        font-weight: 600;
        font-size: 0.85rem;
        box-shadow: 0 3px 10px rgba(30, 144, 255, 0.3);
    }
    
    /* Text area */
    .stTextArea textarea {
        background: #0a0a1a;
        border: 1px solid #1e3a5f;
        border-radius: 6px;
        color: #e0e0e0;
        font-size: 0.9rem;
        padding: 0.6rem;
    }
    
    .stTextArea textarea:focus {
        border-color: #1e90ff;
        box-shadow: 0 0 8px rgba(30, 144, 255, 0.2);
    }
    
    .stTextArea label {
        color: #5c7a99 !important;
        font-size: 0.85rem !important;
    }
    
    /* Code block */
    pre {
        background: #050510 !important;
        border: 1px solid #1e3a5f !important;
        border-radius: 6px !important;
        padding: 0.6rem !important;
        font-size: 0.8rem !important;
    }
    
    /* Section headers */
    .section-header {
        color: #1e90ff;
        font-size: 0.9rem;
        font-weight: 600;
        margin: 0.3rem 0;
    }
    
    /* Metrics */
    [data-testid="stMetric"] {
        background: #0a0a1a;
        border-radius: 6px;
        padding: 0.4rem;
        border: 1px solid #1e3a5f;
    }
    
    [data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: #1e90ff;
        font-size: 1rem;
    }
    
    [data-testid="stMetric"] label {
        font-size: 0.7rem !important;
    }
    
    /* DataFrame */
    .stDataFrame {
        font-size: 0.8rem;
    }
    
    /* Download button */
    .stDownloadButton > button {
        background: linear-gradient(135deg, #00cc66 0%, #009944 100%);
        font-size: 0.8rem;
        padding: 0.4rem 0.8rem;
    }
    
    /* Author card in sidebar */
    .author-card {
        background: #0a1628;
        border: 1px solid #1e3a5f;
        border-radius: 8px;
        padding: 0.8rem;
        margin-top: 1rem;
    }
    
    .author-name {
        color: #1e90ff;
        font-size: 0.9rem;
        font-weight: 600;
    }
    
    .author-links a {
        color: #5c7a99;
        text-decoration: none;
        font-size: 0.75rem;
        margin-right: 0.8rem;
    }
    
    .author-links a:hover {
        color: #1e90ff;
    }
    
    /* Reduce spacing */
    .element-container {
        margin-bottom: 0.3rem !important;
    }
    
    div[data-testid="stVerticalBlock"] > div {
        gap: 0.3rem;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar with sample queries
with st.sidebar:
    st.markdown('<p class="sidebar-title">Quick Prompts</p>', unsafe_allow_html=True)
    
    sample_queries = [
        "Show top 10 highest rated movies",
        "Find movies with rating above 8", 
        "List movies released in 2020",
        "Show movies with most votes",
        "Find movies by popularity"
    ]
    
    for query in sample_queries:
        if st.button(query, key=f"sample_{query}", use_container_width=True):
            st.session_state["query_input"] = query
    
    st.markdown('''
    <div class="author-card">
        <div class="author-name">Aditya Mahale</div>
        <div class="author-links">
            <a href="mailto:adityamahale76@gmail.com">Email</a>
            <a href="https://www.linkedin.com/in/adityam24/">LinkedIn</a>
            <a href="https://github.com/AdityaM24">GitHub</a>
        </div>
    </div>
    ''', unsafe_allow_html=True)

# Main content
st.markdown('<h1 class="main-title">NL2SQL</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">AI-Powered SQL Query Generator</p>', unsafe_allow_html=True)

# User input section (top)
query_input = st.text_area(
    "Enter your query:",
    value=st.session_state.get("query_input", ""),
    height=70,
    placeholder="e.g., Show me the top 10 highest rated movies"
)
st.session_state["query_input"] = query_input

col1, col2, col3 = st.columns([1, 1, 1])
with col2:
    generate_clicked = st.button("Generate SQL", type="primary", use_container_width=True, disabled=not query_input.strip())

if generate_clicked and query_input.strip():
    with st.spinner("Generating..."):
        try:
            response = requests.post("http://127.0.0.1:8000/generate_sql/", json={"query": query_input}, timeout=30)
            if response.status_code == 200:
                st.session_state["generated_sql"] = response.json().get("sql_query", "")
        except:
            st.markdown('<div class="error-msg">API connection error</div>', unsafe_allow_html=True)

# SQL Query section (bottom)
if "generated_sql" in st.session_state and st.session_state["generated_sql"]:
    st.markdown('<p class="section-header">Generated SQL Query</p>', unsafe_allow_html=True)
    st.code(st.session_state["generated_sql"], language="sql")
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        execute_clicked = st.button("Execute Query", type="primary", use_container_width=True)
    
    if execute_clicked:
        with st.spinner("Executing..."):
            try:
                response = requests.post("http://127.0.0.1:8000/execute_sql/", json={"query": st.session_state["generated_sql"]}, timeout=30)
                if response.status_code == 200:
                    st.session_state["results"] = response.json().get("results", [])
            except:
                st.markdown('<div class="error-msg">API connection error</div>', unsafe_allow_html=True)

# Results
if "results" in st.session_state and st.session_state["results"]:
    df = pd.DataFrame(st.session_state["results"])
    st.dataframe(df, use_container_width=True, height=180)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Rows", len(st.session_state["results"]))
    with col2:
        st.metric("Cols", len(df.columns))
    with col3:
        st.download_button("CSV", df.to_csv(index=False), "results.csv", use_container_width=True)
    with col4:
        if st.button("Clear", use_container_width=True):
            for key in ["generated_sql", "query_input", "results"]:
                if key in st.session_state:
                    del st.session_state[key]
            st.rerun()