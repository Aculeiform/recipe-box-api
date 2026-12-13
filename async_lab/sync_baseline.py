import httpx
import time

# 1 call
start = time.perf_counter()

for i in range(1):
    response = httpx.get("http://127.0.0.1:5001/nutrition/eggs")

elapsed = time.perf_counter() - start
print(f"Calls: 1, elapsed: {elapsed:.4f} seconds")

# 3 calls
start = time.perf_counter()

for i in range(3):
    response = httpx.get("http://127.0.0.1:5001/nutrition/eggs")

elapsed = time.perf_counter() - start
print(f"Calls: 3, elapsed: {elapsed:.4f} seconds")

# 5 calls
start = time.perf_counter()

for i in range(5):
    response = httpx.get("http://127.0.0.1:5001/nutrition/eggs")

elapsed = time.perf_counter() - start
print(f"Calls: 5, elapsed: {elapsed:.4f} seconds")