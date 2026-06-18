# BotWindown — Desktop Pet Robot 🤖

Chú robot pixel art đáng yêu sống trên màn hình máy tính của bạn.

## Tính năng

- Robot đi qua đi lại ở góc màn hình
- Hover chuột → robot vui vẻ, hiện bubble hội thoại
- Click → robot phản ứng hài hước
- Double-click → robot sung sướng
- Hiệu ứng trái tim / tuyết rơi khi khởi động
- Nhập tên lần đầu, robot sẽ gọi tên bạn

## Chạy trên macOS (dev)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Build .exe cho Windows

### Yêu cầu
- Windows 10/11
- Python 3.10+
- (Tùy chọn) [Inno Setup](https://jrsoftware.org/isinfo.php) để tạo installer

### Bước 1: Build exe

```bat
build_windows.bat
```

Hoặc thủ công:

```bat
python -m venv .venv
.venv\Scripts\activate
pip install PySide6 pyinstaller
pyinstaller --clean --noconfirm botwindown.spec
```

Output: `dist\BotWindown\BotWindown.exe`

### Bước 2: Tạo installer (tùy chọn)

1. Cài [Inno Setup](https://jrsoftware.org/isdl.php)
2. Mở `installer.iss` trong Inno Setup
3. Compile → ra file `installer_output\BotWindown_Setup.exe`

## Cấu trúc

```
├── main.py              # Entry point
├── bot/
│   ├── constants.py     # Config, dialogues
│   ├── pet_window.py    # Robot window + interactions
│   ├── effects_window.py# Hiệu ứng khởi động
│   ├── onboarding.py    # Dialog nhập tên
│   └── sprite_loader.py # Load & cache sprites
├── assets/sprites/      # Sprite PNG files
├── botwindown.spec      # PyInstaller spec
├── build_windows.bat    # Build script
└── installer.iss        # Inno Setup installer script
```
