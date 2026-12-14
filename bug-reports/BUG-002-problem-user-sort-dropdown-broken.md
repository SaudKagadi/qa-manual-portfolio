# BUG-002: Product sort dropdown does not sort items for problem_user

| Field | Value |
|---|---|
| **Bug ID** | BUG-002 |
| **Title** | Selecting "Price (low to high)" in the sort dropdown does not reorder products for `problem_user` |
| **Reported by** | MD Saud Zubair Kagadi |
| **Date** | 14 December 2026 |
| **Environment** | Windows 11, Chromium, https://www.saucedemo.com |
| **Severity** | Medium |
| **Priority** | P2 |
| **Related test case** | TC-C08 |
| **Status** | Open |

## Preconditions
Logged in as `problem_user` (password `secret_sauce`) on `/inventory.html`.

## Steps to reproduce
1. Note the current order of products (default: `Name (A to Z)`).
2. Click the sort dropdown in the top-right corner of the Products page.
3. Select **Price (low to high)**.

## Expected result
The dropdown stays on `Price (low to high)` and the product list reorders from cheapest to most expensive.

## Actual result
The dropdown reverts to / stays on `Name (A to Z)` and the item order never changes.

## Screenshot
![Sort dropdown stays on Name A to Z for problem_user](../screenshots/bug-problem-user-sort.png)

## Notes
- Reproduced consistently for `problem_user`.
- No error message is shown to the user; the sort selection simply fails silently.
