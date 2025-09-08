import requests
import os
import hashlib
from urllib.parse import urlparse

def get_filename_from_url(url):
    # Extract filename from URL or generate one if missing.
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:  
        filename = "downloaded_image.jpg"
    return filename

def get_file_hash(content):
    # Generate a hash for the content to detect duplicates.
    return hashlib.md5(content).hexdigest()

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Allow multiple URLs
    urls = input("Please enter one or more image URLs (comma separated): ").split(",")

    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)

    # Track hashes of saved images to avoid duplicates
    saved_hashes = set()

    for url in [u.strip() for u in urls if u.strip()]:
        try:
            # Fetch image
            response = requests.get(url, timeout=10, headers={"User-Agent": "UbuntuFetcher/1.0"})
            response.raise_for_status()

            # Only allow safe content types (e.g., images)
            content_type = response.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                print(f"Skipped: {url} (not an image)")
                continue

            # Check duplicates using hash
            file_hash = get_file_hash(response.content)
            if file_hash in saved_hashes:
                print(f"✗ Duplicate skipped: {url}")
                continue
            saved_hashes.add(file_hash)

            # Save image
            filename = get_filename_from_url(url)
            filepath = os.path.join("Fetched_Images", filename)
            with open(filepath, 'wb') as f:
                f.write(response.content)

            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}\n")

        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error with {url}: {e}")
        except Exception as e:
            print(f"✗ An error occurred with {url}: {e}")

    print("Connection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
