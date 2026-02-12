# -*- coding: utf-8 -*-
"""
Instalator - Przenoszenie plików DXF
Automatyczna instalacja skryptu z GitHub do folderu 'setup'
"""

import os
import sys
import urllib.request
import shutil
from pathlib import Path

# Konfiguracja
GITHUB_USER = "pkonieczny007"  # Zmień na swoją nazwę użytkownika GitHub
REPO_NAME = "przenoszenie-dxf"
BRANCH = "main"
SETUP_FOLDER = "setup"

# Pliki do pobrania z repozytorium
PLIKI_DO_POBRANIA = [
    "przenoszenie_dxf.py",
    "INSTRUKCJA_dla_Agnieszki.txt",
    "README.md",
    "requirements.txt"
]

def wyswietl_naglowek():
    """Wyświetla nagłówek instalatora"""
    print("=" * 70)
    print("  INSTALATOR - PRZENOSZENIE PLIKÓW DXF")
    print("=" * 70)
    print()

def utworz_folder_setup():
    """Tworzy folder setup jeśli nie istnieje"""
    if not os.path.exists(SETUP_FOLDER):
        os.makedirs(SETUP_FOLDER)
        print(f"✓ Utworzono folder: {SETUP_FOLDER}")
    else:
        print(f"✓ Folder {SETUP_FOLDER} już istnieje")
    print()

def pobierz_plik(nazwa_pliku):
    """
    Pobiera plik z GitHub

    Args:
        nazwa_pliku: Nazwa pliku do pobrania

    Returns:
        True jeśli sukces, False jeśli błąd
    """
    url = f"https://raw.githubusercontent.com/{GITHUB_USER}/{REPO_NAME}/{BRANCH}/{nazwa_pliku}"
    sciezka_docelowa = os.path.join(SETUP_FOLDER, nazwa_pliku)

    try:
        print(f"Pobieranie: {nazwa_pliku}...", end=" ")
        urllib.request.urlretrieve(url, sciezka_docelowa)
        print("✓")
        return True
    except Exception as e:
        print(f"✗ Błąd: {e}")
        return False

def pobierz_wszystkie_pliki():
    """Pobiera wszystkie pliki z GitHub"""
    print("Pobieranie plików z GitHub...")
    print("-" * 70)

    sukces = 0
    bledy = 0

    for plik in PLIKI_DO_POBRANIA:
        if pobierz_plik(plik):
            sukces += 1
        else:
            bledy += 1

    print("-" * 70)
    print(f"Pobrano: {sukces}/{len(PLIKI_DO_POBRANIA)} plików")
    if bledy > 0:
        print(f"Błędów: {bledy}")
    print()

    return bledy == 0

def sprawdz_pip():
    """Sprawdza czy pip jest dostępny"""
    try:
        import subprocess
        result = subprocess.run(
            [sys.executable, "-m", "pip", "--version"],
            capture_output=True,
            text=True
        )
        return result.returncode == 0
    except:
        return False

def instaluj_zaleznosci():
    """Instaluje wymagane biblioteki Python"""
    print("Instalacja wymaganych bibliotek...")
    print("-" * 70)

    if not sprawdz_pip():
        print("✗ BŁĄD: pip nie jest dostępny!")
        print("  Zainstaluj pip lub uruchom instalator w środowisku z pip")
        return False

    requirements_path = os.path.join(SETUP_FOLDER, "requirements.txt")

    if not os.path.exists(requirements_path):
        print("✗ Nie znaleziono pliku requirements.txt")
        print("  Instalacja bibliotek pominięta")
        return False

    try:
        import subprocess
        print("Instalowanie pandas i openpyxl...")

        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", requirements_path],
            capture_output=True,
            text=True
        )

        if result.returncode == 0:
            print("✓ Biblioteki zainstalowane pomyślnie")
            return True
        else:
            print(f"✗ Błąd instalacji: {result.stderr}")
            return False

    except Exception as e:
        print(f"✗ Błąd: {e}")
        return False

def utworz_skrot():
    """Tworzy skrót do uruchamiania programu"""
    try:
        skrot_path = os.path.join(SETUP_FOLDER, "URUCHOM_TUTAJ.txt")
        with open(skrot_path, 'w', encoding='utf-8') as f:
            f.write("═══════════════════════════════════════════════════\n")
            f.write("  JAK UŻYWAĆ PROGRAMU\n")
            f.write("═══════════════════════════════════════════════════\n\n")
            f.write("1. Skopiuj plik 'przenoszenie_dxf.py' do folderu\n")
            f.write("   z plikami DXF\n\n")
            f.write("2. Kliknij prawym na 'przenoszenie_dxf.py'\n\n")
            f.write("3. Wybierz 'Edit with IDLE'\n\n")
            f.write("4. Naciśnij F5 (Run)\n\n")
            f.write("5. Postępuj zgodnie z instrukcjami na ekranie\n\n")
            f.write("Szczegółowa instrukcja w pliku:\n")
            f.write("INSTRUKCJA_dla_Agnieszki.txt\n\n")
        print(f"✓ Utworzono plik: {skrot_path}")
        return True
    except Exception as e:
        print(f"⚠ Nie udało się utworzyć pliku pomocy: {e}")
        return False

def wyswietl_podsumowanie():
    """Wyświetla podsumowanie instalacji"""
    print()
    print("=" * 70)
    print("  INSTALACJA ZAKOŃCZONA POMYŚLNIE!")
    print("=" * 70)
    print()
    print(f"Pliki zostały zainstalowane w folderze: {os.path.abspath(SETUP_FOLDER)}")
    print()
    print("Co dalej?")
    print("-" * 70)
    print("1. Otwórz folder 'setup'")
    print("2. Przeczytaj plik 'URUCHOM_TUTAJ.txt'")
    print("3. Skopiuj 'przenoszenie_dxf.py' do swojego folderu z plikami DXF")
    print("4. Uruchom skrypt zgodnie z instrukcją")
    print()
    print("Powodzenia!")
    print("=" * 70)

def main():
    """Główna funkcja instalatora"""
    wyswietl_naglowek()

    # Krok 1: Tworzenie folderu
    utworz_folder_setup()

    # Krok 2: Pobieranie plików
    if not pobierz_wszystkie_pliki():
        print()
        print("⚠ UWAGA: Niektóre pliki nie zostały pobrane!")
        print()
        print("Możliwe przyczyny:")
        print("1. Brak połączenia z internetem")
        print("2. Nieprawidłowa nazwa repozytorium GitHub")
        print("3. Repozytorium jest prywatne")
        print()
        print(f"Sprawdź czy repozytorium istnieje:")
        print(f"https://github.com/{GITHUB_USER}/{REPO_NAME}")
        print()
        input("Naciśnij Enter aby zakończyć...")
        return

    # Krok 3: Instalacja zależności
    print()
    instaluj_zaleznosci()

    # Krok 4: Utworzenie pliku pomocy
    print()
    utworz_skrot()

    # Podsumowanie
    wyswietl_podsumowanie()

    input("\nNaciśnij Enter aby zakończyć...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nInstalacja przerwana przez użytkownika.")
        input("Naciśnij Enter aby zakończyć...")
    except Exception as e:
        print(f"\n\nNieoczekiwany błąd: {e}")
        input("Naciśnij Enter aby zakończyć...")
