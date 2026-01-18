# Python GTK Browser

A lightweight web browser built with Python and GTK3/WebKit2. This project provides a simple, functional browser interface using native GTK widgets.

## Features

- **Navigation Controls**: Back, Forward, Reload, and Home buttons
- **URL Bar**: Enter and navigate to any website
- **WebKit2 Engine**: Modern web rendering engine
- **Cross-platform**: Works on Linux with GTK support
- **Lightweight**: Minimal resource usage compared to full browsers

## Requirements

- Python 3.6+
- GTK3
- PyGObject (Python GTK bindings)
- WebKit2GTK (Web rendering engine)

## Installation

### Option 1: Automated Setup (Recommended)

1. Make the setup script executable:
   ```bash
   chmod +x setup.sh
   ```

2. Run the setup script:
   ```bash
   ./setup.sh
   ```

The script will automatically detect your Linux distribution and install the required dependencies.

### Option 2: Manual Installation

#### Debian/Ubuntu:
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip python3-gi gir1.2-webkit2-4.0
```

#### Arch Linux:
```bash
sudo pacman -S python python-pip python-gobject webkit2gtk
```

#### Fedora:
```bash
sudo dnf install python3 python3-pip python3-gobject webkit2gtk3
```

#### RHEL/CentOS:
```bash
sudo yum install python3 python3-pip python3-gobject webkit2gtk3
```

## Running the Browser

After installation, simply run:
```bash
python3 Browser.py
```

## Usage

1. **Navigation**: Use the Back/Forward buttons to navigate through browsing history
2. **URL Entry**: Type a URL in the address bar and press Enter to navigate
3. **Reload**: Click the Reload button to refresh the current page
4. **Home**: Click the Home button to return to Google

## Project Structure

```
python-browser/
├── Browser.py          # Main browser application
├── setup.sh           # Dependency installation script
└── README.md          # This file
```

## Development

This browser is built using:
- **GTK3**: For the user interface
- **WebKit2**: For web content rendering
- **PyGObject**: For Python-GTK integration

## Troubleshooting

### Common Issues

1. **"Import gi" error**: Ensure PyGObject is installed (`python3-gi` package)
2. **"WebKit2" not found**: Install WebKit2GTK (`gir1.2-webkit2-4.0` or `webkit2gtk`)
3. **Display issues**: Make sure you're running in a graphical environment with X11/Wayland

### Getting Help

If you encounter issues:
1. Check that all dependencies are installed
2. Ensure you're running in a graphical environment
3. Verify the setup script completed successfully

## License

This project is open source. Feel free to contribute, modify, or distribute as needed.