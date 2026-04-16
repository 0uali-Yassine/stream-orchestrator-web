from services.stt import transcribe
from services.llm import generate
from services.tts import speak
from services.vad.vad import detect_speech

async def process_audio(audio_chunk):

    # 1. Detect if user is speaking
    if not detect_speech(audio_chunk):
        return None

    # 2. Speech → Text
    text = await transcribe(audio_chunk)

    if not text:
        return None

    # 3. AI reasoning
    response = await generate(text)

    # 4. Text → Speech
    audio = await speak(response)

    return audio