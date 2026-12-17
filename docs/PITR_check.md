for table in accounts profiles Sessions PlaybackEvents MyList; do
  echo "===== $table ====="
  aws dynamodb describe-continuous-backups \
    --table-name "$table" \
    --region eu-north-1 \
    --query "ContinuousBackupsDescription.PointInTimeRecoveryDescription.PointInTimeRecoveryStatus" \
    --output text
done

===== accounts =====
ENABLED
===== profiles =====
ENABLED
===== Sessions =====
ENABLED
===== PlaybackEvents =====
ENABLED
===== MyList =====
ENABLED


## Test działania Point-in-Time Recovery (PITR)

W celu sprawdzenia poprawności działania mechanizmu PITR wykonano test przywracania tabeli `accounts`.

### Przebieg testu

1. W konsoli AWS DynamoDB wybrano tabelę `accounts`.
2. Przejściem do zakładki **Backups** sprawdzono, że Point-in-Time Recovery ma status `On`, a okres odzyskiwania wynosi 35 dni.
3. Uruchomiono operację **Restore to a point in time**, wybierając najnowszy dostępny punkt odzyskiwania.
4. Dane odtworzono do nowej tabeli o nazwie `accounts-pitr-test`. Oryginalna tabela `accounts` pozostała bez zmian.
5. Po zakończeniu przywracania nowa tabela była dostępna w DynamoDB.
6. Wykonano operację **Scan**, która zwróciła pierwsze 50 rekordów zawierających dane.

### Wynik testu

Test zakończył się powodzeniem. Tabela `accounts-pitr-test` została utworzona, a odtworzone rekordy są dostępne do odczytu.

**Wniosek:** mechanizm PITR działa poprawnie i umożliwia przywrócenie danych tabeli DynamoDB do nowej tabeli na podstawie wybranego punktu w czasie.