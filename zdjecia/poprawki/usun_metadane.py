# Całkowite usunięcie metadanych (bez ponownej kompresji – obraz bit w bit bez zmian):
#  - PNG: zostają tylko chunki obrazu (IHDR, PLTE, IDAT, IEND); usuwa m.in. tEXt/iTXt/zTXt
#    (workflow/prompt z Comfy w JSON), eXIf, iCCP, sRGB, gAMA, pHYs, tIME, caBX (C2PA)
#  - JPEG: usuwa wszystkie segmenty APP0–APP15 (JFIF, EXIF, XMP, ICC, IPTC, C2PA/JUMBF) i COM
import sys, struct, zlib
KEEP_PNG = {b"IHDR", b"PLTE", b"IDAT", b"IEND"}
def clean_png(d):
    out = bytearray(d[:8]); i = 8
    while i < len(d):
        n, t = struct.unpack(">I4s", d[i:i + 8])
        if t in KEEP_PNG: out += d[i:i + 12 + n]
        i += 12 + n
    return bytes(out)
def clean_jpg(d):
    out = bytearray(b"\xff\xd8"); i = 2
    while True:
        m = d[i + 1]
        if m == 0xDA: out += d[i:]; return bytes(out)          # od SOS do końca – dane obrazu
        n = struct.unpack(">H", d[i + 2:i + 4])[0]
        if not (0xE0 <= m <= 0xEF or m == 0xFE): out += d[i:i + 2 + n]
        i += 2 + n
for f in sys.argv[1:]:
    d = open(f, "rb").read()
    c = clean_png(d) if d[:8] == b"\x89PNG\r\n\x1a\n" else clean_jpg(d)
    open(f, "wb").write(c); print(f"{f}: {len(d)} -> {len(c)} B")
