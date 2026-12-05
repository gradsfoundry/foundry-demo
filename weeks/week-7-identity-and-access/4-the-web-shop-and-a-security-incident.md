# Part 4: The web shop, and a security incident

[Week 7](README.md) › Part 4 of 4

Add the web shop, where customers sign in through Keycloak. Then find and fix a security hole.

---

## 9. The web shop

**Official docs:** [nginx](https://nginx.org/en/)

**What it is:** *"nginx ("engine x") is an HTTP web server, reverse proxy, content cache, load balancer, TCP/UDP proxy server"* ([nginx.org](https://nginx.org/en/))

**In plain words:** the team's web shop is three static files: a page, a script and a settings file. nginx serves them to the browser. The script, running in the browser, sends customers to Keycloak to sign in, receives their token, and calls orders with it.

```
git checkout main
git pull
git checkout -b add-web-shop
mkdir services/web
cp weeks/week-7-identity-and-access/code/web/* services/web/
```
Read `services/web/Dockerfile`: it starts from the official nginx image and copies the three files in. Read `config.js`: the addresses of Keycloak and orders, as the **browser** sees them, on your laptop.

Add the web shop to `compose.yaml`, just above the `volumes:` line at the bottom:
```yaml
  web:
    build: services/web
    ports:
      - "3000:80"
```
nginx listens on port 80 in its container; you open it on port 3000. (Keycloak already allows `http://localhost:3000`: it is in `shop-app`'s redirect URIs.)

### Allow the browser to call orders

Browsers block a page from one address (`localhost:3000`) from calling another (`localhost:8000`), unless the second one allows it. This protection is called **CORS** (cross-origin resource sharing). Orders must say that the web shop is allowed. In `main.py`:
```python
from fastapi.middleware.cors import CORSMiddleware
```
and after `app = FastAPI(...)`:
```python
WEB_ORIGIN = os.environ.get("WEB_ORIGIN", "http://localhost:3000")
app.add_middleware(CORSMiddleware, allow_origins=[WEB_ORIGIN], allow_methods=["*"], allow_headers=["*"])
```
Only the web shop's address is allowed, nothing else.

```
docker compose up -d --build
```

### Use it

Open **http://localhost:3000**.
1. Click **Sign in**. You are sent to Keycloak's sign-in page. Sign in as `alice` / `alice-password`.
2. Back in the shop, you see the products, and Alice's orders. Place an order.
3. Sign out. Sign in as `bob` / `bob-password`. Bob sees none of Alice's orders.

The shop never saw a password: Keycloak handled the sign-in, and the shop only received a token.

Ship it: *"Add the web shop"*.

---

## 10. The incident

> **From Arun**
>
> A customer emailed us. She changed the number at the end of an order's address, and saw **someone else's** order: their name, what they bought and the total.

### Reproduce it

As Alice, place an order, and note its `id` (say, `1`). Then, as Bob:
```
python tools/sign-in.py bob
curl.exe http://localhost:8000/orders/1 -H "@token-bob.txt"
```
**You'll see** Alice's order. `GET /orders` filters by customer, but `GET /orders/{id}` only checks that **someone** is signed in, not that the order is **theirs**.

This is called **broken access control**: authentication works, authorisation is missing. It is the most common serious security problem in web applications, first in the [OWASP Top 10](https://owasp.org/Top10/).

### Prove it with a test

```
git checkout -b fix-order-access
```
In `test_main.py`, add a test where one user places an order and another user asks for it. Switch users by changing the override:
```python
def test_customers_cannot_see_each_others_orders():
    main.app.dependency_overrides[main.current_user] = lambda: main.User(username="alice")
    order = client.post("/orders", json={"product_id": 1, "quantity": 1, "card_number": "4111111111111111"}).json()

    main.app.dependency_overrides[main.current_user] = lambda: main.User(username="bob")
    response = client.get(f"/orders/{order['id']}")
    assert response.status_code == 404

    main.app.dependency_overrides[main.current_user] = lambda: main.User(username="alice")
```
`uv run pytest`: it fails, with `assert 200 == 404`.

### Fix it

In `get_order`, treat an order that belongs to someone else exactly like one that does not exist:
```python
        if order is None or order.customer != user.username:
            raise HTTPException(status_code=404, detail=f"no order with id {order_id}")
```
Why `404`, not `403 Forbidden`? A `403` would confirm that order 1 exists. `404` reveals nothing.

`uv run pytest`: all passed. Rebuild orders, and repeat Bob's curl: `404`.
```
docker compose up -d --build orders
```

### Write it down

Create `docs/incidents/order-access.md`:
```text
# Incident: customers could see other customers' orders

What happened: by changing the order number in GET /orders/{id}, a signed-in customer could read another customer's order.
Cause: GET /orders/{id} checked that the caller was signed in (authentication), but not that the order was theirs (authorisation).
How we found it: reproduced with two test users' tokens; wrote a failing test.
Fix: GET /orders/{id} answers 404 unless the order belongs to the caller. A test keeps it that way.
Prevention: every API that returns one record must check who owns it.
```
Ship it: *"Customers can only read their own orders"*.

---

## Week 7 complete

Customers now sign in through Keycloak, in a web shop. Orders checks every token, and every customer sees only their own orders. You have also found and fixed the most common security flaw in web applications.

### Interview questions

**What is the difference between authentication and authorisation?**
Authentication proves who someone is, for example by signing in. Authorisation decides what they may do, for example seeing only their own orders. Authentication comes first.

**What are OAuth 2.0 and OpenID Connect?**
OAuth 2.0 is the standard protocol for issuing and using access tokens. OpenID Connect builds on it to sign users in, so the application learns who the user is.

**What is a JWT, and how does a service check one?**
A signed JSON token with claims such as the user, the issuer and the expiry. The service checks the signature with the identity provider's public key, and checks the issuer and expiry, before trusting any claim.

**What is broken access control?**
When a signed-in user can reach data or actions that are not theirs, for example by changing an ID in a URL. The fix is to check ownership on every request, and test it.

---

## Your journey so far

In seven weeks you have built, from a single health check, a shop with two services and a database, tested, containerised and built by a CI/CD pipeline, observable with logs, metrics and alerts, and secured with sign-in and access control. Every step is in this repo, through pull requests, with incident notes along the way.

When someone asks *"Tell me about something you have built"*, start with the system, explain one decision, and tell the story of one incident.
