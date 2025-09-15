import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    print("Ubuntu Image Fetcher 🌍")
    print('"I am because we are" - Let’s connect respectfully to the web and fetch a shared image.\n')

    url = input("Enter the image URL: ").strip()

    # Create the directory if it doesn't exist
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        response = requests.get(url, stream=True, timeout=10)
        response.raise_for_status()  # Will raise HTTPError for bad responses

        # Attempt to extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename or '.' not in filename:
            # If filename is missing or doesn't contain an extension, generate one
            content_type = response.headers.get('Content-Type', '')
            extension = content_type.split('/')[-1] if '/' in content_type else 'jpg'
            filename = f"image_{uuid.uuid4().hex[:8]}.{extension}"

        filepath = os.path.join(save_dir, filename)

        # Save the image in binary mode
        with open(filepath, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)

        print(f"\n✅ Image successfully fetched and saved as: {filepath}")

    except requests.exceptions.HTTPError as http_err:
        print(f"\n⚠️ HTTP error occurred: {http_err}")
    except requests.exceptions.RequestException as req_err:
        print(f"\n⚠️ Request error occurred: {req_err}")
    except Exception as e:
        print(f"\n⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()
