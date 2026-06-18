import random
from enum import Enum, auto

from PySide6.QtCore import QEvent, QPoint, QRectF, Qt, QTimer, Signal
from PySide6.QtGui import (
  QColor,
  QEnterEvent,
  QFont,
  QMouseEvent,
  QPainter,
  QPainterPath,
  QPaintEvent,
  QPen,
)
from PySide6.QtWidgets import QApplication, QMenu, QWidget

from bot.constants import (
  CLICK_LINES,
  DBLCLICK_LINES,
  GREET_LINES,
  HOVER_LINES,
  IDLE_LINES,
  WALK_INTERVAL_MS,
  WALK_RANGE,
  WALK_SPEED,
)
from bot.sprite_loader import SpriteLoader


class InteractionState(Enum):
  WALK = auto()
  HOVER = auto()
  CLICK = auto()
  DBLCLICK = auto()


class PetWindow(QWidget):
  open_chat_requested = Signal()
  pet_clicked = Signal()

  def __init__(self, user_name: str = "bạn"):
    super().__init__()
    self._user_name = user_name
    self._sprites = SpriteLoader()
    self._direction = 1
    self._frame_idx = 0
    self._frame_tick = 0
    self._drag_offset = QPoint()
    self._dragging = False
    self._interaction = InteractionState.WALK
    self._hover_frame = 0
    self._hover_tick = 0
    self._reaction_timer: QTimer | None = None
    self._bubble_text = ""
    self._idle_counter = 0

    frames = self._sprites.walk_frames()
    all_sprites = frames + [
      self._sprites.get("idle.png"),
      self._sprites.get("hover_1.png"),
      self._sprites.get("hover_2.png"),
      self._sprites.get("click.png"),
      self._sprites.get("dblclick.png"),
    ]
    self._sprite_h = max(s.height() for s in all_sprites)
    self._sprite_w = max(s.width() for s in all_sprites)
    self._bubble_h = 52

    self._win_w = WALK_RANGE + self._sprite_w + 40
    self._win_h = self._bubble_h + 14 + self._sprite_h

    self._local_x = 20.0

    self._setup_window()
    self._setup_timers()
    self.setMouseTracking(True)
    self.setAttribute(Qt.WA_Hover, True)

    self._show_bubble(self._pick(GREET_LINES), 4000)

  def _pick(self, lines: list[str]) -> str:
    return random.choice(lines).format(name=self._user_name)

  def _setup_window(self) -> None:
    self.setFixedSize(self._win_w, self._win_h)
    self.setAttribute(Qt.WA_TranslucentBackground)
    self.setWindowFlags(
      Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
    )
    self.setCursor(Qt.OpenHandCursor)

    screen = QApplication.primaryScreen().availableGeometry()
    self.move(
      screen.width() - self._win_w - 20,
      screen.height() - self._win_h - 10,
    )

  def _setup_timers(self) -> None:
    self._walk_timer = QTimer(self)
    self._walk_timer.timeout.connect(self._on_walk_tick)
    self._walk_timer.start(WALK_INTERVAL_MS)

    self._idle_timer = QTimer(self)
    self._idle_timer.timeout.connect(self._on_idle_talk)
    self._idle_timer.start(15_000)

  def _show_bubble(self, text: str, duration_ms: int = 3000) -> None:
    self._bubble_text = text
    self.update()
    QTimer.singleShot(duration_ms, self._fade_bubble)

  def _fade_bubble(self) -> None:
    self._bubble_text = ""
    self.update()

  def _on_idle_talk(self) -> None:
    if self._interaction == InteractionState.WALK and not self._bubble_text:
      self._idle_counter += 1
      if self._idle_counter >= 2:
        self._show_bubble(self._pick(IDLE_LINES), 4000)
        self._idle_counter = 0

  def _current_sprite(self):
    flip = self._direction < 0

    if self._interaction == InteractionState.DBLCLICK:
      return self._sprites.get("dblclick.png", flip_x=flip)
    if self._interaction == InteractionState.CLICK:
      return self._sprites.get("click.png", flip_x=flip)
    if self._interaction == InteractionState.HOVER:
      hover_frames = [
        self._sprites.get("hover_1.png", flip_x=flip),
        self._sprites.get("hover_2.png", flip_x=flip),
      ]
      return hover_frames[self._hover_frame % len(hover_frames)]

    frames = self._sprites.walk_frames(flip_x=flip)
    return frames[self._frame_idx % len(frames)]

  def _on_walk_tick(self) -> None:
    if self._interaction == InteractionState.HOVER:
      self._hover_tick += 1
      if self._hover_tick >= 12:
        self._hover_tick = 0
        self._hover_frame += 1
      self.update()
      return

    if self._interaction != InteractionState.WALK:
      self.update()
      return

    if self._dragging:
      return

    self._local_x += WALK_SPEED * self._direction

    walk_left = 20.0
    walk_right = 20.0 + WALK_RANGE

    if self._local_x <= walk_left:
      self._local_x = walk_left
      self._direction = 1
    elif self._local_x >= walk_right:
      self._local_x = walk_right
      self._direction = -1

    self._frame_tick += 1
    if self._frame_tick >= 10:
      self._frame_tick = 0
      self._frame_idx += 1

    self.update()

  def _set_reaction(self, state: InteractionState, duration_ms: int = 0) -> None:
    if self._reaction_timer:
      self._reaction_timer.stop()
    self._interaction = state
    self._idle_counter = 0
    self.update()
    if duration_ms > 0:
      self._reaction_timer = QTimer(self)
      self._reaction_timer.setSingleShot(True)
      self._reaction_timer.timeout.connect(self._end_reaction)
      self._reaction_timer.start(duration_ms)

  def _end_reaction(self) -> None:
    if self._interaction in (InteractionState.CLICK, InteractionState.DBLCLICK):
      self._interaction = InteractionState.WALK
      self.update()

  def paintEvent(self, _event: QPaintEvent) -> None:
    painter = QPainter(self)
    painter.setRenderHint(QPainter.Antialiasing)
    painter.setRenderHint(QPainter.SmoothPixmapTransform)

    sprite = self._current_sprite()
    rx = int(self._local_x)
    ry = self._bubble_h + 14
    draw_x = rx + (self._sprite_w - sprite.width()) // 2
    draw_y = ry + (self._sprite_h - sprite.height())

    if self._bubble_text:
      bubble_cx = rx + self._sprite_w // 2
      self._paint_bubble(painter, bubble_cx, ry)

    painter.drawPixmap(draw_x, draw_y, sprite)

  def _paint_bubble(self, painter: QPainter, cx: int, top: int) -> None:
    font = QFont("Arial", 10)
    font.setBold(True)
    painter.setFont(font)
    fm = painter.fontMetrics()
    text_w = fm.horizontalAdvance(self._bubble_text) + 28
    text_w = max(text_w, 120)
    text_w = min(text_w, self._win_w - 16)
    bh = self._bubble_h

    bx = max(4, cx - text_w // 2)
    if bx + text_w > self._win_w - 4:
      bx = self._win_w - text_w - 4
    by = top - bh - 12

    path = QPainterPath()
    path.addRoundedRect(QRectF(bx, by, text_w, bh), 14, 14)

    tail_cx = min(max(cx, bx + 12), bx + text_w - 12)
    path.moveTo(tail_cx - 6, by + bh)
    path.lineTo(tail_cx, by + bh + 10)
    path.lineTo(tail_cx + 6, by + bh)

    painter.setPen(QPen(QColor(200, 220, 240), 2))
    painter.setBrush(QColor(255, 255, 255, 240))
    painter.drawPath(path)

    text_rect = QRectF(bx + 10, by + 4, text_w - 20, bh - 8)
    painter.setPen(QColor("#2A4A66"))
    painter.drawText(text_rect, Qt.TextWordWrap | Qt.AlignCenter, self._bubble_text)

  def enterEvent(self, event: QEnterEvent) -> None:
    if self._interaction == InteractionState.WALK:
      self._interaction = InteractionState.HOVER
      self._hover_frame = 0
      self._hover_tick = 0
      self._show_bubble(self._pick(HOVER_LINES), 3000)
      self.update()

  def leaveEvent(self, event: QEvent) -> None:
    if self._interaction == InteractionState.HOVER:
      self._interaction = InteractionState.WALK
      self._fade_bubble()
      self.update()

  def _show_context_menu(self, pos) -> None:
    menu = QMenu(self)
    menu.setStyleSheet(
      "QMenu { background: white; border: 1px solid #B8DFF0; border-radius: 8px; padding: 4px; }"
      "QMenu::item { padding: 8px 24px; }"
      "QMenu::item:selected { background: #E8F4FC; }"
    )
    menu.addSeparator()
    menu.addAction("👋 Tạm biệt", QApplication.quit)
    menu.exec(self.mapToGlobal(pos))

  def mousePressEvent(self, event: QMouseEvent) -> None:
    if event.button() == Qt.LeftButton:
      self._dragging = True
      self._drag_offset = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
      self.setCursor(Qt.ClosedHandCursor)
      self._set_reaction(InteractionState.CLICK, 2000)
      self._show_bubble(self._pick(CLICK_LINES), 2000)
      self.pet_clicked.emit()
    elif event.button() == Qt.RightButton:
      self._show_context_menu(event.pos())

  def mouseMoveEvent(self, event: QMouseEvent) -> None:
    if self._dragging:
      new_pos = event.globalPosition().toPoint() - self._drag_offset
      self.move(new_pos)

  def mouseReleaseEvent(self, event: QMouseEvent) -> None:
    if event.button() == Qt.LeftButton:
      self._dragging = False
      self.setCursor(Qt.OpenHandCursor)

  def mouseDoubleClickEvent(self, event: QMouseEvent) -> None:
    if event.button() == Qt.LeftButton:
      self._set_reaction(InteractionState.DBLCLICK, 2500)
      self._show_bubble(self._pick(DBLCLICK_LINES), 2500)

  def set_state(self, _state) -> None:
    pass

  def wake_up(self) -> None:
    pass

  def trigger_happy(self, duration_ms: int = 1800) -> None:
    self._set_reaction(InteractionState.DBLCLICK, duration_ms)
