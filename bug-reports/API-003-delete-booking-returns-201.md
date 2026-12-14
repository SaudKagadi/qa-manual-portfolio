# API-003: DELETE /booking/:id returns 201 Created

| Field | Value |
|---|---|
| **Bug ID** | API-003 |
| **Title** | Successful DELETE returns 201 Created instead of 200 OK or 204 No Content |
| **Reported by** | MD Saud Zubair Kagadi |
| **Date** | 14 December 2026 |
| **Environment** | https://restful-booker.herokuapp.com, Python 3.13 + `requests`, Windows 11 |
| **Severity** | Low |
| **Priority** | P3 |
| **Related check** | Request 12 in [api-run-results.md](../postman/api-run-results.md) |
| **Status** | Open |

## Preconditions
- A booking exists (created with `POST /booking`; in my run it was id 1013).
- A valid token from `POST /auth`.

## Steps to reproduce
1. Send `DELETE https://restful-booker.herokuapp.com/booking/<id>`
2. Header: `Cookie: token=<token>`
3. Send `GET https://restful-booker.herokuapp.com/booking/<id>` to confirm it is gone.

## Expected result
Status `200 OK` or `204 No Content`, which are the usual codes for a successful delete.

## Actual result
Status `201` with body `Created`. The booking is really deleted: the follow-up GET returns `404 Not Found`.

## Screenshot / evidence
Saved output of the run: [api-run-results.md](../postman/api-run-results.md) (sections 12 and 13).

## Notes
- The API's own docs list 201 for this endpoint, so this is a "the design is wrong" bug rather than "the code does not match the docs". I still report it because 201 means "something new was created", which is the opposite of a delete and can confuse clients.
- `GET /ping` also returns 201 Created for a health check. Same pattern, so I mention it here instead of filing a separate report.
