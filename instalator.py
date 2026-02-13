# -*- coding: utf-8 -*-
"""
Instalator - Przenoszenie plików DXF
Pobiera najnowszą wersję z GitHub i instaluje do folderu 'setup'
"""

import os
import sys
import urllib.request
import shutil
import zipfile
import tempfile

# Konfiguracja
GITHUB_URL = "https://github.com/pkonieczny007/przenoszenie-dxf"
ZIP_URL = "https://github.com/pkonieczny007/przenoszenie-dxf/archive/refs/heads/master.zip"
SETUP_FOLDER = "setup"

def wyswietl_naglowek():
    """Wyświetla nagłówek instalatora"""
    print("=" * 70)
    print("  INSTALATOR - PRZENOSZENIE PLIKÓW DXF")
    print("=" * 70)
    print()
    print(f"Pobieranie z: {GITHUB_URL}")
    print()

def pobierz_i_rozpakuj():
    """Pobiera repozytorium jako ZIP i rozpakowuje"""
    print("Pobieranie najnowszej wersji z GitHub...")
    print("-" * 70)

    # Utworzenie tymczasowego pliku
    temp_zip = os.path.join(tempfile.gettempdir(), "przenoszenie-dxf.zip")

    try:
        # Pobieranie ZIP
        print("Pobieranie archiwum ZIP...", end=" ")
        urllib.request.urlretrieve(ZIP_URL, temp_zip)
        print("✓")

        # Usunięcie starego folderu setup jeśli istnieje
        if os.path.exists(SETUP_FOLDER):
            print(f"Usuwanie starego folderu {SETUP_FOLDER}...", end=" ")
            shutil.rmtree(SETUP_FOLDER)
            print("✓")

        # Rozpakowywanie
        print("Rozpakowywanie plików...", end=" ")
        with zipfile.ZipFile(temp_zip, 'r') as zip_ref:
            # Wyodrębnij do tymczasowego folderu
            temp_extract = os.path.join(tempfile.gettempdir(), "przenoszenie-dxf-temp")
            if os.path.exists(temp_extract):
                shutil.rmtree(temp_extract)
            zip_ref.extractall(temp_extract)

            # Znajdź folder z wypakowanymi plikami (GitHub dodaje nazwę folderu)
            extracted_folder = None
            for item in os.listdir(temp_extract):
                item_path = os.path.join(temp_extract, item)
                if os.path.isdir(item_path):
                    extracted_folder = item_path
                    break

            if extracted_folder:
                # Przenieś do folderu setup
                shutil.move(extracted_folder, SETUP_FOLDER)
                # Usuń tymczasowy folder
                shutil.rmtree(temp_extract)
        print("✓")

        # Usunięcie tymczasowego ZIP
        os.remove(temp_zip)

        print("-" * 70)
        print("✓ Repozytorium pobrane i rozpakowane")
        print()
        return True

    except Exception as e:
        print(f"\n✗ Błąd: {e}")
        print()
        print("Możliwe przyczyny:")
        print("1. Brak połączenia z internetem")
        print("2. Problem z dostępem do GitHub")
        print()
        print(f"Spróbuj otworzyć w przeglądarce: {GITHUB_URL}")
        return False

def instaluj_zaleznosci():
    """Instaluje wymagane biblioteki Python (pandas, openpyxl)"""
    print("Instalacja wymaganych bibliotek...")
    print("-" * 70)

    requirements_path = os.path.join(SETUP_FOLDER, "requirements.txt")

    if not os.path.exists(requirements_path):
        print("⚠ Nie znaleziono pliku requirements.txt")
        print("  Zainstaluj ręcznie: pip install pandas openpyxl")
        print()
        return False

    try:
        import subprocess
        print("Instalowanie: pandas, openpyxl...")

        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", requirements_path],
            capture_output=True,
            text=True
        )

        if result.returncode == 0:
            print("✓ Biblioteki zainstalowane pomyślnie")
            print()
            return True
        else:
            print(f"⚠ Problem z instalacją bibliotek")
            print("  Zainstaluj ręcznie: pip install pandas openpyxl")
            print()
            return False

    except Exception as e:
        print(f"⚠ Nie udało się zainstalować bibliotek: {e}")
        print("  Zainstaluj ręcznie: pip install pandas openpyxl")
        print()
        return False

def skopiuj_skrypt_glowny():
    """Kopiuje przenoszenie_dxf.py do folderu głównego (gdzie jest instalator)"""
    print("Przygotowanie plików...")
    print("-" * 70)

    skrypt_zrodlo = os.path.join(SETUP_FOLDER, "przenoszenie_dxf.py")
    skrypt_cel = "przenoszenie_dxf.py"

    try:
        if os.path.exists(skrypt_zrodlo):
            # Kopiuj do folderu głównego
            shutil.copy2(skrypt_zrodlo, skrypt_cel)
            print(f"✓ Skopiowano 'przenoszenie_dxf.py' do folderu bieżącego")
        else:
            print("⚠ Nie znaleziono pliku przenoszenie_dxf.py")
            return False

        print(f"✓ Dokumentacja i instrukcje w folderze: {SETUP_FOLDER}")
        print()
        return True

    except Exception as e:
        print(f"✗ Błąd kopiowania: {e}")
        return False

def wyswietl_podsumowanie():
    """Wyświetla podsumowanie instalacji"""
    print("=" * 70)
    print("  INSTALACJA ZAKOŃCZONA!")
    print("=" * 70)
    print()
    print(f"📄 Główny skrypt: {os.path.abspath('przenoszenie_dxf.py')}")
    print(f"📁 Dokumentacja: {os.path.abspath(SETUP_FOLDER)}")
    print()
    print("JAK UŻYWAĆ:")
    print("-" * 70)
    print("1. Skopiuj 'przenoszenie_dxf.py' do folderu z plikami DXF")
    print("2. Kliknij dwukrotnie na 'przenoszenie_dxf.py' (lub otwórz w IDLE → F5)")
    print("3. Postępuj według instrukcji na ekranie")
    print()
    print("DOKUMENTACJA:")
    print("-" * 70)
    print(f"• Szczegółowa instrukcja: {SETUP_FOLDER}\\INSTRUKCJA_dla_Agnieszki.txt")
    print(f"• README: {SETUP_FOLDER}\\README.md")
    print()
    print("Powodzenia!")
    print("=" * 70)

def main():
    """Główna funkcja instalatora"""
    wyswietl_naglowek()

    # Krok 1: Pobieranie i rozpakowywanie
    if not pobierz_i_rozpakuj():
        input("\nNaciśnij Enter aby zakończyć...")
        return

    # Krok 2: Kopiowanie głównego skryptu
    if not skopiuj_skrypt_glowny():
        input("\nNaciśnij Enter aby zakończyć...")
        return

    # Krok 3: Instalacja zależności
    instaluj_zaleznosci()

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
