cat > upload_data.py <<'PY'
import json
import boto3
from pathlib import Path

REGION = "eu-north-1"
DATA_DIR = Path("generated_data")

TABLES = {
    "accounts": {
        "file": "accounts.json",
        "keys": ["AccountID"],
        "count": 1000,
        "required": ["Email"]
    },
    "profiles": {
        "file": "profiles.json",
        "keys": ["ProfileID"],
        "count": 2000,
        "required": ["AccountID"]
    },
    "Sessions": {
        "file": "Sessions.json",
        "keys": ["SessionID"],
        "count": 1000,
        "required": ["AccountID", "ProfileID", "ExpiresAt"]
    },
    "PlaybackEvents": {
        "file": "PlaybackEvents.json",
        "keys": ["ProfileID", "WatchedAt"],
        "count": 4000,
        "required": ["ContentID", "AccountID"]
    },
    "MyList": {
        "file": "MyList.json",
        "keys": ["ProfileID", "ContentID"],
        "count": 2000,
        "required": ["UpdatedAt"]
    }
}

# Najpierw walidacja wszystkich plików
datasets = {}
total = 0

for table_name, config in TABLES.items():
    path = DATA_DIR / config["file"]

    with open(path, encoding="utf-8") as f:
        items = json.load(f)

    if len(items) != config["count"]:
        raise ValueError(
            f"{table_name}: oczekiwano {config['count']}, "
            f"jest {len(items)}"
        )

    seen = set()

    for i, item in enumerate(items):
        for key in config["keys"] + config["required"]:
            if key not in item:
                raise ValueError(
                    f"{table_name}, rekord {i}: brak pola {key}"
                )

        key_tuple = tuple(item[k] for k in config["keys"])

        if key_tuple in seen:
            raise ValueError(
                f"{table_name}: powtórzony klucz {key_tuple}"
            )

        seen.add(key_tuple)

    datasets[table_name] = items
    total += len(items)
    print(f"OK: {table_name} - {len(items)} rekordów")

print(f"\nWalidacja zakończona. Łącznie: {total}")

# Zapis do DynamoDB
dynamodb = boto3.resource("dynamodb", region_name=REGION)

for table_name, items in datasets.items():
    table = dynamodb.Table(table_name)

    with table.batch_writer() as batch:
        for item in items:
            batch.put_item(Item=item)

    print(f"WYSŁANO: {table_name} - {len(items)} rekordów")

print("\nZAKOŃCZONO WYSYŁANIE DANYCH!")
print(f"Łącznie wysłano: {total} rekordów.")
PY

python upload_data.py