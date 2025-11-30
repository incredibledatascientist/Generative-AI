import streamlit as st

st.title("Streamlit Tutorial")
st.header("Heading - Basics of streamlit")
st.subheader("Sub Heading - Taking input from user")

name = st.text_input("Enter Your Name")
if name:
    st.write(f"Your name is {name}")

age = st.slider("Your age", 0, 100)
if age:
    st.write(f"Your age is {age}")
    
st.markdown(f"**markdown: Your name is {name} & age is {age}**")
# st.markdown(f"**markdown: Your name is {name} & age is {age}**")
# st.markdown(f"*****markdown: Your name is {name} & age is {age}******")

st.text("Taking Select Input From the User")

prog_languages = [
    "Python",
    "Java",
    "C & C++",
    "Go",
    "Java Script",
    "SQL"
]

language = st.selectbox("Choose your favorite programming language", prog_languages)
if language:
    st.write(f"Your fevorite language is {language}")
    
speak_english = st.checkbox("Do you speak english?")
if speak_english:
    st.write(f"You speaks english")
    
resume = st.file_uploader("Upload your resume")
if resume:
    st.write("Your resume is uploaded")