# Login test cases

Covers valid login, locked-out user, wrong/empty input, case sensitivity, leading space boundary, password masking, basic session security (Back after logout, direct URL), and login performance.

- **App:** Swag Labs (https://www.saucedemo.com)
- **Run date & environment:** 14 December 2026 — Chromium on Windows 11 (see [test plan](../test-plan/test-plan.md#5-test-environment))
- **Severity** is filled only for failed cases.

| ID | Title | Preconditions | Steps | Test Data | Expected Result | Actual Result | Status | Severity |
|---|---|---|---|---|---|---|---|---|
| TC-L01 | Login with valid username and password | Login page is open | 1. Enter username<br>2. Enter password<br>3. Click Login | standard_user / secret_sauce | Redirected to /inventory.html with Products header and product list | Redirected to https://www.saucedemo.com/inventory.html (header "Products", 6 items). | Pass | - |
| TC-L02 | Login as a locked-out user | Login page is open | 1. Enter username<br>2. Enter password<br>3. Click Login | locked_out_user / secret_sauce | Login blocked with error: "Epic sadface: Sorry, this user has been locked out." | Remained on /. Exact error: "Epic sadface: Sorry, this user has been locked out." (Screenshot: login-locked-out.png) | Pass | - |
| TC-L03 | Login with valid username and wrong password | Login page is open | 1. Enter username<br>2. Enter wrong password<br>3. Click Login | standard_user / wrong_password | Stays on login page with "do not match" error | Exact error: "Epic sadface: Username and password do not match any user in this service" | Pass | - |
| TC-L04 | Login with both fields empty | Login page is open | 1. Leave username and password empty<br>2. Click Login | (blank) / (blank) | Error: "Epic sadface: Username is required" | Exact error: "Epic sadface: Username is required" | Pass | - |
| TC-L05 | Login with valid username and empty password | Login page is open | 1. Enter username<br>2. Leave password empty<br>3. Click Login | standard_user / (blank) | Error: "Epic sadface: Password is required" | Exact error: "Epic sadface: Password is required" | Pass | - |
| TC-L06 | Username is case-sensitive | Login page is open | 1. Enter uppercase username<br>2. Enter password<br>3. Click Login | STANDARD_USER / secret_sauce | Login rejected with "do not match" error | Case-sensitive rejection: "Epic sadface: Username and password do not match any user in this service" | Pass | - |
| TC-L07 | Username with leading space (boundary) | Login page is open | 1. Enter username with a leading space<br>2. Enter password<br>3. Click Login | " standard_user" / secret_sauce | Username not silently matched if untrimmed; login rejected cleanly | Not trimmed; rejected with "Epic sadface: Username and password do not match any user in this service" | Pass | - |
| TC-L08 | Browser Back button after logout | Logged in as standard_user on /inventory.html | 1. Open side menu<br>2. Click Logout<br>3. Press browser Back button | standard_user | Session is cleared; inventory page cannot be accessed via Back | Session invalidated, redirected to /, inventory inaccessible (inventory_list count = 0). Error: "Epic sadface: You can only access '/inventory.html' when you are logged in." | Pass | - |
| TC-L09 | Direct URL access to /inventory.html while logged out | Not logged in (fresh browser session) | 1. Open https://www.saucedemo.com/inventory.html directly in the address bar | - | Redirected to login page with access error | Redirected to /. Exact error: "Epic sadface: You can only access '/inventory.html' when you are logged in." | Pass | - |
| TC-L10 | Password input is masked while typing | Login page is open | 1. Type password into Password field<br>2. Inspect field type and display | secret_sauce | Password field has type="password" and masks characters visually | Input has type="password" and masks characters visually (••••••••••••). | Pass | - |
| TC-L11 | Login response time for performance_glitch_user | Login page is open | 1. Enter performance_glitch_user and password<br>2. Click Login<br>3. Measure time until /inventory.html loads | performance_glitch_user / secret_sauce | Logs in within ~1-2 seconds, similar to standard_user (0.49 s) | Login took 5.29 s (5285 ms) vs 0.49 s (494 ms) for standard_user (+4.79 s slower). Logged as BUG-005. | Fail | Medium |

**Summary:** 11 cases — 10 passed, 1 failed.
