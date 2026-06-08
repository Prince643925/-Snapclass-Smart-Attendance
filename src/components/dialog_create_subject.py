import streamlit as st
from src.database.db import create_subject



@st.dialog("Create New Subject")
def create_subject_dialog(teacher_id):
    st.write("Enter the details of new subject")

    with st.form("create_subject_form"):
        sub_id = st.text_input("Subject Code", placeholder="CS101")
        sub_name = st.text_input("Subject Name", placeholder="Introduction to Computer Science")
        sub_section = st.text_input("Section", placeholder="A")

        submit = st.form_submit_button("Create Subject Now")

        if submit:
            if sub_id and sub_name and sub_section:
                try:
                    create_subject(
                        sub_id.strip().upper(),
                        sub_name,
                        sub_section,
                        teacher_id
                    )
                    st.success("Subject Created Successfully!")
                    st.rerun()
                except Exception as e:
                    st.error(f"Error: {str(e)}")
            else:
                st.warning("Please fill all fields")
