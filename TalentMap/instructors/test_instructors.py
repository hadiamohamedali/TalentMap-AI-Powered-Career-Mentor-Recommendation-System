import streamlit as st
import os
from Instructors import instructor_image_urls

DEFAULT_IMAGE = None  

st.title("🧪 Instructor Images Test")

for instructor, image_path in instructor_image_urls.items():

    st.subheader(instructor)

    if image_path and os.path.exists(image_path):
        st.image(image_path, width=150)    
    elif DEFAULT_IMAGE:
        st.image(DEFAULT_IMAGE, width=150)
        st.warning("Image not found – default image used ⚠️")
    else:
        st.warning("Image not found – no image to display ⚠️")

    st.divider()
