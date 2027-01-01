# BUG-009: "Your location" page tells the user to remove a saved place, but it can never be saved

| Field | Value |
|---|---|
| **Bug ID** | BUG-009 |
| **Title** | "Your location" page tells the user to remove a saved place, but it can never be saved |
| **Reported by** | MD Saud Zubair Kagadi |
| **Date** | 1 January 2027 |
| **Environment** | Linux, Chromium 159, Station production build on localhost, API replies mocked |
| **Severity** | Low |
| **Priority** | P3 |
| **Related test case** | [TC-W21](../test-cases/weather-app-test-cases.md) |
| **Status** | Open |

## Preconditions
8 places are saved (the maximum). Location permission is allowed.

## Steps to reproduce
1. Click **Use my location**.
2. Read the text under the heading.
3. Open **Saved places** and remove one place.
4. Look for the **Save place** button.

## Expected result
No message about saving, because the app does not allow saving "Your location".

## Actual result
The page says "All 8 saved places are used. Remove one to save this place." After removing one, there is still no **Save place** button.

## Screenshot
!["Your location" page tells the user to remove a saved place, but it can never be saved](../screenshots/bug-weather-save-limit-your-location.png)

## Notes
- A user who follows the advice loses a saved place for nothing.
- Cause: the button is hidden for "Your location" but the message does not have the same check ([`PlaceHeader.tsx`](https://github.com/SaudKagadi/1-first-year-project/blob/417cdf0/station/src/components/PlaceHeader.tsx)).
