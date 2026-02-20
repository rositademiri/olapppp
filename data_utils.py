import pandas as pd
import streamlit as st

@st.cache_data
def load_data():
    """
    Ngarkon datasetin Global Retail Sales nga folderi data/.
    Përdor caching për të shmangur ri-ngarkimin e 10,000 rekordeve.
    """
    # Rruga drejt skedarit CSV
    file_path = "data/global_retail_sales.csv"
    
    try:
        # Leximi i CSV
        df = pd.read_csv(file_path)
        
        # Konvertimi i order_date në format Datetime për Time Intelligence (Drill-Down)
        df['order_date'] = pd.to_datetime(df['order_date'])
        
        # Sigurohemi që Masat (Measures) janë numerike
        measures = ['quantity', 'unit_price', 'revenue', 'cost', 'profit', 'profit_margin']
        for col in measures:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')
        
        return df
    except FileNotFoundError:
        st.error(f"Skedari nuk u gjet te: {file_path}. Sigurohu që folderi 'data' ka datasetin.")
        return None

def get_analytics_summary(df):
    """
    Krijon një përmbledhje të thjeshtë për sidebar-in e aplikacionit.
    """
    if df is not None:
        summary = {
            "Transactions": len(df),
            "Total Revenue": df['revenue'].sum(),
            "Total Profit": df['profit'].sum(),
            "Avg Margin": df['profit_margin'].mean()
        }
        return summary
    return {}