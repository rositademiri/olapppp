import streamlit as st
import pandas as pd
import google.generativeai as genai
import plotly.express as px
from data_utils import load_data
from prompts import SYSTEM_PROMPT

# 1. API and Model Configuration
if "GOOGLE_API_KEY" in st.secrets:
    api_key = st.secrets["GOOGLE_API_KEY"]
else:
    st.error("Error: GOOGLE_API_KEY not found in .streamlit/secrets.toml")
    st.stop()

genai.configure(api_key=api_key)

@st.cache_resource
def get_working_model():
    """Finds an available model to avoid 404 or Quota errors."""
    models_to_try = [
        'gemini-1.5-flash', 
        'gemini-1.5-flash-latest', 
        'gemini-pro'
    ]
    
    available_models = []
    try:
        available_models = [m.name for m in genai.list_models() 
                            if 'generateContent' in m.supported_generation_methods]
    except Exception:
        pass

    all_possible = models_to_try + available_models
    
    for model_name in all_possible:
        try:
            test_model = genai.GenerativeModel(model_name)
            test_model.generate_content("test", generation_config={"max_output_tokens": 1})
            return test_model
        except Exception:
            continue
            
    raise Exception("No valid model found. Check your API quota or secrets.toml.")

# Initialize the model
try:
    model = get_working_model()
except Exception as e:
    st.error(f"Critical Error: {e}")
    st.stop()

# 2. UI Configuration
st.set_page_config(page_title="OLAP Assistant", layout="wide")
st.title("📊 AI-Powered OLAP Assistant")

# Sidebar
st.sidebar.title("App Dashboard")
st.sidebar.success("System Status: Ready")

# 3. Data Loading
try:
    df = load_data()
except Exception as e:
    st.error(f"Dataset not found: {e}. Please run 'generate_data.py'.")
    st.stop()

if st.sidebar.checkbox("Show Dataset Preview"):
    st.subheader("Dataset Preview (First 10 Rows)")
    st.dataframe(df.head(10))

# 4. Chat Interface
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User query input
if user_query := st.chat_input("Ask a question, e.g.: 'Compare revenue by category for 2024'"):
    st.session_state.messages.append({"role": "user", "content": user_query})
    with st.chat_message("user"):
        st.markdown(user_query)

    with st.chat_message("assistant"):
        with st.spinner('AI is generating insights...'):
            try:
                full_prompt = f"{SYSTEM_PROMPT}\n\nUser Question: {user_query}"
                response = model.generate_content(full_prompt)
                
                # RREGULLIMI KRYESOR: Pastrimi i saktë i bllokut të kodit
                code_to_run = response.text.replace("```python", "").replace("```", "").strip()
                
                # Krijojmë një mjedis lokal për ekzekutimin
                local_vars = {'df': df, 'px': px, 'st': st, 'pd': pd}
                
                # Execute generated code
                exec(code_to_run, globals(), local_vars)
                
                # Shfaqja e rezultatit nëse AI ka krijuar variablin 'result'
                if 'result' in local_vars:
                    st.dataframe(local_vars['result'])
                
                # Shfaqja e grafikut nëse AI ka krijuar variablin 'fig'
                if 'fig' in local_vars:
                    st.plotly_chart(local_vars['fig'])
                
                st.session_state.messages.append({"role": "assistant", "content": "Analysis complete."})
                
            except Exception as e:
                st.error(f"Execution Error: {e}")
                with st.expander("Review Generated Code"):
                    st.code(code_to_run if 'code_to_run' in locals() else response.text)