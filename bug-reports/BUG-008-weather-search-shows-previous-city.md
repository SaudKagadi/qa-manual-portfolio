# BUG-008: Search list still shows the previous city after the text is changed, so the wrong city can be opened

| Field | Value |
|---|---|
| **Bug ID** | BUG-008 |
| **Title** | Search list still shows the previous city after the text is changed, so the wrong city can be opened |
| **Reported by** | MD Saud Zubair Kagadi |
| **Date** | 1 January 2027 |
| **Environment** | Linux, Chromium 159, Station production build on localhost, API replies mocked |
| **Severity** | Medium |
| **Priority** | P2 |
| **Related test case** | [TC-W08](../test-cases/weather-app-test-cases.md) |
| **Status** | Open |

## Preconditions
Weather App is open. In DevTools, Network is set to **3G** to slow the search down.

## Steps to reproduce
1. Type `Pune` in **Find a place** and wait until Pune is listed.
2. Select all the text and type `Mumbai`.
3. Before the new list arrives, press **Arrow Down** and then **Enter**.

## Expected result
The Pune result disappears or cannot be picked once the box says Mumbai.

## Actual result
With the reply delayed by 4 seconds, Pune was still listed under the text "Mumbai" after 1 second, with the status "Searching". Arrow Down and Enter opened Pune.

## Screenshot
![Search list still shows the previous city after the text is changed, so the wrong city can be opened](../screenshots/bug-weather-stale-search-results.png)

## Notes
- On a fast connection the gap is short, so it is easy to miss. The app waits 300 ms after typing and then for the reply, up to 10 seconds.
- Cause: starting a new search keeps the old results in the list ([`usePlaceSearch.ts`](https://github.com/SaudKagadi/1-first-year-project/blob/417cdf0/station/src/hooks/usePlaceSearch.ts)).
