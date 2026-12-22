import pymupdf
from pathlib import Path
trans = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
out_root = Path(r"C:\Users\asus\AppData\Local\Temp\zayouna-sample")
# crop the data rows of each first page into two or three bands
bands = {
    "195": [(0.14, 0.32)],
    "196": [(0.12, 0.36), (0.36, 0.58), (0.58, 0.78)],
    "197": [(0.12, 0.42)],
    "198": [(0.12, 0.50)],
    "199": [(0.12, 0.50)],
}
for tag, spans in bands.items():
    pdf = next(p for p in Path("الكشوفات/44").glob("*.pdf") if tag in p.name.translate(trans))
    page = pymupdf.open(pdf)[0]
    r = page.rect
    out = out_root / f"k{tag}"
    for i, (y0, y1) in enumerate(spans, 1):
        c = pymupdf.Rect(r.width*0.02, r.height*y0, r.width*0.98, r.height*y1)
        pix = page.get_pixmap(matrix=pymupdf.Matrix(2.6, 2.6), clip=c)
        pix.save(out / f"band{i}.png")
        print(tag, i, pix.width, pix.height)
    c = pymupdf.Rect(r.width*0.02, r.height*0.72, r.width*0.98, r.height*0.90)
    pix = page.get_pixmap(matrix=pymupdf.Matrix(2.4, 2.4), clip=c)
    pix.save(out / "foot.png")
