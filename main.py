import langchain_helper as lch
import streamlit as st
import textwrap

st.title("Asistente de YouTube")

with st.sidebar:
    # Creating a form so we have a submit button at the end
    with st.form(key="my_form"):
        youtube_url = st.sidebar.text_area(label = "URL")

        query = st.sidebar.text_area(label = "Pregunta sobre el video: ")

        submit_button = st.form_submit_button(label='Enviar')

if query and youtube_url:
    db = lch.create_vectorDB_from_youtube_url(youtube_url)
    answer, docs = lch.generate_answer(db, query)
    st.subheader("Respuesta:")
    st.text(textwrap.fill(answer, width=100))


