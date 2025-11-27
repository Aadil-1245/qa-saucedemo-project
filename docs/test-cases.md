# Test Cases – Saucedemo Web Application

## Login Module

| TC ID | Test Case Title | Preconditions | Test Steps | Expected Result | Priority | Status |
|------|-----------------|---------------|-----------|----------------|----------|--------|
| TC01 | Login with valid credentials | User is on login page | 1. Enter valid username 2. Enter valid password 3. Click Login | User is logged in and redirected to Products page | High | Not Executed |
| TC02 | Login with invalid password | User is on login page | 1. Enter valid username 2. Enter invalid password 3. Click Login | Error message is shown and user stays on login page | High | Not Executed |
| TC03 | Login with blank username and password | User is on login page | 1. Keep username blank 2. Keep password blank 3. Click Login | Proper validation error message is displayed | Medium | Not Executed |
| TC04 | Login with locked out user | User is on login page | 1. Enter locked out username 2. Enter valid password 3. Click Login | Lockout error message is displayed | High | Not Executed |

## Products and Cart

| TC ID | Test Case Title | Preconditions | Test Steps | Expected Result | Priority | Status |
|------|-----------------|---------------|-----------|----------------|----------|--------|
| TC05 | Verify products are listed after login | User is logged in | 1. Navigate to Products page | List of products is displayed with name, price and image | Medium | Not Executed |
| TC06 | Add single product to cart | User is on Products page | 1. Click Add to cart for one product 2. Click Cart icon | Selected product appears in cart with correct name and price | High | Not Executed |
| TC07 | Remove product from cart | Product already added to cart | 1. Open Cart page 2. Click Remove for the product | Product is removed from cart and cart count is updated | Medium | Not Executed |

## Checkout Flow

| TC ID | Test Case Title | Preconditions | Test Steps | Expected Result | Priority | Status |
|------|-----------------|---------------|-----------|----------------|----------|--------|
| TC08 | Checkout with valid details | Product available in cart | 1. Click Checkout 2. Enter first name, last name, zip code 3. Click Continue 4. Click Finish | Order is placed and confirmation page is displayed | High | Not Executed |
| TC09 | Checkout with missing mandatory field | Product available in cart | 1. Click Checkout 2. Leave one mandatory field blank 3. Click Continue | Validation error message is displayed and user cannot proceed | High | Not Executed |
| TC10 | Logout from application | User is logged in | 1. Click menu icon 2. Click Logout | User is logged out and redirected to login page | Medium | Not Executed |
