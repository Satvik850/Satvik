import streamlit as st
st.title("Hello, Streamlit!")
name = st.text_input("Enter your name:")
if st.button("Submit"):
    if name:  
        st.write(f"Hello, {name}!")
    else:
        st.write("Please enter your name.")