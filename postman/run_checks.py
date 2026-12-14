"""
Runs the same requests as restful-booker.postman_collection.json, using Python requests,
and writes what actually happened to api-run-results.md.

Usage:
    pip install requests
    python run_checks.py
"""

from datetime import datetime
from pathlib import Path

import requests

BASE_URL = "https://restful-booker.herokuapp.com"
HEADERS = {"Content-Type": "application/json", "Accept": "application/json"}
TIMEOUT = 30

# Same values the Postman collection uses
ADMIN = {"username": "admin", "password": "password123"}
NEW_BOOKING = {
    "firstname": "Saud",
    "lastname": "Kagadi",
    "totalprice": 1500,
    "depositpaid": True,
    "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-12"},
    "additionalneeds": "Breakfast",
}
UPDATED_BOOKING = dict(NEW_BOOKING, firstname="Saud Zubair", totalprice=1800)
PATCH_BODY = {"additionalneeds": "Late checkout"}
NONEXISTENT_ID = 99999999

results = []  # one entry per request


def record(name, method, url, response, checks):
    """checks is a list of (description, passed) pairs."""
    body = response.text if response is not None else ""
    results.append({
        "name": name,
        "method": method,
        "url": url,
        "status": response.status_code if response is not None else "no response",
        "time_ms": int(response.elapsed.total_seconds() * 1000) if response is not None else 0,
        "body": body[:300],
        "checks": checks,
    })


def is_json(response):
    try:
        response.json()
        return True
    except ValueError:
        return False


def main():
    token = None
    booking_id = None

    # 1. Health check
    url = f"{BASE_URL}/ping"
    r = requests.get(url, timeout=TIMEOUT)
    record("01 Health check", "GET", url, r, [
        ("Status code is 201 (documented for /ping)", r.status_code == 201),
    ])

    # 2. Create token
    url = f"{BASE_URL}/auth"
    r = requests.post(url, json=ADMIN, headers=HEADERS, timeout=TIMEOUT)
    token = r.json().get("token") if is_json(r) else None
    record("02 Create token", "POST", url, r, [
        ("Status code is 200", r.status_code == 200),
        ("Response has a non-empty token", bool(token)),
    ])

    # 3. Get all booking ids
    url = f"{BASE_URL}/booking"
    r = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
    data = r.json() if is_json(r) else None
    record("03 Get all bookings", "GET", url, r, [
        ("Status code is 200", r.status_code == 200),
        ("Response is a list", isinstance(data, list)),
        ("Every item has a bookingid", isinstance(data, list) and all("bookingid" in b for b in data)),
    ])

    # 4. Create booking
    url = f"{BASE_URL}/booking"
    r = requests.post(url, json=NEW_BOOKING, headers=HEADERS, timeout=TIMEOUT)
    data = r.json() if is_json(r) else {}
    booking_id = data.get("bookingid")
    record("04 Create booking", "POST", url, r, [
        ("Status code is 200", r.status_code == 200),
        ("Response has a bookingid", booking_id is not None),
        ("Returned booking matches what was sent", data.get("booking") == NEW_BOOKING),
    ])

    # 5. Get the booking we just created
    url = f"{BASE_URL}/booking/{booking_id}"
    r = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
    data = r.json() if is_json(r) else {}
    record("05 Get booking by id", "GET", url, r, [
        ("Status code is 200", r.status_code == 200),
        ("firstname is Saud", data.get("firstname") == "Saud"),
        ("totalprice is 1500", data.get("totalprice") == 1500),
    ])

    # 6. Full update with token cookie
    url = f"{BASE_URL}/booking/{booking_id}"
    r = requests.put(url, json=UPDATED_BOOKING, headers=HEADERS,
                     cookies={"token": token}, timeout=TIMEOUT)
    data = r.json() if is_json(r) else {}
    record("06 Update booking (PUT)", "PUT", url, r, [
        ("Status code is 200", r.status_code == 200),
        ("firstname updated to 'Saud Zubair'", data.get("firstname") == "Saud Zubair"),
        ("totalprice updated to 1800", data.get("totalprice") == 1800),
    ])

    # 7. Partial update
    url = f"{BASE_URL}/booking/{booking_id}"
    r = requests.patch(url, json=PATCH_BODY, headers=HEADERS,
                       cookies={"token": token}, timeout=TIMEOUT)
    data = r.json() if is_json(r) else {}
    record("07 Partial update (PATCH)", "PATCH", url, r, [
        ("Status code is 200", r.status_code == 200),
        ("additionalneeds changed", data.get("additionalneeds") == "Late checkout"),
        ("Other fields kept (firstname still 'Saud Zubair')", data.get("firstname") == "Saud Zubair"),
    ])

    # 8. Negative: PUT without a token
    url = f"{BASE_URL}/booking/{booking_id}"
    r = requests.put(url, json=NEW_BOOKING, headers=HEADERS, timeout=TIMEOUT)
    record("08 NEGATIVE Update without token", "PUT", url, r, [
        ("Status code is 403 Forbidden", r.status_code == 403),
    ])

    # 9. Negative: GET a booking id that does not exist
    url = f"{BASE_URL}/booking/{NONEXISTENT_ID}"
    r = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
    record("09 NEGATIVE Get nonexistent booking", "GET", url, r, [
        ("Status code is 404", r.status_code == 404),
    ])

    # 10. Negative: wrong password should be rejected
    url = f"{BASE_URL}/auth"
    r = requests.post(url, json={"username": "admin", "password": "wrong"},
                      headers=HEADERS, timeout=TIMEOUT)
    data = r.json() if is_json(r) else {}
    record("10 NEGATIVE Create token with wrong password", "POST", url, r, [
        ("Status code is 401 Unauthorized", r.status_code == 401),
        ("No token is returned", "token" not in data),
    ])

    # 11. Negative: create booking with required fields missing
    url = f"{BASE_URL}/booking"
    r = requests.post(url, json={"firstname": "OnlyFirstName"}, headers=HEADERS, timeout=TIMEOUT)
    record("11 NEGATIVE Create booking with missing fields", "POST", url, r, [
        ("Status code is 400 Bad Request", r.status_code == 400),
    ])

    # 12. Delete the booking
    url = f"{BASE_URL}/booking/{booking_id}"
    r = requests.delete(url, headers=HEADERS, cookies={"token": token}, timeout=TIMEOUT)
    record("12 Delete booking", "DELETE", url, r, [
        ("Status code is 201 (documented in API docs)", r.status_code == 201),
        ("Status code is 200 or 204 (usual REST convention)", r.status_code in (200, 204)),
    ])

    # 13. Confirm it is gone
    url = f"{BASE_URL}/booking/{booking_id}"
    r = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
    record("13 Get deleted booking", "GET", url, r, [
        ("Status code is 404", r.status_code == 404),
    ])

    write_report()


def write_report():
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    total = sum(len(x["checks"]) for x in results)
    passed = sum(1 for x in results for _, ok in x["checks"] if ok)

    lines = [
        "# Restful Booker API run results",
        "",
        f"- **Date/time of run:** {now} (local time, IST)",
        f"- **Base URL:** {BASE_URL}",
        "- **Tool:** `postman/run_checks.py` (Python `requests`), same requests as the Postman collection",
        f"- **Checks:** {passed} passed, {total - passed} failed, {total} total",
        "",
        "This file is generated by the script. Nothing here is typed by hand.",
        "",
        "## Summary",
        "",
        "| # | Request | Status code | Checks passed |",
        "|---|---------|-------------|---------------|",
    ]
    for x in results:
        ok = sum(1 for _, p in x["checks"] if p)
        lines.append(f"| {x['name'][:2]} | `{x['method']} {x['url'].replace(BASE_URL, '')}` "
                     f"| {x['status']} | {ok}/{len(x['checks'])} |")

    lines += ["", "## Details", ""]
    for x in results:
        lines.append(f"### {x['name']}")
        lines.append("")
        lines.append(f"- Request: `{x['method']} {x['url']}`")
        lines.append(f"- Status code: **{x['status']}** ({x['time_ms']} ms)")
        body = x["body"].replace("\n", " ").replace("|", "/")
        lines.append(f"- Response body (first 300 chars): `{body}`")
        lines.append("")
        for desc, ok in x["checks"]:
            lines.append(f"- [{'PASS' if ok else 'FAIL'}] {desc}")
        lines.append("")

    out = Path(__file__).with_name("api-run-results.md")
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"{passed}/{total} checks passed. Report written to {out}")


if __name__ == "__main__":
    main()
