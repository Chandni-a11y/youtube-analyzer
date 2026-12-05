import streamlit as st
from youtube_analyzer import build_youtube_agent

st.set_page_config(
    page_title="YouTube video Analyzer",
    layout="centered"
)
st.title("AI Youtube video Analyzer")

# Cache = fast access, temp storage == most freq acessed
@st.cache_resource
def get_agent():
    return build_youtube_agent()

agent = get_agent()

#input box
video_url = st.text_input("Enter youTube Video Link") # str
button = st.button("Analyze video") # True/False

if video_url and button:
    with st.spinner("Analyzing video..."):
        response = agent.run(
            f"Analyze this video: {video_url}"
        )
    st.markdown("Analyze Report of Video:")
    st.markdown(response.content)