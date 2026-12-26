# 📋 Test cases

Shop: https://www.saucedemo.com. Accounts and the password are printed on its login page.

## TC-02 Login is refused

**Precondition:** the login page is open.

| Username | Password | Expected error contains |
|---|---|---|
| standard_user | wrong | Username and password do not match |
| locked_out_user | valid | this user has been locked out |
| empty | valid | Username is required |
| standard_user | empty | Password is required |

**Steps:** fill in both fields from the table, press Login.

**Expected:** the error is shown, the user stays on the login page.

## TC-08 Cart survives a page reload

**Precondition:** logged in as standard_user, the cart is empty.

1. Add Sauce Labs Backpack to the cart.
2. Reload the page.

**Expected:** the cart counter still shows 1.

## TC-10 Order total = products + tax

**Precondition:** logged in as standard_user, the cart is empty.

1. Add Sauce Labs Backpack and Sauce Labs Bike Light.
2. Open the cart, press Checkout.
3. Fill in Test, User, 050000, press Continue.

**Expected:**

- Item total equals the sum of the two prices.
- Total equals Item total plus Tax.

**Why it matters:** a wrong total is a bug that costs someone money.
