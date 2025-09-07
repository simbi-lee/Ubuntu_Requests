import requests
import os
import hashlib
from urllib.parse import urlparse, unquote

def fetch_image(url, directory="Fetched_Images", seen_hashes=None):
    """
    Fetch an image from the given URL and save it locally.
    Returns the filepath if successful, else None.
    """
    try:
        # Create directory if it doesn't exist
        os.makedirs(directory, exist_ok=True)

        # Fetch the image with a timeout
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()  # Handle bad status codes

        # Check content type to ensure it's an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipping {url} (Not an image: {content_type})")
            return None

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # Decode URL-encoded characters
        filename = unquote(filename)

        if not filename:
         filename = "downloaded_image.jpg"

        # Ensure filename is safe (remove forbidden chars for Windows)
        forbidden = '<>:"/\\|?*'
        for char in forbidden:
         filename = filename.replace(char, "_")

        # Generate a fallback name if filename is empty
        if not filename:
            extension = content_type.split("/")[-1] or "jpg"
            filename = f"downloaded_image.{extension}"

        filepath = os.path.join(directory, filename)

        # Read content safely
        content = response.content
        file_hash = hashlib.md5(content).hexdigest()

        # Prevent duplicates
        if seen_hashes is not None and file_hash in seen_hashes:
            print(f"✗ Skipping {url} (Duplicate image)")
            return None

        # Save file in binary mode
        with open(filepath, "wb") as f:
            f.write(content)

        if seen_hashes is not None:
            seen_hashes.add(file_hash)

        print(f"✓ Successfully fetched: {filename}")
        return filepath

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for {url}: {e}")

    return None


def main():
    print("🌍 Welcome to the Ubuntu Image Fetcher")
    print(" 'I am because we are.'\n")
    print("This tool helps you respectfully fetch and organize shared images.\n")

    # Allow multiple URLs
    urls = input("Enter image URLs (separate multiple URLs with spaces): ").split()

    if not urls:
        print("✗ No URLs provided. Exiting.")
        return

    # Track seen image hashes to avoid duplicates
    seen_hashes = set()

    for url in urls:
        fetch_image(url, seen_hashes=seen_hashes)

    print("\n✓ Connection strengthened. Community enriched.")


if __name__ == "__main__":
    main()