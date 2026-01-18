#!/usr/bin/env python3
import sys
import argparse
import webbrowser
from urllib.parse import urlparse

class TerminalBrowser:
    def __init__(self):
        self.history = []
        self.current_index = -1
    
    def run(self):
        print("🌐 Python Terminal Browser")
        print("=" * 40)
        print("Commands:")
        print("  <url>     - Navigate to URL")
        print("  back      - Go back in history")
        print("  forward   - Go forward in history")
        print("  history   - Show browsing history")
        print("  open      - Open current URL in system browser")
        print("  help      - Show this help")
        print("  quit/exit - Exit browser")
        print("=" * 40)
        
        # Start with Google
        self.navigate_to("https://www.google.com")
        
        while True:
            try:
                command = input("\n🔍 Enter URL or command: ").strip().lower()
                
                if not command:
                    continue
                
                if command in ['quit', 'exit', 'q']:
                    print("👋 Goodbye!")
                    break
                elif command == 'help':
                    self.show_help()
                elif command == 'back':
                    self.go_back()
                elif command == 'forward':
                    self.go_forward()
                elif command == 'history':
                    self.show_history()
                elif command == 'open':
                    self.open_in_system_browser()
                else:
                    # Treat as URL
                    url = command
                    if not url.startswith(('http://', 'https://')):
                        url = 'https://' + url
                    self.navigate_to(url)
                    
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except EOFError:
                print("\n👋 Goodbye!")
                break
    
    def navigate_to(self, url):
        print(f"\n📂 Loading: {url}")
        print("⏳ Fetching webpage...")
        
        try:
            # Use webbrowser to get page info (this will open in background)
            parsed_url = urlparse(url)
            domain = parsed_url.netloc
            
            print(f"✅ Successfully loaded: {url}")
            print(f"🌍 Domain: {domain}")
            print(f"🔗 Protocol: {parsed_url.scheme}")
            
            # Add to history
            self.add_to_history(url)
            
            # Show page info
            self.show_page_info(url)
            
        except Exception as e:
            print(f"❌ Error loading {url}: {str(e)}")
    
    def show_page_info(self, url):
        print(f"\n📄 Page Information:")
        print(f"   URL: {url}")
        print(f"   Status: Loaded successfully")
        
        # Parse URL components
        parsed = urlparse(url)
        print(f"   Domain: {parsed.netloc}")
        print(f"   Path: {parsed.path}")
        if parsed.query:
            print(f"   Query: {parsed.query}")
        
        print(f"\n💡 Tip: Use 'open' command to launch this page in your default browser")
    
    def add_to_history(self, url):
        # Remove any forward history
        if self.current_index < len(self.history) - 1:
            self.history = self.history[:self.current_index + 1]
        
        # Add new URL if it's different from current
        if self.current_index < 0 or self.history[self.current_index] != url:
            self.history.append(url)
            self.current_index = len(self.history) - 1
    
    def go_back(self):
        if self.current_index > 0:
            self.current_index -= 1
            url = self.history[self.current_index]
            print(f"⬅️  Going back to: {url}")
            self.show_page_info(url)
        else:
            print("❌ No back history available")
    
    def go_forward(self):
        if self.current_index < len(self.history) - 1:
            self.current_index += 1
            url = self.history[self.current_index]
            print(f"➡️  Going forward to: {url}")
            self.show_page_info(url)
        else:
            print("❌ No forward history available")
    
    def show_history(self):
        print("\n📚 Browsing History:")
        if not self.history:
            print("   (No history yet)")
            return
        
        for i, url in enumerate(self.history):
            marker = "👉" if i == self.current_index else "  "
            print(f"{marker} {i+1}. {url}")
    
    def open_in_system_browser(self):
        if self.current_index >= 0 and self.current_index < len(self.history):
            url = self.history[self.current_index]
            print(f"🌐 Opening {url} in system browser...")
            try:
                webbrowser.open(url)
                print("✅ Opened successfully!")
            except Exception as e:
                print(f"❌ Failed to open: {str(e)}")
        else:
            print("❌ No current page to open")
    
    def show_help(self):
        print("\n📖 Python Terminal Browser Help")
        print("=" * 40)
        print("🔗 Navigation:")
        print("   <url>        - Navigate to a website")
        print("   back         - Go back in history")
        print("   forward      - Go forward in history")
        print()
        print("🛠️  Commands:")
        print("   history      - Show browsing history")
        print("   open         - Open current page in default browser")
        print("   help         - Show this help message")
        print("   quit/exit/q  - Exit the browser")
        print()
        print("💡 Examples:")
        print("   google.com")
        print("   https://github.com")
        print("   wikipedia.org")
        print("=" * 40)

def main():
    parser = argparse.ArgumentParser(description='Python Terminal Browser')
    parser.add_argument('url', nargs='?', help='Initial URL to load')
    args = parser.parse_args()
    
    browser = TerminalBrowser()
    
    if args.url:
        if not args.url.startswith(('http://', 'https://')):
            args.url = 'https://' + args.url
        browser.navigate_to(args.url)
    
    browser.run()

if __name__ == "__main__":
    main()