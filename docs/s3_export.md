# Eksport danych z DynamoDB do Amazon S3

## 1. Cel

Celem było przeniesienie danych z pięciu tabel bazy NoSQL Disney w Amazon DynamoDB do usługi Amazon S3, aby umożliwić ich dalszą analizę, między innymi za pomocą Amazon Athena.

## 2. Przygotowanie bucketa S3

W konsoli AWS utworzono bucket:
- **Nazwa:** `disney-nosql-export-2026`
- **Region:** `eu-north-1` (Europe – Stockholm)
- **Klasa pamięci:** S3 Standard
- **Szyfrowanie:** SSE-S3
- **Block Public Access:** włączone
- **Versioning:** wyłączone

## 3. Eksport danych

Eksport wykonano bezpośrednio przez AWS Management Console.

Dla każdej tabeli DynamoDB:
1. Otworzono usługę **DynamoDB**.
2. Przejściem do sekcji **Tables** wybrano odpowiednią tabelę.
3. Otworzono zakładkę **Exports to S3**.
4. Uruchomiono eksport do Amazon S3.
5. Wybrano eksport z wykorzystaniem Point-in-Time Export.
6. Jako punkt eksportu wskazano **Current time**.
7. Wybrano format **DynamoDB JSON**.
8. Wskazano bucket `disney-nosql-export-2026`.
9. Zastosowano szyfrowanie SSE-S3.

Operację powtórzono dla wszystkich pięciu tabel.

## 4. Wyniki

| Tabela | Status eksportu |
|---|---|
| accounts | Completed |
| profiles | Completed |
| Sessions | Completed |
| PlaybackEvents | Completed |
| MyList | Completed |

Wszystkie pięć zadań eksportu zakończyło się powodzeniem.

## 5. Weryfikacja w Amazon S3

Po zakończeniu eksportów otwarto bucket `disney-nosql-export-2026` w konsoli Amazon S3.

W jego zawartości pojawił się folder `AWSDynamoDB/`, w którym znajdowały się foldery odpowiadające wykonanym eksportom.

## 6. Wniosek

Dane ze wszystkich pięciu tabel DynamoDB zostały poprawnie wyeksportowane do Amazon S3. Operacja zakończyła się statusem `Completed` dla każdego eksportu.

Przygotowane dane mogą zostać wykorzystane w dalszej analizie za pomocą Amazon Athena.