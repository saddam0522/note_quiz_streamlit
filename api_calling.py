from google import genai
from dotenv import load_dotenv
import os,io
from gtts import gTTS

#loading environment variable
load_dotenv()

my_api_key = os.getenv("GEMINI_API_KEY")

#initialie a client
client = genai.Client(api_key=my_api_key)

#note generator
def note_generator(images):
    promt = """ Summarize the picture in note format at max 50 words for each image, 
    please give a short description for the topics if needed ,
    use bullet points for remarkable items,
    use the language as probided in the image
    make sure to add necessary markdown to differentiate different section"""

    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents=[images,promt]  
    )

    return response.text


#Audio Transcript
def audio_transcription(text):
    spech = gTTS(text, lang='bn', slow=False)
    audio_buffer = io.BytesIO()
    spech.write_to_fp(audio_buffer)
    return audio_buffer



#Quize Generate
def quiz_generator(image,difficulty):

    prompt = f"Generate 5 mcq for each image probided based on the {difficulty}. make sure to add markdown.language as in the image "

    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents= [image,prompt]
    )

    return response.text