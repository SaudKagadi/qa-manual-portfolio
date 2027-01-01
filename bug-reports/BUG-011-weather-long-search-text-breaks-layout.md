# BUG-011: Long text in the search box makes the page scroll sideways

| Field | Value |
|---|---|
| **Bug ID** | BUG-011 |
| **Title** | Long text in the search box makes the page scroll sideways |
| **Reported by** | MD Saud Zubair Kagadi |
| **Date** | 1 January 2027 |
| **Environment** | Linux, Chromium 159, Station production build on localhost, API replies mocked |
| **Severity** | Low |
| **Priority** | P3 |
| **Related test case** | [TC-W10](../test-cases/weather-app-test-cases.md) |
| **Status** | Open |

## Preconditions
Weather App is open for the first time, with no place chosen. Screen width 360 px (DevTools device toolbar).

## Steps to reproduce
1. Paste a 60-character text without spaces, such as a long link, into **Find a place**.
2. Wait for the "No place called" message.
3. Scroll the page to the right.

## Expected result
The message wraps and the page stays inside the screen.

## Actual result
Page scrolls sideways. 300 characters: 1283 px too wide on a 1280 px screen and 2187 px on a 360 px screen. 60 characters: 171 px too wide at 360 px.

## Screenshot
![Long text in the search box makes the page scroll sideways](../screenshots/bug-weather-long-search-overflow.png)

## Notes
- At 360 px, 30 characters still fit and 40 do not, so normal city names are not affected.
- The page heading has the same problem with a place name of 24 or more characters without a space. Thiruvananthapuram (18) fits at 360 and 320 px.
