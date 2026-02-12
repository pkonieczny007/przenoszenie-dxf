# Przenoszenie Plików DXF

Prosty skrypt Python do automatycznego przenoszenia plików DXF do odpowiednich folderów na podstawie wykazu Excel.

## Opis

Skrypt pozwala na łatwe organizowanie plików DXF poprzez:
- Utworzenie wykazu w formacie Excel
- Automatyczne przenoszenie plików do wskazanych folderów
- Automatyczne tworzenie folderów jeśli nie istnieją

## Instalacja

### Metoda 1: Automatyczna instalacja (zalecana)

1. Pobierz plik `instalator.py`
2. Kliknij dwukrotnie na plik lub uruchom w IDLE (F5)
3. Skrypt automatycznie pobierze wszystkie pliki do folderu `setup`

### Metoda 2: Ręczna instalacja

1. Pobierz wszystkie pliki z repozytorium
2. Upewnij się, że masz zainstalowane wymagane biblioteki:
```bash
pip install pandas openpyxl
```

## Użycie

### Krok 1: Przygotowanie
- Skopiuj plik `przenoszenie_dxf.py` do folderu z plikami DXF

### Krok 2: Pierwsze uruchomienie
- Otwórz `przenoszenie_dxf.py` w IDLE (prawy przycisk → Edit with IDLE)
- Uruchom skrypt (F5)
- Zostanie utworzony pusty plik `wykaz_przenoszenia.xlsx`

### Krok 3: Wypełnienie wykazu
Otwórz `wykaz_przenoszenia.xlsx` i wypełnij tabelkę:

| nazwa | folder  |
|-------|---------|
| a1    | ocynki  |
| a2    | ocynki  |
| b1    | galwany |

**Ważne:**
- W kolumnie "nazwa" wpisz nazwę pliku **BEZ** rozszerzenia .dxf
- W kolumnie "folder" wpisz nazwę folderu docelowego

### Krok 4: Przeniesienie plików
- Zapisz i zamknij plik Excel
- Uruchom ponownie skrypt (F5)
- Skrypt automatycznie przeniesie pliki do odpowiednich folderów

## Przykład

**Struktura przed:**
```
📂 Główny folder
  ├── a1.dxf
  ├── a2.dxf
  ├── b1.dxf
  └── przenoszenie_dxf.py
```

**Wykaz przenoszenia:**
| nazwa | folder  |
|-------|---------|
| a1    | ocynki  |
| a2    | ocynki  |
| b1    | galwany |

**Struktura po uruchomieniu:**
```
📂 Główny folder
  ├── 📂 ocynki
  │   ├── a1.dxf
  │   └── a2.dxf
  ├── 📂 galwany
  │   └── b1.dxf
  └── przenoszenie_dxf.py
```

## Wymagania

- Python 3.6 lub nowszy
- pandas
- openpyxl

## Funkcje

- ✓ Automatyczne tworzenie pustego wykazu Excel
- ✓ Automatyczne tworzenie folderów docelowych
- ✓ Przejrzyste komunikaty o postępie
- ✓ Obsługa błędów (brakujące pliki, puste wiersze)
- ✓ Podsumowanie operacji

## Wsparcie

Szczegółową instrukcję znajdziesz w pliku `INSTRUKCJA_dla_Agnieszki.txt`

## Autor

Projekt stworzony dla ułatwienia pracy z plikami DXF.

## Licencja

MIT License
