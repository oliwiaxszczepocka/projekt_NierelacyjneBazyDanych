## 3. Weryfikacja liczby rekordów

W Amazon Athena wykonano zapytania SQL z wykorzystaniem funkcji `COUNT(*)`, aby sprawdzić liczbę rekordów w każdej z pięciu tabel.

### 3.1. Zapytania SQL

**Tabela PlaybackEvents**
```sql
SELECT COUNT(*)
FROM "disney_nosql_catalog"."data";
```

**Tabela MyList**
```sql
SELECT COUNT(*)
FROM "disney_nosql_catalog"."data_1b7fe40023fc05f4fab17d6faad6fd77";
```

**Tabela Sessions**
```sql
SELECT COUNT(*)
FROM "disney_nosql_catalog"."data_49e180f4d0ce548dab09f08c3cfb5360";
```

**Tabela profiles**
```sql
SELECT COUNT(*)
FROM "disney_nosql_catalog"."data_dccd5d6efee685937cc7336407af9592";
```

**Tabela accounts**
```sql
SELECT COUNT(*)
FROM "disney_nosql_catalog"."data_d9d6b4329d90c58995b17e6ac0478035";
```

### 3.2. Wyniki weryfikacji

| Tabela | Oczekiwana liczba rekordów | Wynik |
|---|---:|---:|
| accounts | 1000 | 1000 |
| profiles | 2000 | 2000 |
| Sessions | 1000 | 1000 |
| PlaybackEvents | 4000 | 4000 |
| MyList | 2000 | 2000 |
| **Łącznie** | **10 000** | **10 000** |

Wszystkie wyniki są zgodne z liczbą rekordów wygenerowanych przez skrypt `generate_data.py`.