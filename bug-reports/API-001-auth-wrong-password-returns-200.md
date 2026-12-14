# API-001: POST /auth returns 200 OK for a wrong password

| Field | Value |
|---|---|
| **Bug ID** | API-001 |
| **Title** | POST /auth returns 200 OK instead of 401 when the password is wrong |
| **Reported by** | MD Saud Zubair Kagadi |
| **Date** | 14 December 2026 |
| **Environment** | https://restful-booker.herokuapp.com, Python 3.13 + `requests`, Windows 11 |
| **Severity** | Medium |
| **Priority** | P2 |
| **Related check** | Request 10 in [api-run-results.md](../postman/api-run-results.md) |
| **Status** | Open |

## Preconditions
None. The endpoint is public.

## Steps to reproduce
1. Send `POST https://restful-booker.herokuapp.com/auth`
2. Header: `Content-Type: application/json`
3. Body:
   ```json
   { "username": "admin", "password": "wrong" }
   ```

## Expected result
Status code `401 Unauthorized`, and no token in the response.

## Actual result
Status code `200 OK` with body:
```json
{"reason":"Bad credentials"}
```
No token is returned (that part is correct).

## Screenshot / evidence
Saved output of the run: [api-run-results.md](../postman/api-run-results.md) (section "10 NEGATIVE Create token with wrong password").

## Notes
- A client that only checks the status code will think login worked. It has to read the body to find out it failed.
- 200 means "success". A failed login should use a 4xx code.
