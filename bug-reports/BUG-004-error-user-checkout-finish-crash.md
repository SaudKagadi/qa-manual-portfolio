# BUG-004: Checkout Finish button crashes and never completes order for error_user

| Field | Value |
|---|---|
| **Bug ID** | BUG-004 |
| **Title** | Clicking Finish on Checkout Step Two throws a TypeError and blocks order completion (`error_user`); Step One Last Name input & validation also broken |
| **Reported by** | MD Saud Zubair Kagadi |
| **Date** | 14 December 2026 |
| **Environment** | Windows 11, Chromium, https://www.saucedemo.com |
| **Severity** | Critical |
| **Priority** | P1 |
| **Related test case** | TC-C10 |
| **Status** | Open |

## Preconditions
Logged in as `error_user` (password `secret_sauce`), with items added to cart (in this run: Item total `$47.97`, Tax `$3.84`, Total `$51.81`).

## Steps to reproduce
1. Go to the cart and click **Checkout**.
2. On Checkout Step One (`/checkout-step-one.html`), fill **First Name**, try to type into **Last Name**, fill **Postal Code**, and click **Continue**.
3. On Checkout Step Two (`/checkout-step-two.html`), review the totals and click **Finish**.
4. Observe the page and the browser DevTools console.

## Expected result
- On Step One, **Last Name** accepts typed text and required-field validation prevents continuing if it is empty.
- On Step Two, clicking **Finish** completes the order and navigates to `/checkout-complete.html` (`Thank you for your order!`).

## Actual result
- On Step One, **Last Name** rejects input with a console error (`Cannot read properties of undefined (reading 'value')`), and clicking **Continue** bypasses the required Last Name validation anyway.
- On Step Two (`Item total: $47.97`, `Tax: $3.84`, `Total: $51.81`), clicking **Finish** does nothing on screen (user stays on `/checkout-step-two.html`) and throws `Uncaught TypeError: Da.cesetRart is not a function` in the console. The order is never placed.

## Screenshot
![Checkout Finish button fails for error_user](../screenshots/bug-error-user-finish.png)

## Notes
- Critical severity / P1 priority: the main checkout flow is completely broken with no workaround and no error message shown to the user.
- Also observed on `error_user` during cart testing: 3 of 6 items (Bolt T-Shirt, Fleece Jacket, Test.allTheThings() T-Shirt) fail to add to the cart (`Failed to add item to the cart.`), and the 3 added items (Backpack, Bike Light, Onesie) fail to remove (`Failed to remove item from cart.`).
