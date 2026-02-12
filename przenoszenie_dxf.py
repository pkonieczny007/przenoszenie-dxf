# -*- coding: utf-8 -*-
"""
Skrypt do przenoszenia plików DXF do folderów według wykazu Excel
Autor: Dla Agnieszki
"""

import pandas as pd
import os
import shutil
from pathlib import Path

def utworz_wykaz():
    """Tworzy pusty plik Excel z wykazem do wypełnienia"""
    nazwa_pliku = "wykaz_przenoszenia.xlsx"

    if not os.path.exists(nazwa_pliku):
        # Tworzenie pustego DataFrame z kolumnami
        df = pd.DataFrame(columns=['nazwa', 'folder'])
        df.to_excel(nazwa_pliku, index=False)
        print(f"✓ Utworzono pusty plik: {nazwa_pliku}")
        print("\nInstrukcja:")
        print("1. Otwórz plik 'wykaz_przenoszenia.xlsx'")
        print("2. W kolumnie 'nazwa' wpisz nazwy blach (BEZ rozszerzenia .dxf)")
        print("3. W kolumnie 'folder' wpisz nazwę folderu docelowego")
        print("4. Zapisz plik i uruchom skrypt ponownie")
        input("\nNaciśnij Enter aby zakończyć...")
        return True
    return False

def przenies_pliki():
    """Przenosi pliki DXF według wykazu"""
    nazwa_wykazu = "wykaz_przenoszenia.xlsx"

    if not os.path.exists(nazwa_wykazu):
        print("BŁĄD: Nie znaleziono pliku wykaz_przenoszenia.xlsx")
        return

    # Wczytanie wykazu
    try:
        df = pd.read_excel(nazwa_wykazu)
    except Exception as e:
        print(f"BŁĄD przy wczytywaniu pliku Excel: {e}")
        input("\nNaciśnij Enter aby zakończyć...")
        return

    # Sprawdzenie czy są jakieś dane
    if df.empty or len(df) == 0:
        print("Wykaz jest pusty. Najpierw wypełnij plik wykaz_przenoszenia.xlsx")
        input("\nNaciśnij Enter aby zakończyć...")
        return

    print(f"\nZnaleziono {len(df)} pozycji w wykazie\n")
    print("-" * 60)

    przeniesione = 0
    bledy = 0

    # Przetwarzanie każdego wiersza
    for index, row in df.iterrows():
        nazwa = str(row['nazwa']).strip()
        folder = str(row['folder']).strip()

        # Pomijanie pustych wierszy
        if pd.isna(row['nazwa']) or nazwa == '' or nazwa == 'nan':
            continue
        if pd.isna(row['folder']) or folder == '' or folder == 'nan':
            print(f"⚠ Pominięto '{nazwa}' - brak nazwy folderu")
            continue

        # Nazwa pliku z rozszerzeniem
        nazwa_pliku = f"{nazwa}.dxf"

        # Sprawdzenie czy plik istnieje
        if not os.path.exists(nazwa_pliku):
            print(f"✗ Nie znaleziono pliku: {nazwa_pliku}")
            bledy += 1
            continue

        # Utworzenie folderu jeśli nie istnieje
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"📁 Utworzono folder: {folder}")

        # Ścieżka docelowa
        sciezka_docelowa = os.path.join(folder, nazwa_pliku)

        # Przeniesienie pliku
        try:
            shutil.move(nazwa_pliku, sciezka_docelowa)
            print(f"✓ Przeniesiono: {nazwa_pliku} → {folder}/")
            przeniesione += 1
        except Exception as e:
            print(f"✗ Błąd przy przenoszeniu {nazwa_pliku}: {e}")
            bledy += 1

    # Podsumowanie
    print("-" * 60)
    print(f"\nPodsumowanie:")
    print(f"✓ Przeniesiono plików: {przeniesione}")
    if bledy > 0:
        print(f"✗ Błędów: {bledy}")
    print("\nGotowe!")
    input("\nNaciśnij Enter aby zakończyć...")

def main():
    """Główna funkcja programu"""
    print("=" * 60)
    print("  PRZENOSZENIE PLIKÓW DXF DO FOLDERÓW")
    print("=" * 60)
    print()

    # Wyświetlenie bieżącego katalogu
    print(f"Katalog roboczy: {os.getcwd()}\n")

    # Sprawdzenie czy istnieje wykaz, jeśli nie - utworzenie
    if utworz_wykaz():
        return

    # Przenoszenie plików
    przenies_pliki()

if __name__ == "__main__":
    main()
