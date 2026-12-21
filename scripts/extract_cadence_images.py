import pymupdf
import os

pdf_path = r'C:\Users\jobot\.gemini\antigravity\brain\d8ede828-6d82-4fcc-89e9-77a7318b818a\.user_uploaded\media_1793813515936_b9391944.pdf'
doc = pymupdf.open(pdf_path)
os.makedirs('extracted_cadence', exist_ok=True)

# Extract images from pages 7, 8, 10, 13, 14, 21, 22
pages_to_check = [7, 8, 10, 13, 14, 21, 22]

for p_num in pages_to_check:
    page = doc[p_num - 1]
    for img_idx, img in enumerate(page.get_images()):
        xref = img[0]
        base_img = doc.extract_image(xref)
        img_bytes = base_img['image']
        ext = base_img['ext']
        fname = f'extracted_cadence/p{p_num}_img{img_idx+1}.{ext}'
        with open(fname, 'wb') as f:
            f.write(img_bytes)
        print(f"Saved {fname}: {base_img['width']}x{base_img['height']}")

# Also let's render the entire page or crop from page 8 and page 14 at high dpi
for p in [8, 14]:
    page = doc[p - 1]
    pix = page.get_pixmap(dpi=200)
    pix.save(f'extracted_cadence/full_page_{p}.png')
    print(f"Saved full page {p}")
