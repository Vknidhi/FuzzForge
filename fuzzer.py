import requests
import time

from payload_generator import (
    generate_boundary_payloads,
    generate_type_payloads
)
from response_analyzer import analyze_response

url = "http://127.0.0.1:5000/register"

minimum = 18
maximum = 120

payloads = (
    generate_boundary_payloads(minimum, maximum)
    + generate_type_payloads()
)

total = 0
normal = 0
server_errors = 0
validation_flaws = 0
request_errors = 0
unexpected = 0

start_time = time.perf_counter()

print("========== FUZZFORGE v0.2 ==========")

for payload in payloads:

    total += 1
    data = {"age": payload}

    try:
        response = requests.post(
            url, json=data, timeout=5
        )

        result = analyze_response(
            payload,
            response.status_code,
            minimum,
            maximum
        )

        print("Payload:", repr(payload))
        print("Status Code:", response.status_code)
        print(result)

        if response.status_code >= 500:
            server_errors += 1

        elif result == "[!] Input validation flaw":
            validation_flaws += 1

        elif result.startswith("[+]"):
            normal += 1

        else:
            unexpected += 1

    except requests.exceptions.Timeout:
        request_errors += 1
        print("[!] Request timed out")

    except requests.exceptions.ConnectionError:
        request_errors += 1
        print("[!] Unable to connect to the API")
        print("[!] Scan stopped")
        break

    except requests.exceptions.RequestException as error:
        request_errors += 1
        print("[!] Request failed:", error)

    print("-" * 40)

end_time = time.perf_counter()

print("\n========== SCAN SUMMARY ==========")

print("Total requests attempted:", total)
print("Normal responses:", normal)
print("Server errors:", server_errors)
print("Validation flaws:", validation_flaws)
print("Unexpected responses:", unexpected)
print("Request errors:", request_errors)
print("Total findings:", server_errors + validation_flaws)
print("Untested payloads:", len(payloads) - total)
print(f"Execution time: {end_time - start_time:.2f} seconds")