# Recipe Box API — Authentication and Authorization Audit

## Overview

This audit reviews the authentication and authorization controls implemented in the Recipe Box API. The goal is to verify that protected endpoints require valid JWT tokens and that users can only modify or delete recipes they own, unless they have administrator privileges.

## Security Controls

The API uses two reusable decorators:

- `@token_required` — Validates the JWT signature and expiration and identifies the authenticated user.
- `@owner_or_admin_required` — Verifies that the authenticated user owns the requested recipe or has an administrator role.

These decorators protect the PATCH and DELETE endpoints, with authentication performed before authorization.

## Test Cases

### Test 1: GET Without Authorization

**Request:**
```bash
curl -i -X GET http://127.0.0.1:5000/recipes/1
```

**Expected Status:** `401 Unauthorized`

**Expected Response:**
```json
{"error": "Missing or invalid token"}
```

**Purpose:** Verify that protected recipe endpoints reject unauthenticated requests.

**Actual Result:** Pending verification

### Test 2: DELETE Without Authorization

**Request:**
```bash
curl -i -X DELETE http://127.0.0.1:5000/recipes/1
```

**Expected Status:** `401 Unauthorized`

**Expected Response:**
```json
{"error": "Missing or invalid token"}
```

**Purpose:** Confirm that an unauthenticated user cannot delete a recipe.

**Actual Result:** Pending verification

### Test 3: Regular User Attempts to Delete Another User's Recipe

**Request:**
```bash
curl -i -X DELETE http://127.0.0.1:5000/recipes/1 \
  -H "Authorization: Bearer USER_A_TOKEN"
```

**Expected Status:** `403 Forbidden`

**Expected Response:**
```json
{"error": "Forbidden: not your recipe"}
```

**Purpose:** Verify that an authenticated regular user cannot delete a recipe belonging to another user.

**Actual Result:** Pending verification

### Test 4: Regular User Attempts to Edit Another User's Recipe

**Request:**
```bash
curl -i -X PATCH http://127.0.0.1:5000/recipes/1 \
  -H "Authorization: Bearer USER_A_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "Hacked title?"}'
```

**Expected Status:** `403 Forbidden`

**Expected Response:**
```json
{"error": "Forbidden: not your recipe"}
```

**Purpose:** Confirm that authenticated users cannot modify recipes belonging to other users.

**Actual Result:** Pending verification

### Test 5: Recipe Owner Deletes Their Own Recipe

**Request:**
```bash
curl -i -X DELETE http://127.0.0.1:5000/recipes/1 \
  -H "Authorization: Bearer OWNER_TOKEN"
```

**Expected Status:** `204 No Content`

**Expected Response:** Empty response body.

**Purpose:** Verify that an authenticated recipe owner has permission to delete their own recipe.

**Actual Result:** Pending verification

### Test 6: Administrator Deletes Another User's Recipe

**Request:**
```bash
curl -i -X DELETE http://127.0.0.1:5000/recipes/1 \
  -H "Authorization: Bearer ADMIN_TOKEN"
```

**Expected Status:** `204 No Content`

**Expected Response:** Empty response body.

**Purpose:** Verify that an administrator can delete recipes regardless of ownership.

**Actual Result:** Pending verification

## Expected HTTP Status Codes

| Status | Meaning |
|---|---|
| 200 OK | Authorized recipe update succeeded |
| 204 No Content | Authorized recipe deletion succeeded |
| 401 Unauthorized | Missing, invalid, or expired JWT |
| 403 Forbidden | Authenticated user lacks permission |
| 404 Not Found | Requested recipe does not exist |

## Audit Summary

The Recipe Box API implements JWT-based authentication and role-based authorization through reusable decorators.

The security design requires users to authenticate before accessing protected endpoints. Recipe modification and deletion are restricted to the recipe owner or an administrator.

These tests are intended to verify that unauthorized requests are rejected while legitimate owners and administrators retain the appropriate permissions.

**Audit Status:** Pending final test verification.

## Notes

- Replace placeholder JWT values with valid tokens when testing.
- Confirm recipe ownership in SQLite before running authorization tests.
- Use separate test recipes for successful DELETE requests because deletion permanently removes the record.
- Do not commit real JWT tokens, passwords, or secrets to GitHub.