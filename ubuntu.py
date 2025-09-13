import 
pip install requests

import os
from urllib.parse import urlparse
from datetime import datetime

def is_image(response):
    content_type = response.headers.get('Content-Type', '')
    return 'image' in content_type.lower()

def get_filename(url):
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename or '.' not in filename:
        filename = f"image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
    return filename

def fetch_image(url, folder):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        if not is_image(response):
            print(f"✗ Skipped (not an image): {url}")
            return

        filename = get_filename(url)
        filepath = os.path.join(folder, filename)

        if os.path.exists(filepath):
            print(f"✗ Skipped (duplicate): {filename}")
            return

        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    folder = "Fetched_Images"
    os.makedirs(folder, exist_ok=True)

    urls = input("Enter image URLs separated by commas:\n").split(',')

    for url in urls:
        url = url.strip()
        if url:
            fetch_image(url, folder)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()