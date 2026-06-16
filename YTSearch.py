import streamlit as st
from yt_dlp import YoutubeDL

st.title("🔍 YouTube Search")

query = st.text_input("Search videos")

if query:
    with st.spinner("Searching..."):
        ydl_opts = {
            "quiet": True,
            "extract_flat": True,
        }

        with YoutubeDL(ydl_opts) as ydl:
            results = ydl.extract_info(
                f"ytsearch10:{query}",
                download=False
            )

        for video in results["entries"]:
            title = video.get("title")
            video_id = video.get("id")

            st.subheader(title)

            if st.button(f"Play {video_id}"):
                st.video(f"https://www.youtube.com/watch?v={video_id}")

            st.divider()
            