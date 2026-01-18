# Python Terminal Browser

A lightweight terminal-based web browser built with pure Python. This project provides a simple, command-line interface for web navigation without requiring complex GUI dependencies.

## Features

- **Terminal Interface**: Works in any terminal environment
- **URL Navigation**: Browse any website by entering URLs
- **History Management**: Back/forward navigation through browsing history
- **System Integration**: Open pages in your default system browser
- **Minimal Dependencies**: Only requires standard Python libraries + requests
- **Cross-Platform**: Works on Linux, macOS, and Windows
- **Zero GUI Dependencies**: No X11, GTK, Qt, or other GUI frameworks needed

## Requirements

- Python 3.6+
- requests library (for enhanced web functionality)
- beautifulsoup4 (for HTML parsing)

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

3. Run the browser:
   ```bash
   source venv/bin/activate
   python3 Browser.py
   ```

### Option 2: Manual Installation

1. Create virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install requests beautifulsoup4
   ```

3. Run the browser:
   ```bash
   python3 Browser.py
   ```

### Option 3: System-wide Installation

```bash
pip install requests beautifulsoup4
python3 Browser.py
```

## Usage

### Basic Navigation

```bash
# Start the browser (loads Google by default)
python3 Browser.py

# Start with a specific URL
python3 Browser.py github.com
python3 Browser.py https://wikipedia.org
```

### Commands

Once the browser is running, you can use these commands:

- **`<url>`** - Navigate to a website (e.g., `google.com`, `github.com`)
- **`back`** - Go back in browsing history
- **`forward`** - Go forward in browsing history  
- **`history`** - Show complete browsing history
- **`open`** - Open current page in default system browser
- **`help`** - Show help message
- **`quit/exit/q`** - Exit the browser

### Example Session

```
🌐 Python Terminal Browser
========================================
Commands:
  <url>     - Navigate to URL
  back      - Go back in history
  forward   - Go forward in history
  history   - Show browsing history
  open      - Open current URL in system browser
  help      - Show this help
  quit/exit - Exit browser
========================================

📂 Loading: https://www.google.com
⏳ Fetching webpage...
✅ Successfully loaded: https://www.google.com

🔍 Enter URL or command: github.com
📂 Loading: https://github.com
⏳ Fetching webpage...
✅ Successfully loaded: https://github.com

🔍 Enter URL or command: history
📚 Browsing History:
  👉 1. https://www.google.com
    2. https://github.com

🔍 Enter URL or command: back
⬅️  Going back to: https://www.google.com

🔍 Enter URL or command: open
🌐 Opening https://www.google.com in system browser...
✅ Opened successfully!

🔍 Enter URL or command: quit
👋 Goodbye!
```

## Project Structure

```
python-browser/
├── Browser.py          # Main terminal browser application
├── setup.sh           # Setup and installation script
├── venv/              # Python virtual environment (created by setup)
└── README.md          # This file
```

## Architecture

This browser is designed to work in environments where GUI frameworks are unavailable:

- **Pure Python**: Uses only standard library and minimal external dependencies
- **Terminal Interface**: Works over SSH, in containers, and headless environments
- **System Integration**: Leverages system default browser for full web rendering
- **Lightweight**: Minimal memory and CPU footprint

## Troubleshooting

### Common Issues

1. **"Python 3 not found"**: Install Python 3 using your system package manager
2. **"ModuleNotFoundError"**: Ensure you're in the virtual environment (`source venv/bin/activate`)
3. **"Permission denied"**: Make setup script executable (`chmod +x setup.sh`)
4. **Network issues**: Check your internet connection and firewall settings

### Getting Help

- Use the `help` command within the browser
- Check the setup script output for installation errors
- Verify Python 3.6+ is installed

## Development

This browser is built using:
- **Standard Python**: sys, argparse, webbrowser, urllib.parse
- **requests**: For enhanced HTTP functionality
- **beautifulsoup4**: For HTML parsing and content extraction

## Contributing

Feel free to:
- Report issues
- Suggest features
- Submit pull requests
- Improve documentation

## License

This project is open source. Feel free to contribute, modify, or distribute as needed.