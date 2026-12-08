import pygame
import random
import math
import time
import os

# Jalankan di Pydroid 3 dengan library pygame yang sudah terpasang.
pygame.init()

try:
    pygame.mixer.init()
    nama_lagu = "Aku_Milikmu.mp3"
    if not os.path.exists(nama_lagu):
        nama_lagu = "galau.mp3"
    pygame.mixer.music.load(nama_lagu)
    music_ready = True
except pygame.error:
    music_ready = False
    print("Audio tidak dapat dimuat. Pastikan Aku_Milikmu.mp3 ada di folder yang sama.")

# Layar penuh pada perangkat Android
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
pygame.display.set_caption("Lagu - Animasi Hati")

W, H = screen.get_size()
clock = pygame.time.Clock()

font_main = pygame.font.Font(None, 65)
font_sub = pygame.font.Font(None, 65)

# Posisi hati disesuaikan agar tetap terlihat di layar HP.
CX = int(W * 0.73)
CY = H // 2

# Atur jeda lirik di sini jika diperlukan.
OFFSET = 0.0

# Satu baris = satu potongan lirik. Angka = detik kemunculannya.
BASE_LYRICS = [
    (2.5, "Jalinan cinta, tulus suci"),
    (7.0, "Terpadu, terikat erat"),
    (11.0, "Jangan terpisah lagi"),
    (15.0, "Waktu 'kan menguji"),
    (18.1, "cinta kita berdua"),
    (21.0, "Mungkinkah kumiliki"),
    (25.6, "cinta seperti ini lagi?"),
    (28.5, "Jangan biarkan aku"),
    (31.6, "kehilangan dirimu"),
    (34.5, "Coba dengarkanlah sumpahku"),
    (40.1, "(janji suci) dari hati"),
    (44.5, "Aku cinta kamu"),
    (45.3, "Jangan dengar kata mereka"),
    (51.1, "yang tak ingin kita satu"),
    (53.8, "Yakinkan"),
    (56.0, "aku milikmu,"),
    (57.8, "aku milikmu"),
	(65.0,"___ALYAWWWW___KK")
]

LYRICS = [(t + OFFSET, txt) for t, txt in BASE_LYRICS]


def heart(t, scale, cx, cy):
    x = 16 * math.sin(t) ** 3
    y = (
        13 * math.cos(t)
        - 5 * math.cos(2 * t)
        - 2 * math.cos(3 * t)
        - math.cos(4 * t)
    )
    return cx + x * scale, cy - y * scale


class Thread:
    def __init__(self, scale):
        self.scale = scale
        angle = random.uniform(0, 6.28)
        radius = random.uniform(5, 70)
        self.x = CX + math.cos(angle) * radius
        self.y = CY + math.sin(angle) * radius
        self.vx = random.uniform(-2, 2)
        self.vy = random.uniform(-2, 2)
        self.t = random.uniform(0, 6.28)
        self.speed = random.uniform(0.025, 0.045)
        self.off = random.uniform(0, 1000)
        self.trail = [(self.x, self.y)]

    def update(self):
        self.off += 0.05
        self.t += self.speed

        tx, ty = heart(self.t, min(W, H) * 0.015 * self.scale, CX, CY)
        tx += math.sin(self.off) * 9
        ty += math.cos(self.off * 1.3) * 9

        dx = tx - self.x
        dy = ty - self.y
        self.vx += dx * 0.12
        self.vy += dy * 0.12
        self.vx *= 0.80
        self.vy *= 0.80
        self.x += self.vx
        self.y += self.vy

        self.trail.append((self.x, self.y))
        if len(self.trail) > 145:
            self.trail.pop(0)

    def draw(self, surface):
        if len(self.trail) > 10:
            pygame.draw.aalines(
                surface, (255, 255, 255), False, self.trail
            )


stars = [
    [
        random.uniform(0, W),
        random.uniform(0, H),
        random.uniform(0.2, 0.9),
    ]
    for _ in range(180)
]

fireworks = []
last_fw = 0

# Area lirik (harus bebas dari kembang api).
HS = min(W, H) * 0.015
LEBAR_LIRIK = int(CX - 16 * HS - W * 0.05 - 20)
PUSAT_X = int(W * 0.05) + LEBAR_LIRIK // 2
PUSAT_Y = int(CY + 2.5 * HS)
AREA_LIRIK = pygame.Rect(
    PUSAT_X - LEBAR_LIRIK // 2 - 20, PUSAT_Y - 130,
    LEBAR_LIRIK + 40, 260,
)
roket = []
urutan = 0

# Titik ledakan (posisi x, y sebagai bagian dari layar).
TITIK = [
    (0.22, 0.17), (0.75, 0.80), (0.28, 0.35), (0.72, 0.22),
    (0.22, 0.70), (0.55, 0.12), (0.50, 0.88), (0.78, 0.34),
    (0.18, 0.84), (0.48, 0.28), (0.45, 0.68),
]
WARNA = [
    (255, 215, 100), (110, 215, 255), (255, 105, 160),
    (170, 255, 140), (200, 140, 255), (255, 150, 80),
]


def ledakkan(x, y):
    warna = random.choice(WARNA)
    for i in range(70):
        sudut = random.uniform(0, math.tau)
        if i < 50:  # cincin luar
            laju = random.uniform(3.8, 5.2)
            c = warna
        else:  # inti berwarna terang
            laju = random.uniform(0.8, 2.8)
            c = (255, 245, 220)
        fireworks.append({
            "x": x, "y": y,
            "vx": math.cos(sudut) * laju,
            "vy": math.sin(sudut) * laju,
            "umur": 0, "maks": random.randint(45, 70),
            "warna": c, "ekor": [(x, y)],
        })
threads = []

for scale, count in [
    (1.0, 20),
    (0.74, 16),
    (0.52, 14),
    (0.34, 10),
    (0.20, 8),
]:
    for _ in range(count):
        threads.append(Thread(scale))

if music_ready:
    pygame.mixer.music.play()

start = time.time()
idx = 0
shown = []
running = True

try:
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
            elif event.type == pygame.FINGERDOWN:
                # Ketuk layar untuk keluar.
                running = False

        elapsed = time.time() - start
        screen.fill((0, 0, 0))

        for star in stars:
            pygame.draw.circle(
                screen,
                (100, 100, 100),
                (int(star[0]), int(star[1])),
                1,
            )
            star[1] += star[2]
            if star[1] > H:
                star[1] = -5
                star[0] = random.uniform(0, W)

        # Luncurkan roket baru dari bawah.
        if elapsed - last_fw > 0.45:
            tx, ty = TITIK[urutan % len(TITIK)]
            urutan += 1
            tx = tx * W + random.randint(-40, 40)
            ty = ty * H + random.randint(-40, 40)
            roket.append([tx, min(H, ty + H * 0.25), ty])
            last_fw = elapsed

        for r in roket[:]:
            r[1] -= max(4, (r[1] - r[2]) * 0.09)  # melambat di puncak
            if not AREA_LIRIK.collidepoint(r[0], r[1]):
                pygame.draw.line(
                    screen, (255, 200, 120),
                    (r[0], r[1]), (r[0], r[1] + 22), 3,
                )
            if r[1] <= r[2] + 6:
                roket.remove(r)
                ledakkan(r[0], r[2])

        for p in fireworks[:]:
            p["umur"] += 1
            if p["umur"] > p["maks"]:
                fireworks.remove(p)
                continue

            p["vx"] *= 0.955  # hambatan udara
            p["vy"] = p["vy"] * 0.955 + 0.06  # gravitasi
            p["x"] += p["vx"]
            p["y"] += p["vy"]
            p["ekor"].append((p["x"], p["y"]))
            if len(p["ekor"]) > 6:
                p["ekor"].pop(0)

            sisa = 1 - p["umur"] / p["maks"]
            # Berkelap-kelip menjelang padam.
            if sisa < 0.3 and random.random() < 0.35:
                continue
            if AREA_LIRIK.collidepoint(p["x"], p["y"]):
                continue

            terang = min(1.0, sisa * 1.5)
            warna = [int(v * terang) for v in p["warna"]]
            redup = [v // 2 for v in warna]
            ekor = [
                t for t in p["ekor"] if not AREA_LIRIK.collidepoint(*t)
            ]
            if len(ekor) > 1:
                pygame.draw.lines(screen, redup, False, ekor, 2)
            pygame.draw.circle(
                screen, warna, (int(p["x"]), int(p["y"])),
                3 if sisa > 0.5 else 2,
            )

        for thread in threads:
            thread.update()
            thread.draw(screen)

        pygame.draw.circle(
            screen,
            (180, 230, 255),
            (int(CX), int(CY - 5)),
            5,
        )

        if idx < len(LYRICS) and elapsed >= LYRICS[idx][0]:
            shown.append(LYRICS[idx][1])
            if len(shown) > 1:
                shown.pop(0)
            idx += 1

        # Teks lirik berada di sisi kiri dan menyesuaikan lebar HP.
        lyric_x = int(W * 0.05)
        # Lebar lirik dibatasi sampai tepi kiri hati.
        heart_size = min(W, H) * 0.015
        max_width = int(CX - 16 * heart_size - lyric_x - 20)

        # Ukuran tetap 65; lirik panjang dipecah menjadi beberapa baris.
        blocks = []
        gap = int(H * 0.02)  # jarak antar lirik

        for i, lyric in enumerate(shown):
            font = font_main if i == len(shown) - 1 else font_sub
            color = (
                (255, 255, 255)
                if i == len(shown) - 1
                else (110, 110, 110)
            )

            lines = []
            line = ""
            for word in lyric.split():
                test = (line + " " + word).strip()
                if line and font.size(test)[0] > max_width:
                    lines.append(line)
                    line = word
                else:
                    line = test
            lines.append(line)

            blocks.append((font, color, lines))

        # Hitung tinggi semua lirik agar sejajar dengan tengah hati.
        total = sum(f.get_linesize() * len(ls) for f, _, ls in blocks)
        total += gap * max(0, len(blocks) - 1)
        y = int(CY + 2.5 * heart_size - total / 2)

        for font, color, lines in blocks:
            for line in lines:
                screen.blit(font.render(line, True, color), (lyric_x, y))
                y += font.get_linesize()
            y += gap

        pygame.display.flip()
        clock.tick(60)

        if elapsed >70.0:
            running = False

finally:
    if music_ready:
        pygame.mixer.music.stop()
    pygame.quit()