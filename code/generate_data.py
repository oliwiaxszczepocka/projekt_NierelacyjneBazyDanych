
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

random.seed(42)

OUT = Path("generated_data")
OUT.mkdir(exist_ok=True)

now = datetime.now(timezone.utc)

accounts = []
profiles = []
sessions = []
playback_events = []
my_list = []

countries = ["PL", "US", "GB", "DE", "FR", "ES"]
languages = ["pl", "en", "de", "fr", "es"]
ratings = ["7+", "12+", "16+", "18+"]
devices = ["iPhone", "Android", "AppleTV", "SmartTV", "Web", "Tablet"]
regions = ["eu-north-1", "eu-central-1", "us-east-1"]

content_ids = [
    "MOV#frozen2", "MOV#insideout2", "MOV#avatar",
    "SER#bluey", "SER#ahsoka", "SER#loki",
    "EP#ahsoka_s01e03", "EP#loki_s02e01",
    "MOV#toy_story", "SER#mandalorian"
]

# 1. ACCOUNTS: 1000
for i in range(1, 1001):
    accounts.append({
        "AccountID": f"ACC#{i:04d}",
        "Email": f"user{i}@example.test",
        "FullName": f"User {i}",
        "Country": random.choice(countries),
        "CreatedAt": (now - timedelta(days=random.randint(1, 1500))).isoformat(),
        "Status": random.choice(["ACTIVE", "ACTIVE", "ACTIVE", "PAST_DUE"])
    })

# 2. PROFILES: 2000 (2 profiles per account)
for i in range(1, 2001):
    account_number = (i + 1) // 2
    profiles.append({
        "ProfileID": f"PROF#{i:04d}",
        "AccountID": f"ACC#{account_number:04d}",
        "DisplayName": f"Profile {i}",
        "MaturityRating": random.choice(ratings),
        "Language": random.choice(languages),
        "Avatar": random.choice(["mickey_02", "stitch_01", "simba_03", "elsa_01"]),
        "KidsMode": random.choice([True, False])
    })

# 3. SESSIONS: 1000
for i in range(1, 1001):
    profile_number = random.randint(1, 2000)
    account_number = (profile_number + 1) // 2
    issued = now - timedelta(days=random.randint(0, 30))
    expires = now + timedelta(days=random.randint(1, 30))

    sessions.append({
        "SessionID": f"SESS#{i:05d}",
        "AccountID": f"ACC#{account_number:04d}",
        "ProfileID": f"PROF#{profile_number:04d}",
        "DeviceID": f"{random.choice(devices)}-{i:04d}",
        "IssuedAt": issued.isoformat(),
        "ExpiresAt": int(expires.timestamp()),
        "IP": f"192.0.2.{(i % 254) + 1}",
        "Region": random.choice(regions)
    })

# 4. PLAYBACKEVENTS: 4000
for i in range(1, 4001):
    profile_number = random.randint(1, 2000)
    account_number = (profile_number + 1) // 2
    watched = now - timedelta(
        days=random.randint(0, 730),
        seconds=i
    )
    duration = random.randint(1200, 9000)
    position = random.randint(0, duration)

    playback_events.append({
        "ProfileID": f"PROF#{profile_number:04d}",
        "WatchedAt": watched.isoformat(),
        "AccountID": f"ACC#{account_number:04d}",
        "ContentID": random.choice(content_ids),
        "ContentType": random.choice(["MOVIE", "EPISODE"]),
        "PositionSeconds": position,
        "DurationSeconds": duration,
        "Completed": position >= duration * 0.9,
        "DeviceID": random.choice(devices)
    })

# 5. MYLIST: 2000 (1 item per profile)
for i in range(1, 2001):
    added = now - timedelta(days=random.randint(0, 730))
    updated = added + timedelta(days=random.randint(0, 30))

    my_list.append({
        "ProfileID": f"PROF#{i:04d}",
        "ContentID": f"CONTENT#{i:05d}",
        "AddedAt": added.isoformat(),
        "UpdatedAt": updated.isoformat(),
        "Notes": random.choice(["Favorite", "Watch later", "Recommended", ""])
    })

datasets = {
    "accounts": accounts,
    "profiles": profiles,
    "Sessions": sessions,
    "PlaybackEvents": playback_events,
    "MyList": my_list
}

for table_name, items in datasets.items():
    path = OUT / f"{table_name}.json"
    with path.open("w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)

    print(f"{table_name}: {len(items)} rekordów -> {path}")

print("-" * 40)
print(f"ŁĄCZNIE: {sum(len(items) for items in datasets.values())} rekordów")
print("Pliki JSON zostały wygenerowane.")
