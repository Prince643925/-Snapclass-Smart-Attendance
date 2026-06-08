import streamlit as st

def footer_home():

    st.markdown("""
        <div style="
            text-align:center;
            margin-top:30px;
            padding-bottom:15px;
        ">
            <p style="
                color:#E0E3FF;
                font-size:14px;
                letter-spacing:0.5px;
                opacity:0.9;
            ">
                Crafted with ❤️ by Prince Singh
            </p>
        </div>
    """, unsafe_allow_html=True)
    

def footer_dashboard():

    st.markdown("""
        <div style="
            text-align:center;
            margin-top:30px;
            padding-bottom:15px;
        ">
            <p style="
                color:black;
                font-size:14px;
                letter-spacing:0.5px;
                opacity:0.9;
            ">
                Crafted with ❤️ by Prince Singh
            </p>
        </div>
    """, unsafe_allow_html=True)