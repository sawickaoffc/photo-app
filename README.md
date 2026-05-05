# Aplikacja do udostępniania zdjęć

Projekt przedstawia bezpieczną aplikację webową umożliwiającą użytkownikom przesyłanie, przechowywanie oraz pobieranie zdjęć z uwzględnieniem systemu ról i uprawnień.

Aplikacja została zaprojektowana z naciskiem na bezpieczeństwo danych oraz odporność na najczęstsze zagrożenia występujące w systemach webowych.

## Kluczowe funkcjonalności

- Rejestracja i logowanie użytkowników
- System ról:
  - użytkownik niezalogowany (dostęp do publicznej galerii)
  - użytkownik standardowy (limit do 5 zdjęć)
  - użytkownik premium (brak limitu zdjęć)
  - administrator (pełne zarządzanie systemem)
- Przesyłanie oraz zarządzanie zdjęciami
- Kontrola dostępu do zasobów

## Technologie

- Python (Flask)
- PostgreSQL
- SQLAlchemy (ORM)
- Pillow (obsługa obrazów)

## Bezpieczeństwo

W projekcie zaimplementowano mechanizmy ochrony przed kluczowymi zagrożeniami:

- **SQL Injection**  
  Zastosowanie ORM (SQLAlchemy) i zapytań parametryzowanych

- **Path Traversal**  
  Generowanie unikalnych nazw plików (UUID) oraz izolacja systemu plików

- **Brute Force**  
  Haszowanie haseł (bcrypt/PBKDF2) oraz ograniczenia prób logowania

- **Pixel Flood (DoS)**  
  Walidacja rozdzielczości obrazów przed ich przetwarzaniem

Celem projektu jest stworzenie skalowalnej i bezpiecznej aplikacji webowej zgodnej z dobrymi praktykami inżynierii oprogramowania oraz bezpieczeństwa aplikacji.