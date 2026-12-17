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

Kopie zostały utworzone, jednak w konsoli DynamoDB były oznaczone jako typ `USER`, a ich widoczny rozmiar wynosił 0 bytes. Nie uznano ich więc za końcowe, potwierdzone rozwiązanie pełnego backupu.

### Poprawione rozwiązanie – AWS Backup

W celu uzyskania kopii zarządzanych przez AWS Backup utworzono kopie zapasowe tabel za pomocą funkcji **Create on-demand backup** w AWS Backup.

### Wynik

Wszystkie pięć kopii zakończyło się statusem `Available` i zostało oznaczonych typem `AWS_BACKUP`.

| Tabela | Status | Rozmiar |
|---|---|---:|
| accounts | Available | 120,3 KB |
| profiles | Available | 214,9 KB |
| Sessions | Available | 126,4 KB |
| PlaybackEvents | Available | 696 KB |
| MyList | Available | 264,8 KB |

**Wniosek:** początkowe podejście zastąpiono kopiami utworzonymi przez AWS Backup, których status i rozmiar potwierdzono w konsoli AWS.