import streamlit as st
from api_calling import note_generator,audio_transcription,quiz_generator
from PIL import Image


st.title("Note Summary and Quiz Generator")
st.markdown("upload upto 3 images to generate Note summary and Quizes")
st.divider()



with st.sidebar:
    st.header("Controls")
    uploaded_images = st.file_uploader(
       "Upload the photos of your Note",
       type=['jpg','jpeg','png'],
       accept_multiple_files=True 

    )

    images = []

    for img in uploaded_images:
        pil_img = Image.open(img)
        images.append(pil_img)

    if images:
        if len(images)>3:
            st.error("Upload at max 3 images")
        else:
            st.subheader("Uploaded Images")

            col = st.columns(len(images))

            for i,img in enumerate(images):
                with col[i]:
                    st.image(img)


    #Difficulty
    selected_option = st.selectbox(
        "Enter the difficullty of your Quiz",
        ("Eassy","Medium","Hard"),
        index = None
    )


    pressed = st.button("Click the Button to Initiate AI", type="primary")


if pressed:
    if not images :
        st.error("No image to Analyze")
    if not selected_option:
        st.error("You must have select a difficulty Level")

    if images and selected_option:

        #note
        with st.container(border=True):
            st.subheader("Your Note")

            with st.spinner("Your note is processing... ... ..."):
                notes = note_generator(images)
                st.markdown(notes)

        #Audio 
        with st.container(border=True):
            st.subheader("Audio Transcription")

            with st.spinner("Your Audio is processing... ... ..."):

                notes = notes.replace("#","")
                notes = notes.replace("*","")
                notes = notes.replace("-","")
                notes = notes.replace("`","")



                audio_transcripted = audio_transcription(notes)
                st.audio(audio_transcripted)

        #quiz
        with st.container(border=True):
            st.subheader(F"Quiz @{selected_option} Difficulty")
            
            with st.spinner("Your Quiz getting ready... ... ..."):

                quizzes = quiz_generator(images, selected_option)
                st.markdown(quizzes)


        