## Tworzenie pełnych kopii zapasowych DynamoDB

### Pierwsza próba – kopie typu USER

Na początku kopie zapasowe utworzono za pomocą polecenia AWS CLI `aws dynamodb create-backup`.

```bash
BACKUP_DATE=$(date -u +%Y%m%d-%H%M%S)

for table in accounts profiles Sessions PlaybackEvents MyList; do
  echo "Tworzenie backupu: $table"

  aws dynamodb create-backup \
    --table-name "$table" \
    --backup-name "Disney-Full-${table}-${BACKUP_DATE}" \
    --region eu-north-1
done
```

Kopie zostały utworzone i otrzymały status `Available`. W konsoli DynamoDB były oznaczone jako typ `USER`, a ich widoczny rozmiar wynosił `0 bytes`. Ze względu na brak widocznego rozmiaru zdecydowano się wykonać dodatkowe kopie za pomocą usługi AWS Backup.

### Poprawione rozwiązanie – AWS Backup

W celu utworzenia kopii zarządzanych przez AWS Backup wykorzystano funkcję **Create on-demand backup** w konsoli AWS Backup.

Podczas pierwszej próby wystąpił błąd związany z niewystarczającymi uprawnieniami roli IAM. Po ponowieniu operacji tworzenie kopii zakończyło się powodzeniem.

### Wynik

Wszystkie pięć kopii zakończyło się statusem `Available` i zostało oznaczonych typem `AWS_BACKUP`.

| Tabela | Status | Rozmiar |
|---|---|---:|
| accounts | Available | 120,3 KB |
| profiles | Available | 214,9 KB |
| Sessions | Available | 126,4 KB |
| PlaybackEvents | Available | 696 KB |
| MyList | Available | 264,8 KB |

### Test przywracania kopii

W celu sprawdzenia poprawności backupu wykonano test przywracania tabeli `accounts` do nowej tabeli `accounts-restore-test-awsbackup`.

Wyniki testu:
- Status przywracania: `Completed`
- Liczba odzyskanych rekordów: 1000
- Liczba przeskanowanych rekordów: 1000
- Efektywność skanowania: 100%

Po przeskanowaniu widać, że mamy 1000 rekordów tak jak być powinno, natomiast aws wyświetla 0 items i 0 bytes rozmiar. ("DynamoDB updates the following information approximately every six hours."). Test potwierdził, że kopia wykonana za pomocą AWS Backup umożliwia prawidłowe odtworzenie danych.

### Wniosek

W projekcie wykonano pełne kopie zapasowe pięciu tabel DynamoDB za pomocą AWS Backup. Wszystkie kopie uzyskały status `Available`, a ich rozmiary były widoczne w konsoli. Poprawność procesu dodatkowo potwierdzono poprzez test odtworzenia 1000 rekordów z tabeli `accounts`.


### Point-in-Time Recovery (PITR)

Dla tabeli `accounts` potwierdzono aktywność funkcji Point-in-Time Recovery (PITR).

W konsoli AWS widoczne były następujące informacje:
- Status: `On`
- Okres odzyskiwania: 35 dni
- Najwcześniejszy punkt odzyskiwania: 11 grudnia 2026 r.
- Najnowszy punkt odzyskiwania: 17 grudnia 2026 r.

PITR zapewnia ciągłą ochronę danych i możliwość przywrócenia tabeli do wybranego momentu z dostępnego okresu odzyskiwania.