import streamlit as st
from api_calling import note_gen , audio_transcription , quiz_gen
from PIL import Image


st.title("Note summary and Quiz generator")
st.markdown("Upload upto 3 images for your note summary and quiz generator")
st.divider()

with st.sidebar:
    st.header("Control")
    images = st.file_uploader(
        "Upload the photos of your note",
        type= ['jpg', 'jpeg','png'],
        accept_multiple_files = True
    )
    pil_images=[]

    for img in images:
        pil_img= Image.open(img)
        pil_images.append(pil_img)
    if images:
        if len(images)>3:
            st.error("Upload at max 3 photos")
        else:
            col=st.columns(len(images))
            st.subheader("Uploaded files")
            for i, img in enumerate(images):
               with col[i]:
                 st.image(img) 
    #dificulity
    selected_option = st.selectbox(
        "Enter the dificulity of your quiz",
        ["Easy", "Medium","Hard"],
        index= None
    ) 
    #if selected_option:
    #   st.markdown(f"You selected **{selected_option}** as dificulity")
    #else:
     #   st.error("Enter a dificulity")      
    pressed= st.button("Click the button to initiate the AI", type = "primary")

if pressed:
    if not images:
        st.error("you must upload 1 images")
    if not selected_option:
        st.error("You must choose a dificulity")
    if images and selected_option:
        # 3 container 
        #note
        with st.container(border= True):
            st.subheader("Your Note")
            ##api calling
            with st.spinner("AI is writing for you"):
             gen_note= note_gen(pil_images)
             st.markdown(gen_note)



            st.text("Your note will be shown here")
        #audio part
        with st.container(border= True):
            st.subheader("Audio Transcription")



            with st.spinner("AI is making Audio for you"):
             gen_note = gen_note.replace("#","")
             gen_note = gen_note.replace("*","")
             gen_note = gen_note.replace("_","")
             gen_note = gen_note.replace("'","")
            #gen_note = gen_note.replace("*","")
             audio_transcript = audio_transcription(gen_note)
             st.audio(audio_transcript)

        #quiz
        with st.container(border= True):
            st.subheader(f"Quiz {selected_option} and Ans")
            with st.spinner("AI is making quiz for you"):

             quizzes = quiz_gen(pil_images, selected_option)

             st.markdown(quizzes)
        
