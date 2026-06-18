import math
import random

from PySide6.QtCore import QPointF, QTimer, Qt
from PySide6.QtGui import QColor, QFont, QMouseEvent, QPainter, QPaintEvent, QPen
from PySide6.QtWidgets import QApplication, QWidget

from bot.constants import EFFECT_DURATION_MS, EFFECT_PARTICLE_COUNT


class _Particle:
  __slots__ = ("x", "y", "speed", "size", "swing", "phase", "kind", "rotation")

  def __init__(self, w: int, h: int, kind: str):
    self.kind = kind
    self.x = random.uniform(0, w)
    self.y = random.uniform(-h, 0)
    self.speed = random.uniform(1.2, 3.5)
    self.size = random.uniform(10, 22)
    self.swing = random.uniform(0.4, 1.2)
    self.phase = random.uniform(0, math.tau)
    self.rotation = random.uniform(0, 360)


class EffectsWindow(QWidget):
  def __init__(self):
    super().__init__()
    self._particles: list[_Particle] = []
    self._elapsed = 0
    self._kind = random.choice(["hearts", "snow"])

    self.setAttribute(Qt.WA_TranslucentBackground)
    self.setWindowFlags(
      Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
    )
    self.setCursor(Qt.ArrowCursor)

    screen = QApplication.primaryScreen().geometry()
    self.setGeometry(screen)

    self._init_particles()
    self._timer = QTimer(self)
    self._timer.timeout.connect(self._tick)
    self._timer.start(16)

  def _init_particles(self) -> None:
    w, h = self.width(), self.height()
    self._particles = [_Particle(w, h, self._kind) for _ in range(EFFECT_PARTICLE_COUNT)]

  def _tick(self) -> None:
    self._elapsed += 16
    w, h = self.width(), self.height()

    for p in self._particles:
      p.y += p.speed
      p.x += math.sin(self._elapsed / 400 + p.phase) * p.swing
      p.rotation += 1.5
      if p.y > h + 30:
        p.y = random.uniform(-60, -10)
        p.x = random.uniform(0, w)

    self.update()

    if self._elapsed >= EFFECT_DURATION_MS:
      self._timer.stop()
      self.close()

  def paintEvent(self, _event: QPaintEvent) -> None:
    painter = QPainter(self)
    painter.setRenderHint(QPainter.Antialiasing)

    for p in self._particles:
      painter.save()
      painter.translate(p.x, p.y)
      painter.rotate(p.rotation)
      if p.kind == "hearts":
        self._draw_heart(painter, p.size)
      else:
        self._draw_snowflake(painter, p.size)
      painter.restore()

    if self._elapsed < 1200:
      alpha = int(255 * min(1.0, self._elapsed / 1200))
      painter.setPen(QColor(255, 105, 180, alpha))
      font = QFont("Arial", 22, QFont.Bold)
      painter.setFont(font)
      painter.drawText(self.rect(), Qt.AlignHCenter | Qt.AlignTop, "✨ Botti đến rồi! ✨")

  @staticmethod
  def _draw_heart(painter: QPainter, size: float) -> None:
    painter.setPen(Qt.NoPen)
    painter.setBrush(QColor(255, 105, 180, 210))
    s = size / 20
    painter.scale(s, s)
    painter.drawEllipse(QPointF(-5, -3), 6, 6)
    painter.drawEllipse(QPointF(5, -3), 6, 6)
    path_points = [QPointF(-11, 0), QPointF(0, 14), QPointF(11, 0)]
    painter.drawPolygon(path_points)

  @staticmethod
  def _draw_snowflake(painter: QPainter, size: float) -> None:
    painter.setPen(QPen(QColor(220, 240, 255, 220), 2))
    r = size / 2
    for angle in range(0, 360, 60):
      rad = math.radians(angle)
      painter.drawLine(
        QPointF(0, 0),
        QPointF(math.cos(rad) * r, math.sin(rad) * r),
      )

  def mousePressEvent(self, event: QMouseEvent) -> None:
    event.accept()
