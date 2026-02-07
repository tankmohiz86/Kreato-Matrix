import streamlit as st
import streamlit.components.v1 as components

# Set page config
st.set_page_config(
    page_title="Kreato Matrix | Digital Innovation Studio",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Hide Streamlit default elements
hide_streamlit_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stApp {
        margin: 0;
        padding: 0;
    }
    </style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# Read HTML file
with open('index.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

# Read CSS file
with open('styles.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

# Read JavaScript file
with open('script.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

# Inject CSS and JS into HTML
full_html = html_content.replace('</head>', f'<style>{css_content}</style></head>')
full_html = full_html.replace('</body>', f'<script>{js_content}</script></body>')

# Remove external file references since we're embedding everything
full_html = full_html.replace('<link rel="stylesheet" href="styles.css">', '')
full_html = full_html.replace('<script src="script.js"></script>', '')

# Render the complete HTML page
components.html(full_html, height=3000, scrolling=True)