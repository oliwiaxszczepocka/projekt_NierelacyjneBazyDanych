aws dynamodb list-backups \
  --region eu-north-1 \
  --backup-type USER \
  --query "BackupSummaries[?contains(BackupName, 'Disney-Full-')].[BackupName,BackupStatus,BackupSizeBytes]" \
  --output table