import pdfplumber
import easyocr
import numpy as np
import warnings

# Suppress warnings
warnings.filterwarnings("ignore")

def test_ocr():
    print("Initializing Reader...")
    # GPU=False to be safe, though slow
    reader = easyocr.Reader(['en'], gpu=False) 
    
    pdf_path = "c:/Users/ADMIN/Downloads/De thi toeic/ETS 2025/ETSS 2025/RC Key.pdf"
    print(f"Opening {pdf_path}...")
    
    try:
        with pdfplumber.open(pdf_path) as pdf:
            print(f"Total Pages: {len(pdf.pages)}")
            page = pdf.pages[0]
            
            print("Converting page 1 to image...")
            # Resolution 300 for better OCR
            im = page.to_image(resolution=300).original
            
            print("Running OCR...")
            img_np = np.array(im)
            result = reader.readtext(img_np, detail=0)
            
            print("\n--- OCR Result Sample ---")
            print(result[:20])
            
            full_text = " ".join(result)
            if "ETS" in full_text or "Test" in full_text:
                print("\nSUCCESS: Found expected keywords.")
            else:
                print("\nWARNING: Text looks gibberish or empty.")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_ocr()
