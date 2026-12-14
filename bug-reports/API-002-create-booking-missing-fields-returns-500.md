# API-002: POST /booking with missing fields returns 500 Internal Server Error

| Field | Value |
|---|---|
| **Bug ID** | API-002 |
| **Title** | POST /booking crashes with 500 instead of returning 400 when required fields are missing |
| **Reported by** | MD Saud Zubair Kagadi |
| **Date** | 14 December 2026 |
| **Environment** | https://restful-booker.herokuapp.com, Python 3.13 + `requests`, Windows 11 |
| **Severity** | Medium |
| **Priority** | P2 |
| **Related check** | Request 11 in [api-run-results.md](../postman/api-run-results.md) |
| **Status** | Open |

## Preconditions
None. The endpoint is public.

## Steps to reproduce
1. Send `POST https://restful-booker.herokuapp.com/booking`
2. Headers: `Content-Type: application/json`, `Accept: application/json`
3. Body with only one field:
   ```json
   { "firstname": "OnlyFirstName" }
   ```

## Expected result
Status code `400 Bad Request` with a message saying which fields are missing (`lastname`, `totalprice`, `depositpaid`, `bookingdates`).

## Actual result
Status code `500` with body `Internal Server Error`. No hint about what was wrong with the request.

## Screenshot / evidence
Saved output of the run: [api-run-results.md](../postman/api-run-results.md) (section "11 NEGATIVE Create booking with missing fields").

## Notes
- 500 means the server itself failed. Bad input from the user should be caught by validation and answered with 400.
- Without a clear error message, the person calling the API cannot tell what to fix.
