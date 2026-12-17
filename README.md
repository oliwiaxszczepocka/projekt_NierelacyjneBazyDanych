# Disney – nierelacyjna baza danych NoSQL

## 1. Opis projektu

Projekt przedstawia implementację przykładowej bazy danych dla platformy streamingowej Disney z wykorzystaniem usług Amazon Web Services (AWS).

Głównym celem było zaprojektowanie nierelacyjnej bazy danych, wygenerowanie danych testowych, ich przechowywanie, zabezpieczenie poprzez kopie zapasowe oraz przeprowadzenie analizy danych.

## 2. Wykorzystane technologie i usługi

- **Python** – generowanie danych i ich przesyłanie do bazy.
- **Amazon DynamoDB** – nierelacyjna baza danych.
- **Amazon S3** – przechowywanie eksportów danych.
- **AWS Backup** – tworzenie pełnych kopii zapasowych.
- **Point-in-Time Recovery (PITR)** – ciągła ochrona danych i możliwość odtwarzania do wybranego momentu.
- **AWS Glue Data Catalog** – katalog metadanych.
- **Amazon Athena** – wykonywanie zapytań SQL.
- **AWS CloudShell** – wykonywanie skryptów i poleceń AWS CLI.
- **GitHub** – przechowywanie kodu i dokumentacji projektu.

**Region AWS:** `eu-north-1` (Europe – Stockholm).

## 3. Struktura bazy danych

W projekcie utworzono pięć tabel Amazon DynamoDB:

| Tabela | Liczba rekordów | Opis |
|---|---:|---|
| accounts | 1000 | Konta użytkowników |
| profiles | 2000 | Profile użytkowników |
| Sessions | 1000 | Sesje użytkowników |
| PlaybackEvents | 4000 | Zdarzenia odtwarzania |
| MyList | 2000 | Listy zapisanych treści |
| **Łącznie** | **10 000** | |

Utworzono również sześć indeksów wtórnych Global Secondary Indexes (GSI), umożliwiających wyszukiwanie danych według dodatkowych atrybutów.

## 4. Generowanie i przesyłanie danych

Dane zostały wygenerowane za pomocą skryptu `generate_data.py`, a następnie przesłane do Amazon DynamoDB przy użyciu `upload_data.py`.

Oba skrypty znajdują się w katalogu `code/`.

## 5. Kopie zapasowe

Wykonano pełne kopie zapasowe pięciu tabel z wykorzystaniem AWS Backup.

Dodatkowo włączono Point-in-Time Recovery (PITR) dla wszystkich pięciu tabel. Status funkcji zweryfikowano za pomocą AWS CLI.

Wykonano również test odtwarzania danych z tabeli `accounts`.

Szczegóły znajdują się w katalogu `docs/`.

## 6. Eksport danych do Amazon S3

Dane ze wszystkich pięciu tabel wyeksportowano do bucketa:

`disney-nosql-export-2026`

Eksport wykonano z poziomu AWS Management Console w formacie DynamoDB JSON. Wszystkie zadania zakończyły się statusem `Completed`.

## 7. Analiza danych w Amazon Athena

Dane wyeksportowane do S3 udostępniono w Amazon Athena za pośrednictwem AWS Glue Data Catalog.

Wykonano zapytania SQL dotyczące:
- liczby rekordów w tabelach;
- liczby odtworzeń według rodzaju treści;
- ukończonych i nieukończonych odtworzeń;
- najpopularniejszych treści;
- najbardziej aktywnych profili.

Zapytania i zrzuty wyników znajdują się w `md/athena_queries.md`.

## 8. Struktura repozytorium

```text
projekt_NierelacyjneBazyDanych/
│
├── code/
│   ├── generate_data.py
│   ├── upload_data.py
│   └── README.md
│
├── docs/
│   ├── backup.md
│   ├── data-validation.md
│   ├── PITR_check.md
│   ├── PointInTimeRecovery.md
│   └── s3_export.md
│
├── md/
│   ├── athena_queries.md
│   ├── queries.md
│   └── screenshots/
│
├── prompt/
├── reports/
│   └── project_summary.md
│
├── screenshots/
│   ├── export_s3/
│   └── queries/
│
└── README.md
```

## 9. Uruchomienie skryptów

Do wygenerowania danych:

```bash
python generate_data.py
```

Do przesłania danych do DynamoDB:

```bash
python upload_data.py
```

Skrypty wymagają odpowiednio skonfigurowanego środowiska Python, biblioteki `boto3` oraz dostępu do AWS.

## 10. Podsumowanie

Projekt obejmuje utworzenie i zasilenie nierelacyjnej bazy danych Amazon DynamoDB, konfigurację indeksów, wykonanie kopii zapasowych, eksport danych do Amazon S3 oraz analizę danych za pomocą Amazon Athena.

Repozytorium zawiera kod źródłowy, dokumentację techniczną, zapytania SQL, zrzuty ekranu oraz raport podsumowujący realizację projektu.