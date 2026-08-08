#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate Chrome Web Store screenshot #2 for "Eucalyptus Mist Theme" using Playwright.
Renders a realistic Chrome New Tab Page in a "multiple tabs + bookmarks + shortcuts"
state with headless Chromium, theme colors read from manifest.json, at 1280x800.
"""

import json
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError as e:
    raise SystemExit(
        "Playwright is required. Install it with:\n"
        "  pip install playwright\n"
        "  playwright install chromium\n"
    ) from e

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "manifest.json"
OUT_DIR = ROOT / "store-assets" / "screenshots" / "en"
OUT_FILE = OUT_DIR / "screenshot-2-tabs.png"


def rgb_to_hex(rgb):
    return "#%02X%02X%02X" % tuple(rgb)


def load_theme_colors():
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    c = data["theme"]["colors"]
    return {
        "frame": rgb_to_hex(c["frame"]),
        "frameInactive": rgb_to_hex(c.get("frame_inactive", c["frame"])),
        "toolbar": rgb_to_hex(c["toolbar"]),
        "tabText": rgb_to_hex(c["tab_text"]),
        "tabBackgroundText": rgb_to_hex(c["tab_background_text"]),
        "bookmarkText": rgb_to_hex(c["bookmark_text"]),
        "ntpBackground": rgb_to_hex(c["ntp_background"]),
        "ntpText": rgb_to_hex(c["ntp_text"]),
        "ntpLink": rgb_to_hex(c["ntp_link"]),
        "ntpHeader": rgb_to_hex(c["ntp_header"]),
        "buttonBackground": rgb_to_hex(c["button_background"]),
        "toolbarButtonIcon": rgb_to_hex(c["toolbar_button_icon"]),
        "omniboxText": rgb_to_hex(c["omnibox_text"]),
        "omniboxBackground": rgb_to_hex(c["omnibox_background"]),
    }


def build_html(c):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=1280, initial-scale=1.0">
<title>Eucalyptus Mist Theme Screenshot 2</title>
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{
  width: 100%; height: 100%; min-width: 1280px; min-height: 800px; overflow: hidden;
  font-family: "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  background: {c["ntpBackground"]}; color: {c["ntpText"]};
}}
.window-frame {{ height: 4px; background: {c["frame"]}; }}
.tab-bar {{
  height: 48px; background: {c["frame"]}; display: flex; align-items: flex-end;
  padding: 0 14px; gap: 6px;
}}
.tab {{
  height: 40px; border-radius: 10px 10px 0 0; display: flex; align-items: center;
  padding: 0 34px; font-size: 14px; position: relative;
}}
.tab.inactive {{ background: {c["frame"]}; color: {c["tabBackgroundText"]}; border: 1px solid rgba(225,240,233,0.18); border-bottom: none; }}
.tab.active {{ background: {c["ntpBackground"]}; color: {c["tabText"]}; z-index: 1; }}
.tab-close {{ position: absolute; right: 12px; top: 50%; transform: translateY(-50%); width: 12px; height: 12px; display: flex; align-items: center; justify-content: center; }}
.tab-close::before, .tab-close::after {{ content: ""; position: absolute; width: 10px; height: 1px; background: {c["tabBackgroundText"]}; }}
.tab-close::before {{ transform: rotate(45deg); }}
.tab-close::after {{ transform: rotate(-45deg); }}
.new-tab {{ width: 30px; height: 30px; display: flex; align-items: center; justify-content: center; color: {c["tabBackgroundText"]}; font-size: 18px; margin-bottom: 5px; }}
.toolbar {{ height: 44px; background: {c["toolbar"]}; display: flex; align-items: center; padding: 0 14px; }}
.nav-btns {{ display: flex; align-items: center; gap: 22px; margin-right: 18px; }}
.nav-btn {{ width: 16px; height: 16px; color: {c["toolbarButtonIcon"]}; }}
.omnibox {{ flex: 1; height: 32px; max-width: 720px; background: {c["omniboxBackground"]}; border: 1px solid #C9E0D2; border-radius: 16px; display: flex; align-items: center; padding: 0 12px; gap: 10px; }}
.site-icon {{ width: 16px; height: 16px; border-radius: 50%; background: {c["ntpBackground"]}; }}
.omnibox-text {{ flex: 1; font-size: 14px; color: {c["tabBackgroundText"]}; min-width: 0; overflow: hidden; text-overflow: clip; white-space: nowrap; }}
.ai-badge {{ font-size: 11px; color: {c["ntpLink"]}; background: rgba(230,242,221,0.7); padding: 2px 8px; border-radius: 10px; flex-shrink: 0; }}
.top-links {{ display: flex; align-items: center; gap: 28px; margin-left: 14px; font-size: 12px; color: {c["tabBackgroundText"]}; }}
.menu-grid {{ width: 16px; height: 16px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 2px; }}
.menu-grid span {{ background: {c["tabBackgroundText"]}; border-radius: 1px; }}
.avatar {{ width: 22px; height: 22px; border-radius: 50%; background: {c["ntpLink"]}; }}
.bookmark-bar {{ height: 32px; background: {c["toolbar"]}; display: flex; align-items: center; padding: 0 14px; gap: 28px; font-size: 12px; color: {c["bookmarkText"]}; }}
.main {{ position: relative; height: calc(800px - 4px - 48px - 44px - 32px); display: flex; flex-direction: column; align-items: center; padding-top: 64px; }}
.greeting {{ font-size: 26px; font-weight: 600; color: {c["ntpText"]}; margin-bottom: 6px; }}
.date {{ font-size: 14px; color: {c["ntpLink"]}; margin-bottom: 24px; }}
.shortcuts-grid {{ display: flex; flex-wrap: wrap; gap: 32px 40px; width: 520px; justify-content: center; }}
.shortcut {{ display: flex; flex-direction: column; align-items: center; gap: 14px; width: 96px; }}
.tile {{ width: 64px; height: 64px; border-radius: 16px; background: {c["ntpBackground"]}; border: 1px solid {c["ntpLink"]}; display: flex; align-items: center; justify-content: center; }}
.tile-label {{ font-size: 13px; color: {c["ntpText"]}; }}
.youtube-play {{ width: 28px; height: 20px; background: #FF0000; border-radius: 6px; display: flex; align-items: center; justify-content: center; }}
.youtube-play::after {{ content: ""; width: 0; height: 0; border-top: 5px solid transparent; border-bottom: 5px solid transparent; border-left: 8px solid #FFFFFF; margin-left: 2px; }}
.plus {{ width: 24px; height: 24px; position: relative; }}
.plus::before, .plus::after {{ content: ""; position: absolute; background: {c["ntpLink"]}; border-radius: 1px; }}
.plus::before {{ width: 16px; height: 2px; top: 11px; left: 4px; }}
.plus::after {{ width: 2px; height: 16px; top: 4px; left: 11px; }}
.ring {{ width: 28px; height: 28px; border-radius: 50%; border: 3px solid {c["ntpLink"]}; }}
.docs {{ width: 24px; height: 28px; background: {c["ntpLink"]}; border-radius: 3px; }}
.maps-pin {{ width: 0; height: 0; border-left: 12px solid transparent; border-right: 12px solid transparent; border-top: 22px solid {c["ntpLink"]}; }}
.top-links {{ position: absolute; top: 60px; right: 18px; height: 24px; display: flex; align-items: center; gap: 20px; font-size: 13px; color: {c["ntpBackground"]}; }}
.menu-grid {{ width: 16px; height: 16px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 2px; }}
.menu-grid span {{ background: {c["ntpText"]}; border-radius: 1px; }}
.avatar {{ width: 22px; height: 22px; border-radius: 50%; background: {c["ntpLink"]}; }}
.customize {{ position: absolute; bottom: 24px; right: 24px; height: 36px; padding: 0 16px; background: rgba(255,255,255,0.9); border: 1px solid #C9E0D2; border-radius: 18px; display: flex; align-items: center; gap: 8px; font-size: 13px; color: {c["ntpText"]}; }}
.pencil {{ width: 12px; height: 12px; position: relative; }}
.pencil::before {{ content: ""; position: absolute; width: 0; height: 0; border-left: 4px solid transparent; border-right: 4px solid transparent; border-top: 8px solid {c["ntpLink"]}; top: 0; left: 2px; }}
</style>
</head>
<body>
  <div class="window-frame"></div>
  <div class="tab-bar">
    <div class="tab inactive">Docs</div>
    <div class="tab inactive">YouTube</div>
    <div class="tab active">New Tab<div class="tab-close"></div></div>
    <div class="tab inactive">Maps</div>
    <div class="new-tab">+</div>
  </div>
  <div class="toolbar">
    <div class="nav-btns">
      <svg class="nav-btn" viewBox="0 0 16 16"><path fill="currentColor" d="M4 8l6-6v12z"/></svg>
      <svg class="nav-btn" viewBox="0 0 16 16"><path fill="currentColor" d="M12 8L6 2v12z"/></svg>
      <svg class="nav-btn" viewBox="0 0 16 16"><path fill="none" stroke="currentColor" stroke-width="1.5" d="M2 8a6 6 0 1 1 11.6 2"/><path fill="currentColor" d="M16 6l-2 4-2-4z"/></svg>
      <svg class="nav-btn" viewBox="0 0 16 16"><path fill="currentColor" d="M8 2l-6 6h4v6h4v-6h4z"/></svg>
    </div>
    <div class="omnibox">
      <div class="site-icon"></div>
      <div class="omnibox-text">Search Google or type a URL</div>
      <div class="ai-badge">AI Mode</div>
    </div>
    <div class="top-links">
      <span>Gmail</span>
      <span>Images</span>
      <div class="menu-grid"><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span></div>
      <div class="avatar"></div>
    </div>
  </div>
  <div class="bookmark-bar">
    <span>Apps</span><span>AI</span><span>UI</span><span>Tools</span><span>Models</span><span>Nav</span><span>G</span><span>Dev</span><span>Temp</span><span>API</span>
  </div>
  <div class="main">
    <div class="greeting">Good morning</div>
    <div class="date">Saturday, August 9</div>
    <div class="shortcuts-grid">
      <div class="shortcut"><div class="tile"><div class="youtube-play"></div></div><div class="tile-label">YouTube</div></div>
      <div class="shortcut"><div class="tile"><div class="docs"></div></div><div class="tile-label">Docs</div></div>
      <div class="shortcut"><div class="tile"><div class="maps-pin"></div></div><div class="tile-label">Maps</div></div>
      <div class="shortcut"><div class="tile"><div class="ring"></div></div><div class="tile-label">Calendar</div></div>
      <div class="shortcut"><div class="tile"><div class="plus"></div></div><div class="tile-label">Add shortcut</div></div>
      <div class="shortcut"><div class="tile"><div class="plus"></div></div><div class="tile-label">Add shortcut</div></div>
    </div>
    <div class="customize"><div class="pencil"></div>Customize Chrome</div>
  </div>
</body>
</html>"""


def screenshot(html_content, out_path, width=1280, height=800):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(
            viewport={"width": width, "height": height},
            device_scale_factor=1,
        )
        page = context.new_page()
        page.set_content(html_content)
        page.wait_for_load_state("networkidle")
        page.screenshot(
            path=str(out_path),
            full_page=False,
            clip={"x": 0, "y": 0, "width": width, "height": height},
        )
        context.close()
        browser.close()


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    colors = load_theme_colors()
    html = build_html(colors)
    screenshot(html, OUT_FILE)
    print("saved:", OUT_FILE)


if __name__ == "__main__":
    main()
