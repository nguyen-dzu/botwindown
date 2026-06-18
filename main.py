import sys

from PySide6.QtCore import QTimer, Qt
from PySide6.QtGui import QAction, QIcon
from PySide6.QtWidgets import QApplication, QMenu, QSystemTrayIcon

from bot.constants import EFFECT_DURATION_MS, ROBOT_NAME
from bot.effects_window import EffectsWindow
from bot.onboarding import OnboardingDialog, load_user_name
from bot.pet_window import PetWindow
from bot.sprite_loader import SpriteLoader


class BotWindownApp:
  def __init__(self, user_name: str):
    self._user_name = user_name
    self._sprites = SpriteLoader()
    self._pet = PetWindow(user_name=user_name)
    self._effects = EffectsWindow()
    self._tray = QSystemTrayIcon(QIcon(self._sprites.tray_icon()))

    self._setup_tray()

  def _setup_tray(self) -> None:
    menu = QMenu()
    show_pet = QAction(f"Hiện {ROBOT_NAME}", self._pet)
    show_pet.triggered.connect(self._show_pet)
    menu.addAction(show_pet)

    effects_action = QAction("✨ Hiệu ứng lại", self._pet)
    effects_action.triggered.connect(self._play_effects)
    menu.addAction(effects_action)

    menu.addSeparator()

    quit_action = QAction("Thoát", self._pet)
    quit_action.triggered.connect(QApplication.quit)
    menu.addAction(quit_action)

    self._tray.setContextMenu(menu)
    self._tray.setToolTip(f"{ROBOT_NAME} — Desktop Pet Robot")
    self._tray.activated.connect(self._on_tray_activated)
    self._tray.show()

  def _on_tray_activated(self, reason: QSystemTrayIcon.ActivationReason) -> None:
    if reason == QSystemTrayIcon.DoubleClick:
      self._show_pet()

  def _show_pet(self) -> None:
    self._pet.show()
    self._pet.raise_()

  def _play_effects(self) -> None:
    self._effects = EffectsWindow()
    self._effects.show()
    QTimer.singleShot(EFFECT_DURATION_MS + 100, self._show_pet)

  def run(self) -> int:
    self._effects.show()
    QTimer.singleShot(EFFECT_DURATION_MS + 200, self._show_pet)
    return QApplication.instance().exec()


def main() -> int:
  QApplication.setHighDpiScaleFactorRoundingPolicy(
    Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
  )
  app = QApplication(sys.argv)
  app.setQuitOnLastWindowClosed(False)
  app.setApplicationName("BotWindown")

  user_name = load_user_name()
  if not user_name:
    dialog = OnboardingDialog()
    if dialog.exec() == 0:
      return 0
    user_name = load_user_name() or "bạn"

  bot_app = BotWindownApp(user_name=user_name)
  return bot_app.run()


if __name__ == "__main__":
  sys.exit(main())
