# Instagram Carousel Image Splitter

Dieses Script teilt ein 6480px breites Bild in 6 Teile à 1080px Breite für Instagram Karussell-Posts.

## Installation

```bash
pip install -r requirements.txt
```

## Verwendung

```bash
python image_splitter.py
```

Das Script wird:
1. Die neuesten 3 Bilder aus dem Downloads-Ordner anzeigen
2. Sie können mit 1, 2 oder 3 ein Bild auswählen
3. Das ausgewählte Bild wird in 6 Teile gesplittet
4. Die Teile werden in einem neuen Ordner gespeichert (z.B. `bildname_split/`)

## Wichtig für Instagram

Die Bilder werden in umgekehrter Reihenfolge nummeriert (part_06 bis part_01).
Für die korrekte Anzeige im Instagram Karussell in dieser Reihenfolge hochladen:
- part_06
- part_05
- part_04
- part_03
- part_02
- part_01

## Anforderungen

- Python 3.6+
- Pillow (PIL)
- Eingabebild: 6480px Breite
- Ausgabe: 6 Bilder à 1080px Breite
