# Raport końcowy – projekt Disney NoSQL

## 1. Cel projektu

Celem projektu było zaprojektowanie i wdrożenie nierelacyjnej bazy danych dla przykładowej platformy streamingowej Disney. Projekt obejmował utworzenie tabel w Amazon DynamoDB, wygenerowanie i załadowanie danych, utworzenie indeksów, wykonanie kopii zapasowych, eksport danych do Amazon S3 oraz analizę danych za pomocą Amazon Athena.

## 2. Wykorzystane usługi AWS

W projekcie wykorzystano:

- **Amazon DynamoDB** – nierelacyjna baza danych przechowująca dane platformy.
- **Amazon S3** – magazyn danych i miejsce przechowywania eksportów.
- **AWS Glue Data Catalog** – katalog metadanych wykorzystywany przez Athena.
- **Amazon Athena** – wykonywanie zapytań SQL na danych przechowywanych w S3.
- **AWS CloudShell** – środowisko do wykonywania poleceń AWS CLI i skryptów Python.

**Region AWS:** `eu-north-1` (Europe – Stockholm).

## 3. Baza danych Amazon DynamoDB

Utworzono pięć tabel:

| Tabela | Liczba rekordów |
|---|---:|
| accounts | 1000 |
| profiles | 2000 |
| Sessions | 1000 |
| PlaybackEvents | 4000 |
| MyList | 2000 |
| **Łącznie** | **10 000** |

Tabele przechowują informacje o kontach użytkowników, profilach, sesjach, zdarzeniach odtwarzania oraz listach zapisanych treści.

Dane zostały wygenerowane za pomocą skryptu `generate_data.py`, a następnie przesłane do DynamoDB przy użyciu `upload_data.py`.

## 4. Indeksy

W bazie utworzono indeksy wtórne (Global Secondary Indexes), które umożliwiają wyszukiwanie danych według dodatkowych atrybutów.

| Tabela | Indeksy |
|---|---|
| accounts | GSI_Email |
| profiles | GSI_AccountProfiles |
| Sessions | GSI_ByAccount, GSI_ByProfile |
| PlaybackEvents | GSI_ByContent |
| MyList | GSI_LastUpdated |

Wszystkie sześć utworzonych indeksów osiągnęło status `ACTIVE`.

## 5. Kopie zapasowe

Wykonano pełne kopie zapasowe pięciu tabel DynamoDB z wykorzystaniem funkcji On-demand Backup.

Kopie zostały utworzone pod nazwami rozpoczynającymi się od `Disney-Full-`.

Dodatkowo włączono Point-in-Time Recovery (PITR) dla wszystkich pięciu tabel. Funkcja umożliwia odzyskiwanie danych do wybranego momentu z dostępnego okresu odtwarzania.

PITR został skonfigurowany z okresem odzyskiwania wynoszącym 35 dni.

## 6. Eksport danych do Amazon S3

Utworzono bucket:

`disney-nosql-export-2026`

Wszystkie pięć tabel DynamoDB wyeksportowano do Amazon S3 w formacie DynamoDB JSON.

Zadania eksportu zakończyły się statusem `Completed`.

W buckecie utworzona została struktura `AWSDynamoDB/`, zawierająca katalogi eksportów oraz pliki danych i manifestów.

## 7. Analiza danych w Amazon Athena

Skonfigurowano bazę danych w AWS Glue Data Catalog:

`disney_nosql_catalog`

Dane wyeksportowane do S3 udostępniono w Amazon Athena.

Wykonano zapytania SQL obejmujące:

- weryfikację liczby rekordów;
- analizę odtworzeń według rodzaju treści;
- analizę odtworzeń ukończonych i nieukończonych;
- identyfikację 10 najpopularniejszych treści;
- identyfikację 10 najbardziej aktywnych profili.

Weryfikacja liczby rekordów potwierdziła łącznie 10 000 rekordów w pięciu tabelach.

Szczegółowe zapytania i zrzuty wyników znajdują się w pliku `md/athena_queries.md`.

## 8. Struktura repozytorium GitHub

Kod źródłowy, dokumentacja i wyniki prac zostały uporządkowane w repozytorium:

`projekt_NierelacyjneBazyDanych`

Główne katalogi:

- `code/` – skrypty Python wykorzystywane do generowania i przesyłania danych;
- `docs/` – dokumentacja konfiguracji i wykonanych operacji AWS;
- `md/` – dokumentacja Markdown, w tym kwerendy Athena;
- `screenshots/` – zrzuty ekranu dokumentujące realizację projektu;
- `reports/` – raporty podsumowujące projekt;
- `prompt/` – materiały związane z wykorzystanymi promptami.

## 9. Podsumowanie

W ramach projektu utworzono nierelacyjną bazę danych Disney w Amazon DynamoDB, wygenerowano i załadowano 10 000 rekordów oraz skonfigurowano sześć indeksów wtórnych.

Wykonano kopie zapasowe, skonfigurowano PITR, a dane wyeksportowano do Amazon S3. Następnie udostępniono je w Amazon Athena i przeprowadzono analizy z wykorzystaniem języka SQL.

Projekt pozwolił na praktyczne wykorzystanie usług AWS do przechowywania, zabezpieczania i analizowania danych pochodzących z nierelacyjnej bazy danych.

---

**Uwaga:** Raport opisuje wykonane dotychczas prace. Status realizacji poszczególnych wymagań należy potwierdzić na podstawie dokumentacji i wyników testów.