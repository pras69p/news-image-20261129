#!/usr/bin/env python3
"""News Image Summarizer - make.fun bounty solution"""
import os, sys
from pathlib import Path

def find_image():
    for p in ["news_image.png","news-image-20261129-kit/image.png"]:
        if os.path.exists(p): return p
    for f in Path("news-image-20261129-kit").glob("*"):
        if f.suffix.lower() in [".png",".jpg",".jpeg",".webp"]: return str(f)
    return None

def main():
    image_path = find_image()
    if not image_path:
        print("Image not found!"); sys.exit(1)
    print(f"Found image: {image_path}")
    
    api_key = os.environ.get("GEMINI_API_KEY","")
    if not api_key:
        print("No GEMINI_API_KEY - add in GitHub Secrets!")
        sys.exit(1)
    
    import google.generativeai as genai
    import PIL.Image
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-1.5-flash")
    img = PIL.Image.open(image_path)
    
    response = model.generate_content([
        "This is a world news summary image from November 29, 2026. "
        "List ALL news headlines and stories visible. "
        "For each story: give headline and 1-2 sentence summary. "
        "Be complete and accurate.", img
    ])
    
    print("\n=== NEWS SUMMARY ===")
    print(response.text)
    with open("output.txt","w") as f: f.write(response.text)
    print("\nSaved to output.txt")

if __name__ == "__main__":
    main()
