import pdfplumber
import re

def analyze_key():
    key_path = "c:/Users/ADMIN/Downloads/De thi toeic/ETS 2025/ETSS 2025/RC Key.pdf"
    
    try:
        with pdfplumber.open(key_path) as pdf:
            print(f"Total Pages: {len(pdf.pages)}")
            
            # Read first 2 pages to understand structure
            for i in range(min(2, len(pdf.pages))):
                page = pdf.pages[i]
                text = page.extract_text()
                print(f"--- Page {i+1} ---")
                print(text[:1000]) # First 1000 chars
                
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    analyze_key()
