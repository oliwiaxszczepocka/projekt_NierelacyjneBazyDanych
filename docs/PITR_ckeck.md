for table in accounts profiles Sessions PlaybackEvents MyList; do
  echo "===== $table ====="
  aws dynamodb describe-continuous-backups \
    --table-name "$table" \
    --region eu-north-1 \
    --query "ContinuousBackupsDescription.PointInTimeRecoveryDescription.PointInTimeRecoveryStatus" \
    --output text
done