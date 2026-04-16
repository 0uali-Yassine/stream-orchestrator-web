from openai import OpenAI

client = OpenAI()

async def generate(text):
    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a real-time voice assistant."},
            {"role": "user", "content": text}
        ]
    )

    return res.choices[0].message.content