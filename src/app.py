import base64
import os
from io import BytesIO

import gradio as gr
from dotenv import load_dotenv
from openai import OpenAI
from PIL import Image


load_dotenv()


def get_client() -> OpenAI:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set. Add it to a .env file or your shell environment.")
    return OpenAI(api_key=api_key)


def generate_design(prompt: str) -> Image.Image:
    if not prompt or not prompt.strip():
        raise gr.Error("Enter a design prompt first.")

    client = get_client()
    response = client.images.generate(
        model="gpt-image-1",
        prompt=prompt.strip(),
        size="1024x1024",
    )

    image_base64 = response.data[0].b64_json
    image_bytes = base64.b64decode(image_base64)
    return Image.open(BytesIO(image_bytes))


demo = gr.Interface(
    fn=generate_design,
    inputs=gr.Textbox(
        lines=3,
        label="Design prompt",
        placeholder="Example: futuristic electric vehicle concept art with blue lighting",
    ),
    outputs=gr.Image(type="pil", label="Generated design"),
    title="AI Design Generator",
    description="Generate AI-powered design concepts from natural language prompts using OpenAI image generation.",
)


if __name__ == "__main__":
    demo.launch()
