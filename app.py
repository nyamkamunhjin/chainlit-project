import os

import chainlit as cl
from google import genai
from google.genai import types

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

MODEL = "gemini-2.5-flash"


@cl.on_chat_start
async def start():
    cl.user_session.set("history", [])
    await cl.Message(content="Hello! I'm powered by Gemini 2.5. How can I help?").send()


@cl.on_message
async def main(message: cl.Message):
    history = cl.user_session.get("history")

    parts = [types.Part(text=message.content)]

    # Handle image attachments
    for element in message.elements:
        if "image" in element.mime:
            with open(element.path, "rb") as f:
                image_data = f.read()
            parts.append(
                types.Part(
                    inline_data=types.Blob(
                        mime_type=element.mime,
                        data=image_data,
                    )
                )
            )

    history.append(types.Content(role="user", parts=parts))

    # Stream the response
    msg = cl.Message(content="")
    await msg.send()

    full_response = ""
    response = client.models.generate_content_stream(
        model=MODEL,
        contents=history,
        config=types.GenerateContentConfig(
            temperature=0.7,
            max_output_tokens=8192,
        ),
    )

    for chunk in response:
        if chunk.text:
            full_response += chunk.text
            await msg.stream_token(chunk.text)

    await msg.update()

    history.append(
        types.Content(role="model", parts=[types.Part(text=full_response)])
    )
    cl.user_session.set("history", history)
