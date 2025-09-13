import os
import requests
from PIL import Image
from io import BytesIO
import mimetypes
from urllib.parse import urlparse, parse_qs
from bs4 import BeautifulSoup

# ---------- Helper: Extract Google Drive File ID ----------
def extract_drive_id(url):
    if "drive.google.com" in url:
        if "/file/d/" in url:
            return url.split("/file/d/")[1].split("/")[0]
        elif "id=" in url:
            return parse_qs(urlparse(url).query).get("id", [None])[0]
    return None

# ---------- Safe Downloader ----------
def download_file(url, save_dir):
    try:
        headers = {"User-Agent": "Mozilla/5.0"}  # Bypass 403 Forbidden
        response = requests.get(url, stream=True, timeout=15, headers=headers)
        response.raise_for_status()

        # Detect MIME type
        content_type = response.headers.get("Content-Type", "")
        extension = mimetypes.guess_extension(content_type.split(";")[0].strip())

        if not extension:
            extension = ".bin"

        # Clean filename
        filename = os.path.basename(url.split("?")[0]) or "downloaded_file"
        save_path = os.path.join(save_dir, filename + extension)

        # If it's an image, handle with PIL
        if "image" in content_type:
            try:
                img = Image.open(BytesIO(response.content))
                width, height = img.size
                img.save(save_path)
                print(f"✓ Saved {filename}{extension} ({width}x{height}) -> {save_path}")
            except Exception as e:
                print(f"⚠ Could not process image with PIL: {e}")
                with open(save_path, "wb") as f:
                    f.write(response.content)
                print(f"✓ Saved raw image data -> {save_path}")
        else:
            # Non-image → Save raw
            with open(save_path, "wb") as f:
                f.write(response.content)
            print(f"✓ Saved non-image file -> {save_path}")

    except Exception as e:
        print(f"✗ Failed to save {url}: {e}")

# ---------- Scraper for webpages ----------
def fetch_images_from_page(url, save_dir):
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, timeout=15, headers=headers)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        img_tags = soup.find_all("img")

        if not img_tags:
            print(f"✗ No images found at {url}")
            return

        for i, img_tag in enumerate(img_tags, start=1):
            img_url = img_tag.get("src") or img_tag.get("data-src")
            if not img_url:
                continue

            # Handle relative URLs
            if img_url.startswith("//"):
                img_url = "https:" + img_url
            elif img_url.startswith("/"):
                parsed = urlparse(url)
                img_url = f"{parsed.scheme}://{parsed.netloc}{img_url}"

            print(f"→ Fetching image {i}: {img_url}")
            download_file(img_url, save_dir)

    except Exception as e:
        print(f"✗ Could not fetch images from page {url}: {e}")

# ---------- Main ----------
def main():
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    urls = input("Please enter the image URL(s) (separate multiple with commas): ").split(",")

    for url in urls:
        url = url.strip()
        if not url:
            continue

        # Handle Google Drive links
        file_id = extract_drive_id(url)
        if file_id:
            url = f"https://drive.google.com/uc?export=download&id={file_id}"
            download_file(url, save_dir)
            continue

        # Try direct download first
        try:
            headers = {"User-Agent": "Mozilla/5.0"}
            head = requests.head(url, allow_redirects=True, timeout=10, headers=headers)
            if "image" in head.headers.get("Content-Type", ""):
                download_file(url, save_dir)
                continue
        except:
            pass

        # If not a direct image, scrape webpage
        fetch_images_from_page(url, save_dir)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
