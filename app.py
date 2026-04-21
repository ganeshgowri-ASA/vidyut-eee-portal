import streamlit as st
import pandas as pd

st.set_page_config(page_title="Vignan University EEE Portal", page_icon="⚡", layout="wide")

st.markdown("""
<style>
    .main { background-color: #f8f9fa; }
    .stMetric { background-color: #ffffff; padding: 15px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    .sidebar .sidebar-content { background-color: #0a1733; color: white; }
    h1, h2, h3 { color: #0a1733; }
</style>
""", unsafe_allow_html=True)

def home():
    st.title("⚡ Vignan University EEE Portal")
    st.subheader("Excellence in Electrical and Electronics Engineering")
    st.image("https://via.placeholder.com/1200x400.png?text=Vignan+EEE+Department+Highlights", use_container_width=True)
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Students", "1200+")
    col2.metric("Faculty", "45+")
    col3.metric("Placement %", "87%")

def academics():
    st.header("📚 Academic Programs")
    with st.expander("Undergraduate (B.Tech)"):
        st.write("Four-year program focusing on Power Systems, Control, and Electronics.")
    with st.expander("Postgraduate (M.Tech)"):
        st.write("Specializations in Power Electronics and Renewable Energy.")

def placements():
    st.header("🎓 Placements & Career")
    st.write("Our graduates are hired by top core and IT companies.")
    st.table(pd.DataFrame({
        "Company": ["TCS", "NTPC", "BHEL", "Ather", "Schneider"],
        "Sector": ["IT", "PSU", "PSU", "EV", "Core"]
    }))

st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Home", "Academics", "Placements", "Contact"])

if page == "Home": home()
elif page == "Academics": academics()
elif page == "Placements": placements()
elif page == "Contact": st.header("📞 Contact Us")
