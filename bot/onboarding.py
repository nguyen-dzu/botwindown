import json

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont, QPixmap
from PySide6.QtWidgets import (
  QDialog,
  QHBoxLayout,
  QLabel,
  QLineEdit,
  QPushButton,
  QVBoxLayout,
)

from bot.constants import SPRITES_DIR, USER_DATA_FILE


def load_user_name() -> str | None:
  if USER_DATA_FILE.exists():
    try:
      data = json.loads(USER_DATA_FILE.read_text())
      return data.get("name")
    except Exception:
      pass
  return None


def save_user_name(name: str) -> None:
  USER_DATA_FILE.write_text(json.dumps({"name": name}, ensure_ascii=False))


class OnboardingDialog(QDialog):
  name_submitted = Signal(str)

  def __init__(self, parent=None):
    super().__init__(parent)
    self.setWindowTitle("Chào mừng!")
    self.setFixedSize(400, 320)
    self.setWindowFlags(Qt.WindowStaysOnTopHint | Qt.Dialog)
    self.setStyleSheet(
      """
      QDialog {
        background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
          stop:0 #E8F4FC, stop:1 #D0ECFA);
        border-radius: 16px;
      }
      QLabel { color: #1A3D55; }
      QLineEdit {
        background: white;
        border: 2px solid #7EC8E3;
        border-radius: 16px;
        padding: 10px 16px;
        font-size: 15px;
        color: #1A3D55;
      }
      QLineEdit:focus { border-color: #3D8BB8; }
      QPushButton {
        background: #5BA8D0;
        color: white;
        border: none;
        border-radius: 16px;
        padding: 10px 32px;
        font-weight: bold;
        font-size: 14px;
      }
      QPushButton:hover { background: #3D8BB8; }
      QPushButton:disabled { background: #B8DFF0; }
      """
    )

    layout = QVBoxLayout(self)
    layout.setContentsMargins(32, 24, 32, 24)
    layout.setSpacing(16)

    robot_label = QLabel()
    robot_label.setAlignment(Qt.AlignCenter)
    robot_path = SPRITES_DIR / "idle.png"
    if robot_path.exists():
      pix = QPixmap(str(robot_path)).scaledToHeight(100, Qt.SmoothTransformation)
      robot_label.setPixmap(pix)
    layout.addWidget(robot_label)

    title = QLabel("Xin chào! Anh là Botti 🤖")
    title_font = QFont("Arial", 18)
    title_font.setBold(True)
    title.setFont(title_font)
    title.setAlignment(Qt.AlignCenter)
    layout.addWidget(title)

    subtitle = QLabel("Cho anh biết tên em đi~")
    subtitle.setFont(QFont("Arial", 13))
    subtitle.setAlignment(Qt.AlignCenter)
    layout.addWidget(subtitle)

    self._input = QLineEdit()
    self._input.setPlaceholderText("Nhập tên của bạn...")
    self._input.setMaxLength(30)
    self._input.returnPressed.connect(self._submit)
    layout.addWidget(self._input)

    self._btn = QPushButton("Let's go! 🚀")
    self._btn.clicked.connect(self._submit)
    layout.addWidget(self._btn, alignment=Qt.AlignCenter)

    self._input.textChanged.connect(
      lambda t: self._btn.setEnabled(bool(t.strip()))
    )
    self._btn.setEnabled(False)

  def _submit(self) -> None:
    name = self._input.text().strip()
    if not name:
      return
    save_user_name(name)
    self.name_submitted.emit(name)
    self.accept()
