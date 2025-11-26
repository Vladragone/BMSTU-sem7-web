import requests
from collections import Counter

URL = "http://localhost/api/v1/faqs"
ATTEMPTS = 100

stats = Counter()

for i in range(1, ATTEMPTS + 1):
    r = requests.get(URL, allow_redirects=False)
    backend = r.headers.get("X-Backend", "NO_BACKEND")
    stats[backend] += 1
    print(i, backend)
print("\nStatistics:")
for backend, count in stats.items():
    percent = count / ATTEMPTS * 100
    print(f"{backend}: {count}%)")
