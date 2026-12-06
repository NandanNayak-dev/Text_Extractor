# Text Extractor

This project extracts visible text from a local image using the Groq API and a vision-capable language model. It sends the image as Base64-encoded data, requests a JSON response, and validates the result with Pydantic.

## Requirements

- Python 3.11 or newer
- A Groq API key
- [uv](https://docs.astral.sh/uv/) (recommended for managing the project)

## Setup

From this folder, install dependencies:

```powershell
uv sync
```

Create a `.env` file in the project root and add:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

Keep `image.png` in the project root, or update the `image_path` value in `img.py` to use a different image.

## Run

```powershell
uv run python img.py
```

The script prints both the raw Groq JSON response and the extracted text.

## Project Structure

- `img.py` - Loads the image, calls the Groq vision model, and validates the extracted text.
- `image.png` - Default sample image used for OCR.
- `pyproject.toml` - Python version, dependencies, and project metadata.
- `src/test/` - Package source directory.
- `uv.lock` - Locked dependency versions.

## Dependencies

- `groq` - Groq API client
- `pydantic` - JSON schema and response validation
- `python-dotenv` - Environment variable loading