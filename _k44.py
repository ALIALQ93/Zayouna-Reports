import pymupdf
from pathlib import Path
trans = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
out_root = Path(r"C:\Users\asus\AppData\Local\Temp\zayouna-sample")
for pdf in Path("الكشوفات/44").glob("*.pdf"):
    tag = "".join(ch for ch in pdf.name.translate(trans) if ch.isdigit())
    doc = pymupdf.open(pdf)
    out = out_root / f"k{tag}"
    out.mkdir(parents=True, exist_ok=True)
    print(tag, pdf.name, "pages", doc.page_count, "size", pdf.stat().st_size)
    # statement page plus a couple of attachments for later if needed
    for i in range(min(doc.page_count, 3)):
        pix = doc[i].get_pixmap(matrix=pymupdf.Matrix(1.8, 1.8))
        pix.save(out / f"p{i+1}.png")
    # also render remaining pages at lower res only if needed later; save page count
    (out / "pages.txt").write_text(str(doc.page_count), encoding="utf-8")
