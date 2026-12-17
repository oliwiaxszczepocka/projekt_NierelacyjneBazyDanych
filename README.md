# Disney – Nierelacyjne bazy danych

Projekt uczelniany realizowany z wykorzystaniem **Amazon DynamoDB, Amazon S3 oraz Amazon Athena**.

## Struktura repozytorium

```text
projekt_NierelacyjneBazyDanych/
│
├── code/
│   ├── generate_data.py
│   └── upload_data.py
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
│   └── queries.md
│
├── reports/
│   └── project_summary.md
│
├── screenshots/
│   ├── export_s3/
│   └── queries/
│
└── README.md
```

## Zawartość folderów

| Folder | Zawartość |
|---|---|
| `code/` | Skrypty generowania i przesyłania danych |
| `docs/` | Instrukcje dotyczące AWS, backupów, PITR i S3 |
| `md/` | Zapytania PartiQL i Athena |
| `reports/` | Podsumowanie projektu |
| `screenshots/` | Zrzuty ekranu z wykonanych operacji |

## Projekt w liczbach

- 5 tabel DynamoDB
- 10 000 rekordów
- 6 indeksów GSI
- Region AWS: `eu-north-1` (Stockholm)
- Backup AWS Backup
- Point-in-Time Recovery (PITR)
- Eksport danych do Amazon S3
- Analiza danych w Amazon Athena

## Najważniejsze pliki

- `code/generate_data.py` – generowanie danych testowych.
- `code/upload_data.py` – przesyłanie danych do DynamoDB.
- `docs/backup.md` – backup i test odtwarzania.
- `docs/PointInTimeRecovery.md` – konfiguracja i test PITR.
- `docs/PITR_check.md` – sprawdzanie statusu PITR.
- `docs/s3_export.md` – eksport danych do S3.
- `docs/data-validation.md` – kontrola liczby rekordów.
- `md/queries.md` – zapytania PartiQL.
- `md/athena_queries.md` – zapytania analityczne Athena.
- `reports/project_summary.md` – podsumowanie realizacji projektu.
