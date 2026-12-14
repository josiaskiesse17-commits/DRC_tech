import urllib.request
import os
from pypdf import PdfReader

sources = {
    "WB_DE4A_2020": "https://thedocs.worldbank.org/en/doc/61714f214ed04bcd6e9623ad0e215897-0400012021/related/DRC-DE4A-EN-Final.pdf",
    "GSMA_DRC_2025": "https://www.gsma.com/about-us/regions/africa/wp-content/uploads/2025/09/GSMA-DRC-DIGITAL-ECONOMY-REPORT-18-SEPTEMBER.pdf",
    "ITU_IDI_2025_RETRY": "https://www.itu.int/dms_pub/itu-d/opb/ind/D-IND-ICT_MDD-2025-1-PDF-E.pdf",
}

os.makedirs("extracted", exist_ok=True)

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36",
    "Accept": "application/pdf,*/*",
    "Accept-Language": "en-US,en;q=0.9",
}

for name, url in sources.items():
    pdf_path = f"extracted/{name}.pdf"
    txt_path = f"extracted/{name}.txt"
    try:
        print(f"Downloading {name}...")
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=90) as resp:
            data = resp.read()
        print(f"  Downloaded {len(data)} bytes, starts with: {data[:10]}")
        with open(pdf_path, "wb") as f:
            f.write(data)
        
        reader = PdfReader(pdf_path)
        text_parts = []
        for i, page in enumerate(reader.pages):
            try:
                t = page.extract_text()
                if t:
                    text_parts.append(f"\n--- PAGE {i+1} ---\n{t}")
            except Exception as e:
                text_parts.append(f"\n--- PAGE {i+1} (extract error: {e}) ---\n")
        full_text = "\n".join(text_parts)
        with open(txt_path, "w", encoding="utf-8") as f:
            f.write(full_text)
        print(f"  Extracted {len(full_text)} chars of text from {len(reader.pages)} pages -> {txt_path}")
    except Exception as e:
        print(f"  ERROR for {name}: {type(e).__name__}: {e}")
