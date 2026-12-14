def analyze_response(payload, status_code, minimum, maximum):

    valid_input = (
        type(payload) is int
        and minimum <= payload <= maximum
    )

    if status_code >= 500:
        return "[!] Potential server bug"

    elif not valid_input and 200 <= status_code < 300:
        return "[!] Input validation flaw"

    elif valid_input and 200 <= status_code < 300:
        return "[+] Valid input accepted"

    elif not valid_input and status_code == 400:
        return "[+] Invalid input rejected"

    else:
        return "[?] Unexpected response - review required"