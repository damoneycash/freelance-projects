import streamlit as st
st.set_page_config(layout="wide")
import individual_needs
import collective_needs
PAGES = {
    "Individual needs": individual_needs,
    "Collective needs": collective_needs,
    }

st.sidebar.header('Tools :gear:', )
selection = st.sidebar.radio("  ", list(PAGES.keys()))
page = PAGES[selection]
page.main()