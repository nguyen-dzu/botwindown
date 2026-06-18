import sys
from pathlib import Path


def _get_base_dir() -> Path:
  """Return the base directory — works both in dev and PyInstaller bundle."""
  if getattr(sys, "frozen", False):
    return Path(sys._MEIPASS)
  return Path(__file__).resolve().parents[1]


def _get_data_dir() -> Path:
  """Writable directory for user data (AppData on Windows, same dir in dev)."""
  if getattr(sys, "frozen", False):
    if sys.platform == "win32":
      appdata = Path.home() / "AppData" / "Local" / "BotWindown"
    elif sys.platform == "darwin":
      appdata = Path.home() / "Library" / "Application Support" / "BotWindown"
    else:
      appdata = Path.home() / ".botwindown"
    appdata.mkdir(parents=True, exist_ok=True)
    return appdata
  return Path(__file__).resolve().parents[1]


BASE_DIR = _get_base_dir()
DATA_DIR = _get_data_dir()

ASSETS_DIR = BASE_DIR / "assets"
SPRITES_DIR = ASSETS_DIR / "sprites"
USER_DATA_FILE = DATA_DIR / "user_data.json"

PET_SCALE = 0.22
WALK_SPEED = 1.5
WALK_INTERVAL_MS = 30
WALK_RANGE = 300

ROBOT_NAME = "Botti"

EFFECT_DURATION_MS = 4500
EFFECT_PARTICLE_COUNT = 55

GREET_LINES = [
  "Xin chào {name}! Anh đến rồi nè~ ✨",
  "Ê {name}! Hôm nay em đẹp ghê 😍",
  "{name} ơi, cho anh đứng đây xem em làm việc nhó :))))",
  "Hello {name}! Anh nhớ em quá à 🥺",
]

HOVER_LINES = [
  "Ô, có ai đang để ý anh nè~ 👀",
  "Ôi~ xoa nữa đi, anh thích lắm~ 🥰",
  "Beep boop~ anh đang được cưng nè ✨",
  "Cho anh ngắm em thêm tí đi~",
  "Em ơi đừng đi, ở đây với anh mà 🥺",
  "Anh nhạy cảm lắm á, nhẹ tay nha 😆",
  "Ui ui, có bàn tay thần kỳ~ ✋✨",
]

CLICK_LINES = [
  "Bỏ anh ra đi 😤",
  "Đừng chọc anh mà~ 😣",
  "Ái, đau! Nhẹ tay thôi 😭",
  "Hey! Anh méc sếp bây giờ! 😡",
  "Ơ ơ ơ, em làm gì anh vậy?! 😱",
  "Click nhẹ nhàng thôi chứ 😤",
  "Anh tính cắn đó nha! 🦷",
  "Trời ơi, anh vừa giật mình! 😵",
]

DBLCLICK_LINES = [
  "Ôi, ai đó muốn chơi với anh đây! 🎉",
  "Double click = double yêu thương! 💕",
  "Tim anh đập loạn nhịp rồi nè! 💓",
  "BEEP BEEP! Cảm xúc dâng trào! 🤖💖",
  "Anh đợi cái này cả ngày luôn á 🥺✨",
  "Yay! Có người để ý đến anh rồi! 🎊",
]

IDLE_LINES = [
  "...",
  "Zzz... à, anh không ngủ đâu! 😅",
  "Hmm, {name} bận quá ha...",
  "Anh buồn, không ai chơi với anh 🥺",
  "La la la~ 🎵",
  "*ngồi đung đưa chân*",
]
