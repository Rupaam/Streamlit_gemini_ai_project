# from google import genai
# from dotenv import load_dotenv
# import os

# #loading the environment
# load_dotenv()
# my_api_key = os.getenv("Gemini_API_KEY")

# #initializing a client
# client = genai.Client(api_key=my_api_key)

# #note generator
# def note_gen(images):

#     prompt = """Summarize the picture in not format in m
#     " and make sure to bold the importance the word "
#     "or add necessary markdown to differentiate diffe"""

#     response = client.models.generate_content(
#         model="gemini-3-flash-preview",
#         content=[images, prompt]
#     )
#     return response.text



import google.generativeai as genai
from dotenv import load_dotenv
from gtts import gTTS
import os
import io

# loading the environment
load_dotenv()
my_api_key = os.getenv("Gemini_API_KEY")

# configure API
genai.configure(api_key=my_api_key)

# note generator
def note_gen(images):

    prompt = """Summarize the picture in note format 
    and make important words bold using markdown."""

    model = genai.GenerativeModel("gemini-3-flash-preview")

    response = model.generate_content([*images, prompt])
    
    return response.text

def audio_transcription(text):
    speech= gTTS(text, lang='en', slow =False)
# speech.save("welcome.mp3")
    audio_buffer= io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer

def quiz_gen(image,difficulty):
     prompt = f"Generate some quiezez based on the {difficulty}. Make sure to add markdown to differentiate the options."

     model = genai.GenerativeModel("gemini-3-flash-preview")

     response = model.generate_content([*image, prompt])
    
     return response.text