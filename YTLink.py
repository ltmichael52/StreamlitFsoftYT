import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="YouTube Video")

st.title("🎥 YouTube Playlist Video")

components.iframe(
    "https://www.youtube.com/embed/-xHi4pPJZvw?list=PLbasHvejlbNg7iUelYGF4DVRMllcyZJWq&index=2",
    height=450,
    scrolling=False,
)
