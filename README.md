# AI Design Generator Capstone

This repository contains an IBM capstone project for building an AI-powered design generator with OpenAI image generation and a Gradio web interface.

The project demonstrates how a user can enter a natural-language design prompt and receive generated concept art through a simple browser-based UI.

## Features

- Prompt-based image generation
- OpenAI image API integration
- Gradio web interface
- Sanitized capstone notebook
- Example generated images
- Course and Gradio reference PDFs

## Project Structure

```text
ibm-ai-design-generator/
├── docs/
│   ├── Course_End_Project.pdf
│   └── Gradio_Documentation.pdf
├── examples/
│   ├── electric_car.png
│   ├── flying_car_query.png
│   ├── gan_hemman.webp
│   └── live_web_app_query.png
├── notebooks/
│   └── ai_design_generator_capstone.ipynb
├── src/
│   └── app.py
├── .env.example
├── .gitignore
├── requirements-full.txt
├── requirements.txt
└── README.md
```

## Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

For macOS/Linux:

```bash
source .venv/bin/activate
```

## API Key

Create a `.env` file in the project root:

```text
OPENAI_API_KEY=your_api_key_here
```

The real `.env` file is ignored by Git.

## Run the Gradio App

```bash
python src/app.py
```

Gradio will print a local URL. Open it in your browser, enter a design prompt, and generate an image.

## Notebook

The notebook in `notebooks/` preserves the capstone workflow. Outputs and secret-printing cells were sanitized before committing.

## Notes

The original dataset zip and `.env` file are excluded from this repository. The repo keeps the runnable app, sanitized notebook, reference documents, and example generated designs.
