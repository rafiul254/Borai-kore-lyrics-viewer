<div align="center">

<br/>

# 🎵 বড়াই করে
### Cinematic Lyrics Viewer

<br/>

*A mood-driven, full-screen lyrics experience built with Python & Vanilla JS*

<br/>

![Python](https://img.shields.io/badge/Python-3.6+-3776AB?style=flat-square&logo=python&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-CSS3-E34F26?style=flat-square&logo=html5&logoColor=white)
![YouTube API](https://img.shields.io/badge/YouTube-IFrame_API-FF0000?style=flat-square&logo=youtube&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

<br/>

> **Song:** বড়াই করে (Borai Kore) — Ankan Kumar · Pressure Cooker (2026)  
> **Director:** Raihan Rafi &nbsp;|&nbsp; **Music:** Jahid Nirob

<br/>

</div>

---

## ✨ Features

- **Frame-perfect sync** — Lyrics scroll using `requestAnimationFrame` + YouTube `getCurrentTime()`, not CSS timers
- **Cinematic crossfade** — Two background images blend smoothly every 8 seconds
- **Click to pause** — Pauses both the song and the lyrics scroll simultaneously
- **Auto loading screen** — Waits for YouTube to be ready before revealing the viewer
- **Autoplay fallback** — Shows a click-to-play overlay if the browser blocks autoplay
- **Mute toggle** — Bottom-right ♪ button
- **Custom cursor** — Minimal dot cursor for immersive feel
- **Zero dependencies** — No pip install, no npm, pure Python stdlib

---

## 🎬 How It Works

The key insight is that CSS animation timers and YouTube's playback timer are **completely independent** — they will always drift apart. The fix is to throw away CSS animation entirely and drive every frame from the song itself:

```
Every frame (~60fps via requestAnimationFrame):
  ┌─────────────────────────────────────────────────────┐
  │  current  = player.getCurrentTime()   → e.g. 47.3s  │
  │  duration = player.getDuration()      → e.g. 214s   │
  │  progress = current ÷ duration        → 0.221        │
  │  scrollY  = progress × maxScroll      → exact px     │
  │  track.style.transform = translateY(-scrollY)        │
  └─────────────────────────────────────────────────────┘
```

If the song is 50% done → lyrics are exactly 50% scrolled. Always.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Local server | Python `http.server` + `threading` |
| Frontend | HTML5 · CSS3 · Vanilla JS |
| Music playback | YouTube IFrame API |
| Lyrics sync | `requestAnimationFrame` → `getCurrentTime()` |
| Typography | Google Fonts — Hind Siliguri · Playfair Display · IM Fell English |

---

## 📁 Project Structure

```
borai_kore/
│
├── app.py              # Python server — run this to launch
│
└── static/
    ├── index.html      # Cinematic viewer (all CSS + JS inline)
    ├── bg.jpg          # Background image 1
    └── bg2.jpg         # Background image 2 (crossfades every 8s)
```

---

##  Getting Started

**Requirements:** Python 3.6+ · Internet connection (for YouTube audio & Google Fonts)

```bash
# 1. Clone the repo
git clone https://github.com/rafiul254/borai-kore-lyrics-viewer.git

# 2. Enter the folder
cd borai-kore-lyrics-viewer

# 3. Run
python app.py
```

Browser opens automatically at `http://localhost:8765`. Press `Ctrl+C` to stop.

---

##  Controls

| Action | Result |
|---|---|
| Click anywhere | Pause / Resume song + scroll |
| ♪ button (bottom-right) | Mute / Unmute |
| Hover (if extended) | Pause scroll |

---

## 📸 Background Images

Both images are portrait-orientation shots placed as `object-fit: cover` via `<img>` tags — guaranteeing full-screen display regardless of aspect ratio or screen size.

---

## 📝 License

 free to use, modify, and share.

---

<div align="center">

<br/>

Made with 🎧 by **[Rafiul Islam](https://github.com/rafiul254)**

<br/>

*"বড়াই করে আমি তোমার কথা বলে ফেলি তাই যার কাছে যাই"*

<br/>

</div>
