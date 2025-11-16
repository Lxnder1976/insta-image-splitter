#!/usr/bin/env python3
"""
Instagram Carousel Image Splitter
Teilt ein 6480px breites Bild in 6 Bilder à 1080px Breite
"""

import os
import shutil
from pathlib import Path
from PIL import Image
from datetime import datetime

def get_downloads_path():
    """Gibt den Downloads-Ordner Pfad zurück"""
    return Path.home() / "Downloads"

def get_latest_images(directory, count=3):
    """
    Findet die neuesten Bilddateien im angegebenen Verzeichnis
    
    Args:
        directory: Pfad zum Verzeichnis
        count: Anzahl der neuesten Bilder
    
    Returns:
        Liste von Pfaden zu den neuesten Bildern
    """
    image_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp'}
    
    # Alle Bilddateien finden
    image_files = []
    for file_path in directory.iterdir():
        if file_path.is_file() and file_path.suffix.lower() in image_extensions:
            image_files.append(file_path)
    
    # Nach Änderungszeit sortieren (neueste zuerst)
    image_files.sort(key=lambda x: x.stat().st_mtime, reverse=True)
    
    return image_files[:count]

def display_image_options(images):
    """
    Zeigt die Bildoptionen an und gibt die Auswahl des Benutzers zurück
    
    Args:
        images: Liste von Bildpfaden
    
    Returns:
        Ausgewählter Bildpfad oder None
    """
    if not images:
        print("Keine Bilder im Downloads-Ordner gefunden!")
        return None
    
    print("\n" + "="*60)
    print("Verfügbare Bilder:")
    print("="*60)
    
    for idx, img_path in enumerate(images, 1):
        # Dateiinfo abrufen
        stat = img_path.stat()
        mod_time = datetime.fromtimestamp(stat.st_mtime)
        size_mb = stat.st_size / (1024 * 1024)
        
        print(f"\n[{idx}] {img_path.name}")
        print(f"    Datum: {mod_time.strftime('%d.%m.%Y %H:%M:%S')}")
        print(f"    Größe: {size_mb:.2f} MB")
        
        # Bildabmessungen anzeigen
        try:
            with Image.open(img_path) as img:
                print(f"    Abmessungen: {img.width}x{img.height} px")
        except Exception as e:
            print(f"    Abmessungen: Konnte nicht gelesen werden")
    
    print("\n" + "="*60)
    
    # Benutzerauswahl
    while True:
        choice = input(f"\nWähle ein Bild (1-{len(images)}) oder 'q' zum Beenden: ").strip()
        
        if choice.lower() == 'q':
            return None
        
        try:
            choice_num = int(choice)
            if 1 <= choice_num <= len(images):
                return images[choice_num - 1]
            else:
                print(f"Bitte eine Zahl zwischen 1 und {len(images)} eingeben.")
        except ValueError:
            print("Ungültige Eingabe. Bitte eine Zahl eingeben.")

def get_carousel_title():
    """
    Fragt nach einem Titel für das Karussell
    
    Returns:
        Titel als String
    """
    print("\n" + "="*60)
    while True:
        title = input("Gib einen Titel für das Karussell ein: ").strip()
        if title:
            return title
        print("Bitte einen gültigen Titel eingeben.")

def split_image(image_path, title):
    """
    Teilt ein 6480px breites Bild in 6 Teile à 1080px
    
    Args:
        image_path: Pfad zum Eingabebild
        title: Titel für den Karussell-Ordner
    """
    print(f"\nVerarbeite Bild: {image_path.name}")
    
    # Bild laden
    try:
        img = Image.open(image_path)
    except Exception as e:
        print(f"Fehler beim Öffnen des Bildes: {e}")
        return
    
    width, height = img.size
    print(f"Bildgröße: {width}x{height} px")
    
    # Überprüfen der Breite
    expected_width = 6480
    segment_width = 1080
    num_segments = 6
    
    if width != expected_width:
        print(f"\nWarnung: Bildbreite ist {width}px, erwartet waren {expected_width}px")
        response = input("Trotzdem in 6 gleiche Teile aufteilen? (j/n): ").strip().lower()
        if response != 'j':
            print("Abgebrochen.")
            return
        segment_width = width // num_segments
    
    # Ausgabeverzeichnis erstellen
    base_dir = Path("/Users/alex/Library/Mobile Documents/com~apple~CloudDocs/Praxis-Buchmann/Insta/Karussels")
    output_folder = base_dir / title
    output_folder.mkdir(parents=True, exist_ok=True)
    
    print(f"\nTeile Bild in {num_segments} Segmente à {segment_width}px Breite...")
    print(f"Ausgabeordner: {output_folder}")
    
    # Bild aufteilen
    for i in range(num_segments):
        left = i * segment_width
        right = left + segment_width
        
        # Segment ausschneiden
        segment = img.crop((left, 0, right, height))
        
        # Dateiname: 1.png, 2.png, 3.png, etc.
        segment_num = i + 1
        output_path = output_folder / f"{segment_num}.png"
        
        # Speichern
        segment.save(output_path, quality=95)
        print(f"  ✓ Gespeichert: {output_path.name}")
    
    # Originalbild schließen vor dem Verschieben
    img.close()
    
    # Originalbild in den Ordner verschieben
    original_extension = image_path.suffix
    original_destination = output_folder / f"{title}{original_extension}"
    
    print(f"\nVerschiebe Originalbild...")
    shutil.move(str(image_path), str(original_destination))
    print(f"  ✓ Originalbild verschoben: {original_destination.name}")
    
    print(f"\n✅ Fertig! {num_segments} Bilder wurden erstellt.")
    print(f"📁 Speicherort: {output_folder}")

def main():
    """Hauptfunktion"""
    print("="*60)
    print("Instagram Carousel Image Splitter")
    print("="*60)
    
    # Downloads-Verzeichnis abrufen
    downloads_dir = get_downloads_path()
    print(f"\nDurchsuche: {downloads_dir}")
    
    # Neueste Bilder finden
    latest_images = get_latest_images(downloads_dir, count=3)
    
    if not latest_images:
        print("\nKeine Bilder gefunden!")
        return
    
    # Bildauswahl
    selected_image = display_image_options(latest_images)
    
    if selected_image is None:
        print("\nProgramm beendet.")
        return
    
    # Titel abfragen
    title = get_carousel_title()
    
    # Bild splitten
    split_image(selected_image, title)
    
    print("\n" + "="*60)

if __name__ == "__main__":
    main()
