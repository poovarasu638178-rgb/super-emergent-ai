import streamlit as st
import google.generativeai as genai

genai.configure(api_key="AIzaSyBqSqlqQ2Uv-vjwUsJYcR9wvvHApNRuZ0Q")

st.title("🚀 Super Emergent AI v2.0 - ONE CLICK APPS!")
app_idea = st.text_input("What app?", "calculator, chat, game...")

if st.button("🎨 BUILD LIVE APP") and app_idea:
    with st.spinner("AI Building..."):
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(f"""Create SINGLE HTML FILE for "{app_idea}" with CSS+JS inside <style><script>. Fully working, mobile-ready.""")
    
    # ✅ AUTO-PREVIEW (no click needed!)
    st.components.v1.html(response.text, height=600)
    st.code(response.text, language='html')
    
    st.download_button("💾 DOWNLOAD HTML", response.text, "app.html")

