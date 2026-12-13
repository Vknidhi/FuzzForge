import requests

url = "http://127.0.0.1:5000/register"

payloads = [19, 10, -5, 0, 999999, "hello", None, []]

for payload in payloads:

    data = {"age": payload}

    response = requests.post(url, json=data, timeout=5)

    print("Payload:", payload)
    print("Status Code:", response.status_code)

    if response.status_code >= 500:
        print("[!] Potential bug detected")
    else:
        print("[-] No server error detected")

    print("-" * 40)