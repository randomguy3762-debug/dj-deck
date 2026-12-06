# DJ Deck (Flask + Web Audio)

Two-deck DJ app: import MP3s, scratch platters, tempo/SYNC, EQ, hot cues, loops, echo/filter FX pad, crossfader.
Flask only stores/serves your songs; all audio processing runs in the browser (Web Audio).

## Termux
```
pkg update && pkg install python git
git clone https://github.com/YOUR_USER/dj-deck.git && cd dj-deck
pip install -r requirements.txt
python app.py
```
Open **http://localhost:5000** in Chrome on the same phone (or http://PHONE_IP:5000 from another device).
Use landscape. Tap "Import" to add MP3s, then "A"/"B" in the library to load them.

## Push to GitHub
```
git init && git add . && git commit -m "DJ deck"
git branch -M main
git remote add origin https://github.com/YOUR_USER/dj-deck.git
git push -u origin main
```
(Use a GitHub personal access token as the password, or `pkg install gh && gh auth login`.)

## Controls
CUE (set/return cue point) · PLAY · SYNC (match other deck's BPM) · tempo slider · 4 hot cues (tap set/jump, double-tap clear) · loop 1/2/4/8 beats · drag platter to scratch · FX pad (X = echo, Y = filter) · 3-band EQ · channel faders · crossfader · master.
