# BUG-001: All product thumbnails show the same broken dog image for problem_user

| Field | Value |
|---|---|
| **Bug ID** | BUG-001 |
| **Title** | All 6 product images on /inventory.html show the same dog image for `problem_user` |
| **Reported by** | MD Saud Zubair Kagadi |
| **Date** | 14 December 2026 |
| **Environment** | Windows 11, Chromium, https://www.saucedemo.com |
| **Severity** | Medium |
| **Priority** | P2 |
| **Related test case** | TC-C07 |
| **Status** | Open |

## Preconditions
Swag Labs login page (`https://www.saucedemo.com`) is open.

## Steps to reproduce
1. Enter username `problem_user` and password `secret_sauce`.
2. Click **Login**.
3. Look at the product images on the Products page (`/inventory.html`).

## Expected result
Each of the 6 products (Backpack, Bike Light, Bolt T-Shirt, Fleece Jacket, Onesie, Test.allTheThings() T-Shirt) displays its own matching product photo.

## Actual result
All 6 inventory items display the exact same dog image (`/assets/sl-404-Cq1a9k9X.jpg`).

## Screenshot
![Broken product images for problem_user](../screenshots/bug-problem-user-images.png)

## Notes
- This does not happen for `standard_user`.
- Visually confusing on a shopping catalog because customers cannot tell items apart by thumbnail.
