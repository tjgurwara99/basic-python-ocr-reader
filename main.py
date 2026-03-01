import sys
import io
import os
import requests
from PIL import Image
import pytesseract


def read_text_from_url(url: str) -> str:
    """Download an image from a URL and extract all printed text using OCR."""
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    image = Image.open(io.BytesIO(response.content))
    text = pytesseract.image_to_string(image)
    return text.strip()


def read_text_from_file(path: str) -> str:
    """Open an image from a local file path and extract all printed text using OCR."""
    image = Image.open(path)
    text = pytesseract.image_to_string(image)
    return text.strip()


def read_text_from_stdin() -> str:
    """Read binary image data from stdin and extract all printed text using OCR."""
    data = sys.stdin.buffer.read()
    image = Image.open(io.BytesIO(data))
    text = pytesseract.image_to_string(image)
    return text.strip()


def main():
    # If no argument is given and stdin is not a TTY, read from stdin
    if len(sys.argv) < 2:
        if not sys.stdin.isatty():
            print("Extracting text from stdin\n")
            text = read_text_from_stdin()
        else:
            print("Usage: python main.py <image_url|image_path>")
            print("       cat image.png | python main.py")
            sys.exit(1)
    else:
        source = sys.argv[1]
        if source.startswith("http://") or source.startswith("https://"):
            print(f"Extracting text from URL: {source}\n")
            text = read_text_from_url(source)
        elif os.path.isfile(source):
            print(f"Extracting text from file: {source}\n")
            text = read_text_from_file(source)
        else:
            print(f"Error: '{source}' is not a valid URL or file path.")
            sys.exit(1)

    if text:
        print("--- Extracted Text ---")
        print(text)
    else:
        print("No text found in the image.")


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    main()
