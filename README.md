🌍 Ubuntu Image Fetcher

"A person is a person through other persons." – Ubuntu Philosophy

The Ubuntu Image Fetcher is a mindful Python tool for downloading images from the web.
It connects you to the global community by fetching and organizing images while respecting errors gracefully.

✨ Features

📥 Download from any website

Direct image URLs (e.g., .jpg, .png)

Google Drive file links (auto-converted)

Webpages with multiple images (scrapes <img> tags)

🛡️ Safe & respectful

Handles errors gracefully (403, 404, etc.)

User-Agent spoofing to bypass simple restrictions

Saves files even if PIL cannot parse them

🗂️ Organized downloads

Images are saved inside a Fetched_Images/ folder

Uses proper filenames and extensions

🔄 Fallback system

Direct download first

If not an image → tries webpage scraping

🚀 Usage
1. Clone this repo
git clone https://github.com/your-username/ubuntu-image-fetcher.git
cd ubuntu-image-fetcher

2. Install dependencies
pip install requests pillow beautifulsoup4

3. Run the program
python ubuntu_image_fetcher.py

4. Example session
Welcome to the Ubuntu Image Fetcher
A tool for mindfully collecting images from the web

Please enter the image URL(s) (separate multiple with commas): https://unsplash.com/photos/CJutkMbDol8
✓ Saved CJutkMbDol8.jpg (2400x1600) -> Fetched_Images/CJutkMbDol8.jpg

Connection strengthened. Community enriched.

📌 Notes & Limitations

Some websites block bots with advanced protections (CAPTCHA, login walls).

Google Drive works for public files only.

Webpage scraping may fetch many small icons/logos in addition to main images.

🔮 Future Improvements

 Add interactive selection for images on a page

 Auto-deduplicate files (save with -copy or version numbers)

 Support bulk input from a text file

 Async downloads for faster fetching

🤝 Ubuntu Principles in Action

Community → Connecting with the web’s shared images

Respect → Graceful error handling without crashes

Sharing → Organized storage for later use

Practicality → A simple tool solving a real need

📜 License

MIT License – free to use, share, and modify.