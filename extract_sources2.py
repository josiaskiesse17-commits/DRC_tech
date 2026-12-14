import urllib.request
import os
from pypdf import PdfReader

sources = {
    "ITU_IDI_2025": "https://www.itu.int/dms_pub/itu-d/opb/ind/D-IND-ICT_MDD-2025-1-PDF-E.pdf",
    "ITU_DAKAR_PRESENTATION": "https://www.itu.int/itu-d/sites/projectumc/wp-content/uploads/sites/42/2026/09/10.-FR-Day-3-Republique-Democratique-du-Congo-ARTPC.pdf",
}

os.makedirs("extracted", exist_ok=True)

for name, url in sources.items():
    pdf_path = f"extracted/{name}.pdf"
    txt_path = f"extracted/{name}.txt"
    try:
        print(f"Downloading {name}...")
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = resp.read()
        print(f"  Downloaded {len(data)} bytes, content-type check: {data[:20]}")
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
