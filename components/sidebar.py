"""Logo and theme."""
import streamlit as st
from backend import rag

def style():
    st.logo(str(rag.ROOT / "assets/logo.png"), size="large")
    st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Barlow:wght@400;500&family=Barlow+Condensed:wght@600;700&display=swap');
.stApp{background:#EEF3F9;font-family:'Barlow',sans-serif}
h1,h2,h3{font-family:'Barlow Condensed',sans-serif!important;color:#1F2638;text-transform:uppercase}
.block-container{padding-top:3.5rem;max-width:1250px}
[data-testid="stSidebar"]{background:#1F2638}[data-testid="stSidebar"] *{color:#E8ECF4!important}
[data-testid="stSidebarNav"] a[aria-current="page"]{background:#0B4EA2;border-left:4px solid #E2A62B}
.bar{background:#fff;padding:10px 18px;display:flex;justify-content:space-between;font-family:'Barlow Condensed';font-size:1.25rem;font-weight:700;color:#1F2638;border-bottom:3px solid #0B4EA2}
.head{margin:14px 0 18px}.head h1{display:inline;padding:0;margin-right:18px}.crumb{color:#475467;text-transform:uppercase;font-size:.85rem}.head p{margin:2px 0;color:#475467}
.card{background:#fff;margin-bottom:14px;color:#1F2638;border-radius:4px;overflow:hidden;box-shadow:0 1px 3px #1f263822}
.card b{display:block;background:#1F2638;color:#fff;padding:8px 14px;font-family:'Barlow Condensed';font-size:1.1rem;text-transform:uppercase}
.card div{padding:10px 14px}.card small{display:block;font-size:.9rem;line-height:1.6}
.stat b{background:#0B4EA2}.stat strong{font-family:'Barlow Condensed';font-size:2.3rem}
[data-testid="stForm"],[data-testid="stExpander"]{background:#fff;border-radius:4px}
.stButton button,.stDownloadButton button,.stFormSubmitButton button{border-radius:3px}
</style>""", unsafe_allow_html=True)
