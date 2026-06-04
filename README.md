# Minecraft Notepad 📖

A Minecraft-themed notepad application for Linux.

## Features

- Minecraft-style book UI
- Multiple pages for notes
- Minecraft font support
- ESC key to close

## Requirements

- Python 3.8+
- PyQt6
- Pillow

## Installation

### Building the Executable

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Build the app:**
```bash
chmod +x build.sh
./build.sh
```

The executable will be created at `dist/MinecraftNotepad`

### Installing System-wide

```bash
sudo pip install .
minecraft-notepad
```

### Running from Source

```bash
python main.py
```

## Usage

1. Run the executable: `./MinecraftNotepad`
2. Click anywhere to bring up the text editor
3. Start typing your notes!
4. Use arrow buttons to navigate between pages
5. Press ESC to close the app

## Files

- `main.py` - Main application code
- `assets/` - Book image, icons, and fonts
- `spec` - PyInstaller spec file
- `build.sh` - Build script
- `requirements.txt` - Python dependencies

## License

MIT License
