import sys
import io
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


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <image_url>")
        sys.exit(1)

    url = sys.argv[1]
    print(f"Extracting text from: {url}\n")

    text = read_text_from_url(url)

    if text:
        print("--- Extracted Text ---")
        print(text)
    else:
        print("No text found in the image.")


if __name__ == "__main__":
    main()
