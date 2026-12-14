# BUG-003: Typing in Checkout Last Name overwrites First Name for problem_user

| Field | Value |
|---|---|
| **Bug ID** | BUG-003 |
| **Title** | On Checkout Step One, typing in Last Name overwrites First Name and leaves Last Name empty (`problem_user`) |
| **Reported by** | MD Saud Zubair Kagadi |
| **Date** | 14 December 2026 |
| **Environment** | Windows 11, Chromium, https://www.saucedemo.com |
| **Severity** | High |
| **Priority** | P1 |
| **Related test case** | TC-C09 |
| **Status** | Open |

## Preconditions
Logged in as `problem_user` (password `secret_sauce`), at least one item added to cart, and on Checkout Step One (`/checkout-step-one.html`).

## Steps to reproduce
1. Type `Saud` into the **First Name** field.
2. Click into the **Last Name** field and type `Kagadi`.
3. Look at both fields and try to continue checkout.

## Expected result
**First Name** keeps `Saud`, **Last Name** shows `Kagadi`, and the user can fill Postal Code and click **Continue**.

## Actual result
Typing `Kagadi` into **Last Name** overwrites **First Name** with `Kagadi` (replacing `Saud`), while **Last Name** stays empty (`""`). Because Last Name is required, the user is blocked from completing checkout.

## Screenshot
![Last Name overwrites First Name for problem_user](../screenshots/bug-problem-user-lastname.png)

## Notes
- High severity / P1 priority because there is no workaround: a user affected by this bug cannot get past Checkout Step One.
- Also noticed during `problem_user` cart testing: 3 of 6 products (Bolt T-Shirt, Fleece Jacket, Test.allTheThings() T-Shirt) fail to add to the cart, and the 3 items that do add (Backpack, Bike Light, Onesie) fail to remove.
