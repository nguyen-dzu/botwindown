from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QTransform

from bot.constants import PET_SCALE, SPRITES_DIR


class SpriteLoader:
  def __init__(self, sprites_dir: Path | None = None):
    self._dir = sprites_dir or SPRITES_DIR
    self._cache: dict[str, QPixmap] = {}

  def get(self, name: str, scale: float = PET_SCALE, flip_x: bool = False) -> QPixmap:
    key = f"{name}:{scale}:{flip_x}"
    if key in self._cache:
      return self._cache[key]

    path = self._dir / name
    if not path.exists():
      raise FileNotFoundError(f"Thiếu sprite: {path}")

    pixmap = QPixmap(str(path))
    if scale != 1.0:
      w = max(1, int(pixmap.width() * scale))
      h = max(1, int(pixmap.height() * scale))
      pixmap = pixmap.scaled(w, h, Qt.KeepAspectRatio, Qt.SmoothTransformation)

    if flip_x:
      pixmap = pixmap.transformed(QTransform().scale(-1, 1), Qt.SmoothTransformation)

    self._cache[key] = pixmap
    return pixmap

  def walk_frames(self, flip_x: bool = False) -> list[QPixmap]:
    return [
      self.get("walk_1.png", flip_x=flip_x),
      self.get("walk_2.png", flip_x=flip_x),
      self.get("walk_3.png", flip_x=flip_x),
    ]

  def happy_sprite(self, flip_x: bool = False) -> QPixmap:
    return self.get("happy_sparkle.png", flip_x=flip_x)

  def pet_sprite(self, flip_x: bool = False) -> QPixmap:
    return self.get("pet_boop.png", flip_x=flip_x)

  def sleep_sprite(self, flip_x: bool = False) -> QPixmap:
    return self.get("sleep.png", flip_x=flip_x)

  def tray_icon(self) -> QPixmap:
    return self.get("walk_1.png", scale=0.35)
