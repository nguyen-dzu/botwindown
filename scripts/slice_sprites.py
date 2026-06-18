"""Cắt sprite sheet thành từng file PNG trong suốt."""

from __future__ import annotations

from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
SPRITES = ASSETS / "sprites"

SHEET1 = ASSETS / "sheet1_pet.png"
SHEET2 = ASSETS / "sheet2_scenes.png"


def is_checker(pixel: tuple[int, ...]) -> bool:
  r, g, b, a = pixel
  if a < 128:
    return True
  if abs(r - g) < 12 and abs(g - b) < 12:
    return True
  return False


def make_transparent(img: Image.Image) -> Image.Image:
  img = img.convert("RGBA")
  pixels = img.load()
  w, h = img.size
  for y in range(h):
    for x in range(w):
      if is_checker(pixels[x, y]):
        pixels[x, y] = (0, 0, 0, 0)
  return img


def trim_sprite(img: Image.Image, pad: int = 6) -> Image.Image:
  pixels = img.load()
  w, h = img.size
  left, right, top, bottom = w, 0, h, 0
  for y in range(h):
    for x in range(w):
      if pixels[x, y][3] > 20:
        left = min(left, x)
        right = max(right, x)
        top = min(top, y)
        bottom = max(bottom, y)
  if right < left:
    return img
  return img.crop(
    (max(0, left - pad), max(0, top - pad), min(w, right + pad + 1), min(h, bottom + pad + 1))
  )


def save_sprite(img: Image.Image, name: str) -> None:
  SPRITES.mkdir(parents=True, exist_ok=True)
  out = trim_sprite(make_transparent(img))
  out.save(SPRITES / name)


def slice_sheet1(path: Path) -> None:
  img = Image.open(path)
  row_h = img.height // 2

  top_cols = 4
  top_w = img.width // top_cols
  names_top = ["idle_1.png", "happy_sparkle.png", "happy_closed.png", "status_cloud.png"]
  for c, name in enumerate(names_top):
    cell = img.crop((c * top_w, 0, (c + 1) * top_w, row_h))
    save_sprite(cell, name)

  bot_cols = 3
  bot_w = img.width // bot_cols
  names_bot = ["idle_2.png", "pet_boop.png", "awww_beep.png"]
  for c, name in enumerate(names_bot):
    cell = img.crop((c * bot_w, row_h, (c + 1) * bot_w, img.height))
    save_sprite(cell, name)


def slice_sheet2(path: Path) -> None:
  img = Image.open(path)
  cols, rows = 4, 2
  cw, ch = img.width // cols, img.height // rows
  names = [
    "morning.png",
    "cheer.png",
    "lunch_thought.png",
    "active.png",
    "vacation.png",
    "offwork.png",
    "study.png",
    "sleep.png",
  ]
  idx = 0
  for r in range(rows):
    for c in range(cols):
      cell = img.crop((c * cw, r * ch, (c + 1) * cw, (r + 1) * ch))
      save_sprite(cell, names[idx])
      idx += 1


def main() -> None:
  if not SHEET1.exists() or not SHEET2.exists():
    raise SystemExit(f"Thiếu sprite sheet trong {ASSETS}")

  slice_sheet1(SHEET1)
  slice_sheet2(SHEET2)
  print(f"Đã cắt sprite vào {SPRITES}")


if __name__ == "__main__":
  main()
