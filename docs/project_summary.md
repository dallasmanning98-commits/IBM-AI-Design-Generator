# Project Summary

## Objective

Build a browser-based AI design generator that converts natural-language prompts into concept images.

## Approach

The project uses OpenAI image generation from Python and wraps the workflow in a Gradio interface. The notebook validates API setup, generates test images, decodes returned base64 image content, and then exposes the generation function through a web UI.

## Deliverables

- `src/app.py`: runnable Gradio application.
- `notebooks/ai_design_generator_capstone.ipynb`: sanitized capstone notebook.
- `examples/`: sample generated outputs.
- `docs/`: course and Gradio reference material.

## Security

The original project included a local `.env` file. This curated repository excludes secrets and includes `.env.example` instead.
