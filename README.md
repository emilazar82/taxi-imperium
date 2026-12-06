# Taxi Imperium

3D-Taxispiel im Browser (three.js r128): Fahrgäste in der Doppelstadt Brückstadt abholen, Taximeter, Live-Radio, sprechende Fahrgäste mit Stimmung, Rückspiegel mit Fahrgast in 3D.

**Spielen:** https://emilazar82.github.io/taxi-imperium/

## Steuerung
- PC: W/S oder Pfeiltasten für Gas und Bremse, A/D zum Lenken, Leertaste Handbremse
- Handy: links die Lenkfläche wischen, rechts Gas, Bremse und Handbremse

## Inhalt
- `index.html` – das komplette Spiel
- `assets/pack.bin` – Modelle und Texturen aus dem Synty POLYGON City Pack als gepacktes Datenpaket. Die Synty-Assets sind lizenziert und nicht frei weiterverwendbar.
- `assets/voice/` – Fahrgast-Stimmen (einmalig mit ElevenLabs erzeugt)
- `tools/` – Satzliste (`lines.py`, `lines.json`) und Packskript (`pack_assets.py`)
