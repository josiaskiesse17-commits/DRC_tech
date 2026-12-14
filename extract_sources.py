import urllib.request
import os
from pypdf import PdfReader

sources = {
    "ARPTC_T4_25": "https://arptc.gouv.cd/app/uploads/2026/04/ARPTC_RAPPORT-T4-25_10-04-2026.pdf",
    "ARPTC_T1_26": "https://arptc.gouv.cd/app/uploads/2026/06/ARPTC_RAPPORT-T1-26_15-06-26-OK.pdf",
    "ITU_IDI_2025": "https://www.itu.int/dms_pub/itu-d/opb/ind/D-IND-ICT_MDD-2025-1-PDF-E.pdf",
    "ARPTC_BILAN_2022_2023": "https://arptc.gouv.cd/app/uploads/2024/11/BILAN-ANNUEL-DU-MARCHE-DE-LA-TELEPHONIE-MOBILE-2022-2023.pdf",
    "ARPTC_INTERNET_S2_2023": "https://arptc.gouv.cd/app/uploads/2024/10/Rapport-observatoire-du-marque%CC%81-de-lInternet-mobile-et-fixe-au-2e%CC%80me-Semestre-2023.pdf",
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
        with open(pdf_path, "wb") as f:
            f.write(data)
        print(f"  Downloaded {len(data)} bytes")
        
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
