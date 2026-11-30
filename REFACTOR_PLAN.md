Responsibilities in app.py
Count: 8

environment/config
app startup
DB connection / teardown
auth (login/register, password hashing)
admin/ownership checks
recipe CRUD endpoints
error handling / response formatting
JWT handling

Public contract (what must stay the same)

endpoint paths (e.g. /login, /recipes)
HTTP methods (GET, POST, PUT, DELETE)
required fields in requests
response bodies + status codes
auth behavior (who can do what)

Target package layout (planned, not implemented)

app/
config module
db module
auth module
recipes module
errors/responses module

Acceptance list (existing behavior to preserve)
Count: 5

POST /register with valid data → 201 Created, returns new user (no password)
POST /login with correct credentials → 200 OK, returns JWT
GET /recipes as anonymous user → 200 OK, returns only public recipes
POST /recipes as logged-in user → 201 Created, recipe owned by that use
DELETE /recipes/<id> as non-owner → 403 Forbidden, recipe not delete

