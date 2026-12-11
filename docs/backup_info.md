aws dynamodb list-backups \
  --region eu-north-1 \
  --backup-type USER \
  --query "BackupSummaries[?contains(BackupName, 'Disney-Full-')].[BackupName,BackupStatus,BackupSizeBytes]" \
  --output table

## Weryfikacja wykonanych backupów

Po utworzeniu kopii zapasowych wykorzystano AWS CLI do sprawdzenia ich statusu.

Polecenie `aws dynamodb list-backups` pozwala wyświetlić kopie zapasowe typu USER wraz z nazwą, statusem i rozmiarem.

Wszystkie pięć utworzonych backupów uzyskało status AVAILABLE.
