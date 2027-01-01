# BUG-007: Saving a place in one tab deletes the place saved in another tab

| Field | Value |
|---|---|
| **Bug ID** | BUG-007 |
| **Title** | Saving a place in one tab deletes the place saved in another tab |
| **Reported by** | MD Saud Zubair Kagadi |
| **Date** | 1 January 2027 |
| **Environment** | Linux, Chromium 159, Station production build on localhost, API replies mocked |
| **Severity** | Medium |
| **Priority** | P2 |
| **Related test case** | [TC-W22](../test-cases/weather-app-test-cases.md) |
| **Status** | Open |

## Preconditions
No saved places. Mumbai is open in two tabs, A and B.

## Steps to reproduce
1. In tab A, click **Save place**.
2. In tab B, without reloading, search for Pune, open it and click **Save place**.
3. Reload tab A and open **Saved places**.

## Expected result
Mumbai and Pune are both saved.

## Actual result
Only Pune is saved. Mumbai is gone and no message is shown.

## Screenshot
![Saving a place in one tab deletes the place saved in another tab](../screenshots/bug-weather-two-tabs-lost-place.png)

## Notes
- It is data loss, but of one place that can be saved again in a few seconds, so Medium.
- Cause: each tab reads the list once when it opens and later writes its own full copy back ([`App.tsx`](https://github.com/SaudKagadi/1-first-year-project/blob/417cdf0/station/src/App.tsx)).
