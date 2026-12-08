import streamlit as st
st.set_page_config(layout="wide")
import full_table
import by_analytical_line
import by_scientist
import home
PAGES = {
    " Home": home,
    "By analytical line": by_analytical_line,
    "By scientist": by_scientist,
    "Full table": full_table
    }

st.sidebar.header('Tools :gear:', )
selection = st.sidebar.radio("  ", list(PAGES.keys()))
page = PAGES[selection]
page.main()