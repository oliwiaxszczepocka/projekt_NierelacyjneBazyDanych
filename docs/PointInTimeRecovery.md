for table in accounts profiles Sessions PlaybackEvents MyList; do
  echo "Włączanie PITR: $table"
  aws dynamodb update-continuous-backups \
    --table-name "$table" \
    --point-in-time-recovery-specification PointInTimeRecoveryEnabled=true \
    --region eu-north-1
done