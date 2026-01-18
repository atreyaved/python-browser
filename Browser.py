#!/usr/bin/env python3
import gi
gi.require_version('Gtk', '3.0')
gi.require_version('WebKit2', '4.0')
from gi.repository import Gtk, WebKit2, Gdk

class BrowserWindow(Gtk.Window):
    def __init__(self):
        super().__init__(title="Python Browser")
        self.set_default_size(1024, 768)
        self.set_position(Gtk.WindowPosition.CENTER)
        
        # Create main container
        main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        self.add(main_box)
        
        # Create toolbar
        toolbar = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=5)
        toolbar.set_margin_top(5)
        toolbar.set_margin_bottom(5)
        toolbar.set_margin_left(5)
        toolbar.set_margin_right(5)
        main_box.pack_start(toolbar, False, False, 0)
        
        # Back button
        self.back_btn = Gtk.Button(label="← Back")
        self.back_btn.connect("clicked", self.go_back)
        self.back_btn.set_sensitive(False)
        toolbar.pack_start(self.back_btn, False, False, 0)
        
        # Forward button
        self.forward_btn = Gtk.Button(label="Forward →")
        self.forward_btn.connect("clicked", self.go_forward)
        self.forward_btn.set_sensitive(False)
        toolbar.pack_start(self.forward_btn, False, False, 0)
        
        # Reload button
        self.reload_btn = Gtk.Button(label="↻ Reload")
        self.reload_btn.connect("clicked", self.reload_page)
        toolbar.pack_start(self.reload_btn, False, False, 0)
        
        # Home button
        self.home_btn = Gtk.Button(label="⌂ Home")
        self.home_btn.connect("clicked", self.go_home)
        toolbar.pack_start(self.home_btn, False, False, 0)
        
        # URL entry
        self.url_entry = Gtk.Entry()
        self.url_entry.set_placeholder_text("Enter URL...")
        self.url_entry.connect("activate", self.navigate_to_url)
        toolbar.pack_start(self.url_entry, True, True, 5)
        
        # Create webview
        self.webview = WebKit2.WebView()
        self.webview.connect("load-changed", self.on_load_changed)
        self.webview.connect("notify::uri", self.on_uri_changed)
        
        # Create scrolled window for webview
        scrolled_window = Gtk.ScrolledWindow()
        scrolled_window.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.AUTOMATIC)
        scrolled_window.add(self.webview)
        main_box.pack_start(scrolled_window, True, True, 0)
        
        # Load home page
        self.go_home(None)
        
        # Connect window close event
        self.connect("destroy", Gtk.main_quit)
    
    def go_back(self, widget):
        if self.webview.can_go_back():
            self.webview.go_back()
    
    def go_forward(self, widget):
        if self.webview.can_go_forward():
            self.webview.go_forward()
    
    def reload_page(self, widget):
        self.webview.reload()
    
    def go_home(self, widget):
        self.webview.load_uri("https://www.google.com")
    
    def navigate_to_url(self, widget):
        url = self.url_entry.get_text()
        if not url.startswith(("http://", "https://")):
            url = "https://" + url
        self.webview.load_uri(url)
    
    def on_load_changed(self, webview, load_event):
        if load_event == WebKit2.LoadEvent.FINISHED:
            # Update button states
            self.back_btn.set_sensitive(webview.can_go_back())
            self.forward_btn.set_sensitive(webview.can_go_forward())
    
    def on_uri_changed(self, webview, gparam):
        uri = webview.get_uri()
        if uri:
            self.url_entry.set_text(uri)

if __name__ == "__main__":
    # Create and run the application
    win = BrowserWindow()
    win.show_all()
    Gtk.main()