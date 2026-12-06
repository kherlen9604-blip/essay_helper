from idlelib import sidebar

import streamlit as st
from pypdf import PdfReader
st.title("Writing Helper")
text = st.text_area("Enter your text here")
f = st.sidebar.file_uploader("Upload a file", type=["pdf","txt"])
target = st.sidebar.number_input("Target word count:")
#search = st.sidebar.number_input("Search a word:")
find = st.sidebar.text_input("Find")
replace = st.sidebar.text_input("Replace")
if f is not None:
    if "pdf" in f.type:
        reader = PdfReader(f)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
    if "txt" in f.type:
        text = f.read().decode("utf-8")
st.write(text)
if text is not None:
    if text is not "":
        if find is not "" and replace is not "":
            text = text.replace(find, replace)
            st.write("After edit:", text)
        counter = text.split()
        words = len(counter)
        st.write("There are", words, "words in your text")
        sentences = text.count(".") + text.count("!") + text.count("?")
        st.write("There are", sentences, "sentences in your text")
        time = words / 200
        st.write("You need", time, "mins to read this text aloud.")
        st.write("There are", len(text), "characters in your text")
        if target is not None and target != 0:
            remain = target - words
            st.write("You need", remain, "more words in your text")


