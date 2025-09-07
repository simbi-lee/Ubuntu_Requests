# 🌍 Ubuntu Image Fetcher  
*"I am because we are"*  

A mindful Python tool that connects to the global community of the web, respectfully fetches shared images, and organizes them for later appreciation — inspired by the African philosophy of **Ubuntu**.  

---

## ✨ Features  

- **Community Connection** → Fetches multiple images from the web at once.  
- **Respect & Safety** → Verifies content type before saving, handles errors gracefully.  
- **Sharing & Organization** → Saves images in a dedicated `Fetched_Images/` directory.  
- **Duplicate Prevention** → Skips duplicate images using file hash checks.  
- **Practicality** → Extracts filenames from URLs or generates them automatically.  

---

## 🚀 How It Works  

1. Prompts the user for one or more image URLs.  
2. Creates a `Fetched_Images` directory (if it doesn’t already exist).  
3. Downloads each image and saves it with an appropriate filename.  
4. Skips non-image files and duplicates.  
5. Prints a clear success/error message for each URL.  

---

## 📦 Requirements  

- Python 3.7+  
- [requests](https://pypi.org/project/requests/) library  

Install dependencies:  

```bash
pip install requests