# 🐞 Bug reports

The shop has a practice account, problem_user, with bugs built in on purpose. These reports show how I describe a bug. Each one is reproduced by a test in [test_known_bugs.py](../tests/test_known_bugs.py).

**Environment:** https://www.saucedemo.com, Chromium, user problem_user.

## BUG-01 Every product has the same picture

**Severity:** major

1. Log in as problem_user.
2. Look at the product list.

**Actual:** all products show one and the same picture.

**Expected:** every product has its own picture, as for standard_user.

## BUG-02 Sorting does not change the product order

**Severity:** major

1. Log in as problem_user.
2. Choose Price (low to high) in the sorting list.

**Actual:** the order stays the same.

**Expected:** products go from the cheapest to the most expensive.

## BUG-03 Last name cannot be entered, the order cannot be finished

**Severity:** critical, it blocks the purchase

1. Log in as problem_user.
2. Add Sauce Labs Backpack to the cart, open the cart, press Checkout.
3. Fill in First Name: Test, then Last Name: User.

**Actual:** Last Name stays empty, the typed text changes First Name instead.

**Expected:** each field keeps its own text, the user can go on with the order.
