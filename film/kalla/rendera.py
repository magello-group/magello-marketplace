"""Renderar filmen. Kräver Chrome, ffmpeg och: pip install playwright

python rendera.py ut.mp4

Ljudet kommer från ljud.m4a, som görs med ljud.sh.
"""
import subprocess, sys, tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from playwright.sync_api import sync_playwright

FPS, PARTS = 30, 4
PAGE = Path(__file__).resolve().with_name("film.html").as_uri()


def part(job):
    n, out = job
    with sync_playwright() as p:
        page = p.chromium.launch(channel="chrome").new_page(viewport={"width": 1920, "height": 1080})
        page.goto(PAGE)
        page.evaluate("document.fonts.ready.then(() => 1)")
        page.wait_for_timeout(800)
        total = round(page.evaluate("DUR") * FPS)
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                               "-c:v", "libx264", "-crf", "19", "-threads", "2", "-vf", "scale=in_range=pc:out_range=tv,format=yuv420p", out],
                              stdin=subprocess.PIPE)
        for i in range(total * n // PARTS, total * (n + 1) // PARTS):
            page.evaluate(f"render({i / FPS})")
            ff.stdin.write(page.screenshot(type="jpeg", quality=95))
        ff.stdin.close()
        if ff.wait():
            raise RuntimeError("ffmpeg misslyckades")
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with tempfile.TemporaryDirectory() as tmp:
        with ProcessPoolExecutor(PARTS) as pool:
            files = list(pool.map(part, [(n, f"{tmp}/{n}.mp4") for n in range(PARTS)]))
        lista = Path(tmp, "lista.txt")
        lista.write_text("".join(f"file '{f}'\n" for f in files))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lista),
                        "-i", str(Path(__file__).resolve().with_name("ljud.m4a")), "-map", "0:v", "-map", "1:a", "-c", "copy",
                        "-movflags", "+faststart", sys.argv[1]], check=True)
