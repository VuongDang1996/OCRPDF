import pdfplumber

def check_for_images():
    key_path = "c:/Users/ADMIN/Downloads/De thi toeic/ETS 2025/ETSS 2025/RC Key.pdf"
    
    try:
        with pdfplumber.open(key_path) as pdf:
            print(f"Total Pages: {len(pdf.pages)}")
            page = pdf.pages[0]
            print(f"Page 1 details:")
            print(f"Objects: {len(page.objects)}")
            print(f"Images: {len(page.images)}")
            
            if len(page.extract_text()) == 0 and len(page.images) > 0:
                print("CONCLUSION: PDF is likely scanned images.")
            else:
                print("CONCLUSION: PDF might contain text or complex layout.")
                
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    check_for_images()
