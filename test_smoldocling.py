import torch
from transformers import AutoProcessor, AutoModelForVision2Seq
from PIL import Image
import fitz # PyMuPDF
import sys
import os

# Suppress warnings
import warnings
warnings.filterwarnings("ignore")

def test_smoldocling():
    print("Loading SmolDocling model...")
    # Use CPU if CUDA not available (user has Windows, maybe no CUDA setup, safe to default to CPU or auto)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Using device: {device}")

    try:
        processor = AutoProcessor.from_pretrained("ds4sd/SmolDocling-256M-preview")
        model = AutoModelForVision2Seq.from_pretrained(
            "ds4sd/SmolDocling-256M-preview", 
            torch_dtype=torch.float32 
        ).to(device)
    except Exception as e:
        print(f"Error loading model: {e}")
        return

    # Open PDF
    pdf_path = "c:/Users/ADMIN/Downloads/De thi toeic/ETS 2025/ETSS 2025/RC Key.pdf"
    print(f"Opening PDF: {pdf_path}")
    
    doc = fitz.open(pdf_path)
    page = doc.load_page(0) # First page
    pix = page.get_pixmap()
    image = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
    
    # Process
    print("Processing image...")
    prompt_text = "Convert this page to docling."
    
    messages = [
        {
            "role": "user",
            "content": [
                {"type": "image"},
                {"type": "text", "text": prompt_text}
            ]
        },
    ]
    
    prompt = processor.apply_chat_template(messages, add_generation_prompt=True)
    inputs = processor(text=prompt, images=[image], return_tensors="pt").to(device)
    
    generated_ids = model.generate(**inputs, max_new_tokens=500) # Short run for test
    prompt_length = inputs.input_ids.shape[1]
    trimmed_generated_ids = generated_ids[:, prompt_length:]
    doctags = processor.batch_decode(
        trimmed_generated_ids,
        skip_special_tokens=False,
    )[0].lstrip()
    
    print("\n--- Raw Output Sample ---")
    print(doctags[:500])
    
    # Simple check
    if "TEST" in doctags or "<text>" in doctags:
        print("\nSUCCESS: Model generated DocTags.")
    else:
        print("\nWARNING: Output might be empty.")

if __name__ == "__main__":
    test_smoldocling()
