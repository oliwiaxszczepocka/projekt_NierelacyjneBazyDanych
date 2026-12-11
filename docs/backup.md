BACKUP_DATE=$(date -u +%Y%m%d-%H%M%S)

for table in accounts profiles Sessions PlaybackEvents MyList; do
  echo "Tworzenie backupu: $table"

  aws dynamodb create-backup \
    --table-name "$table" \
    --backup-name "Disney-Full-${table}-${BACKUP_DATE}" \
    --region eu-north-1
done