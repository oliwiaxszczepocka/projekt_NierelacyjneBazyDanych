# Amazon Athena – kwerendy SQL

Baza danych: `disney_nosql_catalog`

Tabela: `data`

## 1. Filmy i seriale – liczba odtworzeń

Zapytanie sprawdza, ile razy użytkownicy oglądali filmy (`MOV`), seriale (`SER`) oraz pozostałe treści.

```sql
SELECT
    CASE
        WHEN substr(item.contentid.s, 1, 3) = 'MOV' THEN 'Film'
        WHEN substr(item.contentid.s, 1, 3) = 'SER' THEN 'Serial'
        ELSE 'Inne'
    END AS typ_tresci,
    COUNT(*) AS liczba_odtworzen
FROM "disney_nosql_catalog"."data"
GROUP BY 1
ORDER BY liczba_odtworzen DESC;
```

![Liczba odtworzeń według rodzaju treści](image.png)

## 2. Ukończone i nieukończone odtworzenia

Zapytanie sprawdza, ile odtworzeń zakończyło się ukończeniem treści.

```sql
SELECT
    item.completed.bool AS ukonczono,
    COUNT(*) AS liczba_odtworzen
FROM "disney_nosql_catalog"."data"
GROUP BY item.completed.bool
ORDER BY liczba_odtworzen DESC;
```

![Odtworzenia według statusu ukończenia](image-1.png)

## 3. Najpopularniejsze treści – TOP 10

Zapytanie wskazuje treści z największą liczbą odtworzeń oraz liczbę odtworzeń ukończonych.

```sql
SELECT
    item.contentid.s AS content_id,
    COUNT(*) AS liczba_odtworzen,
    SUM(
        CASE
            WHEN item.completed.bool = true THEN 1
            ELSE 0
        END
    ) AS ukonczone_odtworzenia
FROM "disney_nosql_catalog"."data"
GROUP BY item.contentid.s
ORDER BY liczba_odtworzen DESC
LIMIT 10;
```

![Najpopularniejsze treści](image-2.png)

## 4. Aktywność profili – TOP 10

Zapytanie wskazuje profile, które najczęściej korzystają z platformy. Dodatkowo obliczana jest liczba ukończonych odtworzeń dla każdego profilu.

```sql
SELECT
    item.profileid.s AS profile_id,
    COUNT(*) AS liczba_odtworzen,
    SUM(
        CASE
            WHEN item.completed.bool = true THEN 1
            ELSE 0
        END
    ) AS ukonczone
FROM "disney_nosql_catalog"."data"
GROUP BY item.profileid.s
ORDER BY liczba_odtworzen DESC
LIMIT 10;
```

![Aktywność profili](image-3.png)