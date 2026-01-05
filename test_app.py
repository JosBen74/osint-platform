"""
Enkel test-app för att verifiera att Streamlit fungerar
"""
import streamlit as st

st.set_page_config(
    page_title="Test OSINT Platform",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 OSINT Platform - Test")

st.write("Om du ser detta fungerar Streamlit!")

# Test button
if st.button("Klicka mig!", type="primary"):
    st.success("✅ Knappen fungerar!")
    st.balloons()

# Test form
with st.form("test_form"):
    name = st.text_input("Namn")
    submit = st.form_submit_button("Skicka")

    if submit:
        st.success(f"Formulär fungerar! Hej {name}!")

# Test sidebar
with st.sidebar:
    st.header("Sidebar Test")
    st.write("Sidebar fungerar också!")

st.info("Om allt ovan fungerar, så är grundfunktionaliteten OK.")
