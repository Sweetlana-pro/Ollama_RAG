# rag_api.py
import os
from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from pdf_rag_clean import ingest_pdf, split_documents, create_vector_db, create_retriever, create_chain  # your existing RAG functions
from langchain_ollama import ChatOllama

#voice
from fastapi.responses import StreamingResponse
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs import stream
import openai

# Load environment 
load_dotenv()

DOC_PATH = "./data/RiptieUserGuide.pdf"
MODEL_NAME = "llama3.2"

# Initialize FastAPI 
app = FastAPI(title="RAG + Audio API")

# Global initialization (load once)
print("Initializing RAG components...")
data = ingest_pdf(DOC_PATH)
chunks = split_documents(data)
vector_db = create_vector_db(chunks)
llm = ChatOllama(model=MODEL_NAME)
retriever = create_retriever(vector_db, llm)
chain = create_chain(retriever, llm)
print("✅ RAG agent ready!")

# ElevenLabs setup 
TTS_API_KEY = os.getenv("ELEVENLABS_API_KEY")
STT_API_KEY = os.getenv("ELEVENLABS_STT_API_KEY")

client = ElevenLabs(api_key=TTS_API_KEY)

class Query(BaseModel):
    question: str

class TTSRequest(BaseModel):
    text: str

@app.post("/query")
def query_rag(input: Query):
    print(f"Received question: {input.question}")
    result = chain.invoke(input=input.question)
    return {"answer": result}

@app.post("/speak")
def speak(request:TTSRequest):
    """
    Convert text to speech using ElevenLabs and stream it back as audio.
    """
    text_response = request.text
    print(f"Generating audio for text: {text_response[:50]}...")

    try:
        audio_stream = client._text_to_speech.stream(
            voice_id="2qfp6zPuviqeCOZIE9RZ",
            text=text_response
        )

        return StreamingResponse(audio_stream, media_type="audio/mpeg")
    except Exception as e:
        return {"error": str(e)}
    
# Speech-to-Text endpoint
@app.post("/transcribe")
async def transcribe_audio(file: UploadFile = File(...)):
    """
    Convert speech to text using ElevenLabs Speech-to-Text API.
    """
    print(f"Received audio file: {file.filename}")

    try:
        # Save file temporarily
        with open("temp_audio.wav", "wb") as temp_file:
            temp_file.write(await file.read())

        # Send request to ElevenLabs STT endpoint
        with open("temp_audio.wav", "rb") as audio_file:
            response = requests.post(
                "https://api.elevenlabs.io/v1/speech-to-text",  # example endpoint
                headers={"xi-api-key": STT_API_KEY},
                files={"file": audio_file}
            )

        if response.status_code == 200:
            result = response.json()
            return {"transcription": result.get("text", "")}
        else:
            return {"error": f"STT request failed: {response.text}"}

    except Exception as e:
        return {"error": str(e)}