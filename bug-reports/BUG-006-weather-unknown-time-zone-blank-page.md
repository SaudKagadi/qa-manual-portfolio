# BUG-006: Weather App goes blank, and stays blank after reload, when a city has a time zone the browser does not know

| Field | Value |
|---|---|
| **Bug ID** | BUG-006 |
| **Title** | Weather App goes blank, and stays blank after reload, when a city has a time zone the browser does not know |
| **Reported by** | MD Saud Zubair Kagadi |
| **Date** | 1 January 2027 |
| **Environment** | Linux, Chromium 159, Station production build on localhost, API replies mocked |
| **Severity** | Critical |
| **Priority** | P2 |
| **Related test case** | [TC-W09](../test-cases/weather-app-test-cases.md) |
| **Status** | Open |

## Preconditions
Weather App is open.

## Steps to reproduce
1. Open DevTools, go to Console and run:
   ```js
   localStorage.setItem('station.lastPlace', JSON.stringify({ name: 'Test', latitude: 1, longitude: 1, timeZone: 'America/Unknown_Zone' }))
   ```
   This stores the same data the app stores when such a city is picked from the search list.
2. Reload the page.
3. Reload it again.

## Expected result
The weather opens, or a message explains the problem. Search still works.

## Actual result
The page is completely empty. Console: `RangeError: Invalid time zone specified: America/Unknown_Zone`. Every reload gives the same empty page, so the user cannot search for another city.

## Screenshot
![Weather App goes blank, and stays blank after reload, when a city has a time zone the browser does not know](../screenshots/bug-weather-blank-page.png)

## Notes
- In the test run the city came from a mocked search reply with this time zone. The console steps are a shorter way to the same state.
- Critical because the app is dead and a normal user cannot fix it. P2 and not P1 because it should be rare: I forced it with a made-up time zone. In real use the API would have to send one that the browser does not know yet, for example a newly added zone on an old browser.
- Cause: the forecast reply has its time zone checked ([`read.ts`](https://github.com/SaudKagadi/1-first-year-project/blob/417cdf0/station/src/api/read.ts)), the search reply does not ([`search.ts`](https://github.com/SaudKagadi/1-first-year-project/blob/417cdf0/station/src/api/search.ts)). The city is stored as the last place, so it crashes again on every visit.
- To get the app back after testing: `localStorage.removeItem('station.lastPlace')` and reload.
