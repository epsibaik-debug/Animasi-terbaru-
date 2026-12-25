# Cerita "Halo, gue Calvin" gaya balok, 1080x1920, dengan suara Indonesia otomatis.
# python cerita.py          -> suara edge-tts + video
# python cerita.py --tes    -> tanpa internet (nada pengganti suara)
import array, math, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
RATE = 24000
COWOK, CEWEK = "id-ID-ArdiNeural", "id-ID-GadisNeural"
# (adegan, pembicara, suara, nada, teks)
BARIS = [
    ("gerbang", "calvin", COWOK, "+12Hz", "Halo, gue Calvin!"),
    ("seragam", "calvin", COWOK, "+12Hz", "Gue baru aja masuk SMK. Seragam baru, sekolah baru, deg-degan baru."),
    ("salah", "calvin", COWOK, "+12Hz", "Hari pertama, gue udah salah masuk kelas."),
    ("depan", "calvin", COWOK, "+12Hz", "Mana duduknya paling depan lagi. Malu banget!"),
    ("sapa", "calvin", COWOK, "+12Hz", "Untung ada yang nyapa."),
    ("sapa", "teman", CEWEK, "+5Hz", "Santai, gue juga nyasar."),
    ("teman", "calvin", COWOK, "+12Hz", "Dari situ gue punya temen pertama."),
    ("akhir", "calvin", COWOK, "+12Hz", "Kira-kira besok ada kejadian apa lagi, ya? Follow buat bagian dua!"),
]
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F = {n: ImageFont.truetype(FONT, n) for n in (44, 56, 64, 110)}
GARIS = (30, 30, 40)


def kotak(d, box, warna, r=14):
    d.rounded_rectangle([int(v) for v in box], r, fill=warna, outline=GARIS, width=6)


def tulis(d, xy, teks, uk=64, warna="white", tepi=8):
    d.text(xy, teks, font=F[uk], fill=warna, anchor="mm", stroke_width=tepi, stroke_fill=GARIS)


def orang(d, x, y, s, t, mulut=0.0, baju=(35, 90, 200), rambut=(45, 30, 25), lambai=False, tas=True,
          malu=False, jalan=False, rok=False):
    """x = tengah badan, y = telapak kaki, s = skala"""
    def k(a, b, c, e, warna, r=14):
        kotak(d, (x + a * s, y + b * s, x + c * s, y + e * s), warna, r)
    ayun = math.sin(t * 9) * 16 if jalan else 0
    for sisi, geser in ((-1, ayun), (1, -ayun)):
        k(min(0, sisi * 90), -200 + geser * .2, max(0, sisi * 90), -30 + geser, (30, 45, 90))
        k(min(0, sisi * 95), -45 + geser, max(0, sisi * 95), geser, (245, 245, 245))
    k(-100, -430, 100, -190, baju)
    if not rok:
        for gx in (-62, 48):
            k(gx, -424, gx + 14, -196, (255, 255, 255), 3)
    kulit = (240, 190, 150)
    k(-165, -425, -102, -250, baju)
    k(-160, -255, -107, -205, kulit)
    if lambai:
        g = math.sin(t * 10) * 18
        k(102, -430, 165, -370, baju)
        k(120 + g, -560, 172 + g, -405, baju)
        k(120 + g, -615, 175 + g, -555, kulit)
    else:
        k(102, -425, 165, -250, baju)
        k(107, -255, 160, -205, kulit)
    if tas:
        d.line([(x - 90 * s, y - 425 * s), (x + 90 * s, y - 220 * s)], fill=(120, 75, 40), width=max(6, int(24 * s)))
        k(55, -270, 150, -180, (140, 90, 50))
    k(-125, -660, 125, -432, kulit, int(50 * s))
    k(-135, -690, 135, -600, rambut, int(34 * s))
    if rok:
        k(-150, -640, -108, -440, rambut)
        k(108, -640, 150, -440, rambut)
    kedip = (t % 3.1) < .12
    for mx in (-55, 55):
        k(mx - 14, -568 if not kedip else -556, mx + 14, -535 if not kedip else -548, GARIS, int(12 * s))
    if malu:
        for mx in (-85, 85):
            d.ellipse([x + (mx - 25) * s, y - 520 * s, x + (mx + 25) * s, y - 495 * s], fill=(235, 110, 110))
    if mulut > .08:
        k(-35, -502, 35, -490 + 45 * mulut, (120, 30, 40), int(14 * s))
    else:
        d.arc([x - 40 * s, y - 525 * s, x + 40 * s, y - 475 * s], 20, 160, fill=GARIS, width=max(4, int(9 * s)))


def latar_luar(d, t):
    d.rectangle([0, 0, W, H], fill=(130, 205, 250))
    for i in range(3):
        cx = (i * 430 + t * 25) % (W + 300) - 150
        kotak(d, (cx, 230 + i * 90, cx + 220, 300 + i * 90), (255, 255, 255), 35)
    kotak(d, (90, 620, 990, 1330), (245, 220, 160))
    kotak(d, (60, 540, 1020, 650), (190, 70, 60))
    tulis(d, (540, 710), "SMK", 110)
    for bx in (150, 350, 620, 820):
        for by in (820, 1010):
            kotak(d, (bx, by, bx + 110, by + 120), (150, 210, 235))
    kotak(d, (480, 1120, 600, 1330), (120, 80, 50))
    d.rectangle([0, 1330, W, H], fill=(105, 180, 90))
    d.polygon([(450, 1330), (630, 1330), (900, H), (180, H)], fill=(190, 190, 195))


def latar_kelas(d, papan):
    d.rectangle([0, 0, W, H], fill=(250, 235, 200))
    d.rectangle([0, 1300, W, H], fill=(180, 130, 85))
    for gy in range(1300, H, 90):
        d.line([(0, gy), (W, gy)], fill=(150, 105, 70), width=4)
    kotak(d, (110, 440, 970, 860), (40, 110, 80), 20)
    tulis(d, (540, 650), papan, 64)


def meja(d, x, y):
    kotak(d, (x - 190, y, x + 190, y + 50), (200, 140, 80))
    for kx in (x - 165, x + 130):
        kotak(d, (kx, y + 50, kx + 35, y + 250), (140, 95, 55), 6)


def gambar(adegan, t, siapa, mulut):
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    mc = mulut if siapa == "calvin" else 0
    mt = mulut if siapa == "teman" else 0
    teman = dict(baju=(230, 110, 160), rambut=(70, 40, 20), tas=False, rok=True)
    if adegan == "gerbang":
        latar_luar(d, t)
        orang(d, 540, 1550, 1.15, t, mc, lambai=True)
        tulis(d, (540, 390), "PERKENALAN", 110, (255, 220, 40))
    elif adegan == "seragam":
        latar_luar(d, t)
        orang(d, min(540, 100 + t * 130), 1550, 1.05, t, mc, jalan=100 + t * 130 < 540)
        for i, kata in enumerate(("Seragam baru", "Sekolah baru", "Deg-degan baru")):
            if t > 1.4 + i * 1.1:
                tulis(d, (540, 300 + i * 90), kata, 64, (255, 220, 40))
    elif adegan in ("salah", "depan"):
        latar_kelas(d, "KELAS 12" if adegan == "salah" else "KELAS 10")
        for i, x in enumerate((180, 900)):
            orang(d, x, 1340, .62, t + i, baju=(60, 150, 90) if i else (200, 90, 50), tas=False)
        if adegan == "salah":
            orang(d, 540, 1560, 1.05, t, mc, malu=True)
            tulis(d, (540, 330), "SALAH KELAS!", 110, (255, 80, 70))
        else:
            orang(d, 540, 1500, 1.0, t, mc, malu=True)
            meja(d, 540, 1270)
            tulis(d, (850 + math.sin(t * 20) * 6, 930), "...", 110)
    elif adegan in ("sapa", "teman"):
        jalan = adegan == "teman"
        latar_luar(d, t)
        orang(d, 320, 1550, .92, t, mc, jalan=jalan)
        orang(d, 760, 1550, .92, t + 1.3, mt, lambai=not jalan, jalan=jalan, **teman)
        if jalan:
            tulis(d, (540, 390), "TEMAN PERTAMA +1", 64, (255, 220, 40))
    else:
        latar_luar(d, t)
        orang(d, 320, 1550, .92, t, mc, lambai=True)
        orang(d, 760, 1550, .92, t + 1, lambai=True, **teman)
        p = 1 + .06 * math.sin(t * 8)
        kotak(d, (540 - 290 * p, 340 - 70 * p, 540 + 290 * p, 340 + 70 * p), (240, 50, 80), 40)
        tulis(d, (540, 340), "FOLLOW  >  PART 2", 56)
    return img


def subtitle(img, teks, siapa):
    d = ImageDraw.Draw(img)
    baris, kini = [], ""
    for kata in teks.split():
        coba = (kini + " " + kata).strip()
        if d.textlength(coba, font=F[56]) > 820 and kini:
            baris.append(kini)
            kini = kata
        else:
            kini = coba
    baris.append(kini)
    for i, b in enumerate(baris):
        tulis(d, (540, 1450 + i * 75 - len(baris) * 20), b, 56, "white" if siapa == "calvin" else (255, 170, 210))


def suara(i, voice, nada, teks, tes):
    if tes:
        src = ["-f", "lavfi", "-i", f"sine=frequency=220:duration={1 + len(teks) / 18:.2f}"]
    else:
        import edge_tts
        for coba in range(3):
            try:
                edge_tts.Communicate(teks, voice, pitch=nada, rate="+5%").save_sync(f"suara{i}.mp3")
                break
            except Exception as e:
                if coba == 2:
                    raise
                print("coba lagi:", e)
        src = ["-i", f"suara{i}.mp3"]
    raw = subprocess.run(["ffmpeg", "-v", "error", *src, "-ac", "1", "-ar", str(RATE), "-f", "s16le", "-"],
                         check=True, capture_output=True).stdout
    return array.array("h", raw)


def main():
    tes = "--tes" in sys.argv
    pcm, klip = array.array("h"), []
    per = RATE // FPS
    for i, (adegan, siapa, voice, nada, teks) in enumerate(BARIS):
        s = suara(i, voice, nada, teks, tes)
        s.extend([0] * int(RATE * .35))
        s.extend([0] * (-len(s) % per))  # panjang tiap klip pas kelipatan frame
        klip.append((adegan, siapa, teks, s))
        pcm.extend(s)
    with open("suara.raw", "wb") as f:
        f.write(pcm.tobytes())
    video = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-f", "s16le", "-ar", str(RATE), "-ac", "1", "-i", "suara.raw",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", "cerita-calvin.mp4"],
        stdin=subprocess.PIPE)
    lama, sebelum = 0, None
    for adegan, siapa, teks, s in klip:
        if adegan != sebelum:
            lama, sebelum = 0, adegan
        for n in range(len(s) // per):
            potong = s[n * per:(n + 1) * per]
            keras = min(1.0, sum(map(abs, potong)) / len(potong) / 3500)
            img = gambar(adegan, lama / FPS, siapa, keras)
            subtitle(img, teks, siapa)
            video.stdin.write(img.tobytes())
            lama += 1
    video.stdin.close()
    if video.wait():
        sys.exit("ffmpeg gagal")
    print(f"selesai: cerita-calvin.mp4 ({len(pcm) / RATE:.1f} detik)")


main()
