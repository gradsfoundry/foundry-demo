# Week 7: Identity and access

> **From Sarah, team lead**
>
> Right now, anyone who can reach orders can place an order, and see every order. Before we open the shop to customers, that has to change. This week, customers **sign in** through Keycloak, our identity provider; orders checks **who is asking** on every request; and each customer sees **only their own** orders. Customers will use a simple web shop to do all of it.

## What you will have by the end

- Keycloak running, with the shop's customers and the web shop registered
- orders rejecting requests without a valid token (`401`)
- each customer seeing only their own orders
- a web shop container, where customers sign in, order and sign out
- a security incident you found and fixed

## The plan

| Day | Part |
|---|---|
| 1 | [Part 1: Identity, and Keycloak](1-identity-and-keycloak.md) |
| 2 | [Part 2: Your first token](2-your-first-token.md) |
| 3 | [Part 3: Orders checks who is asking](3-orders-checks-who-is-asking.md) |
| 4–5 | [Part 4: The web shop, and a security incident](4-the-web-shop-and-a-security-incident.md) |

## How your work is checked

The grader starts your system, including Keycloak, signs in as the test users, and checks that:
- `keycloak/shop-realm.json` is in your repo
- `POST /orders` without a token answers `401`
- with a token for `alice`, `POST /orders` answers `201`, and the order is alice's
- `GET /orders` for `bob` does not include `alice`'s orders
- `GET /orders/1` (alice's order), asked by `bob`, answers `404`
- the web shop answers on port 3000
- `.gitignore` keeps `token-*.txt` files out of Git
- `docs/incidents/order-access.md` has your incident note

## Interview questions you can answer after this week

- What is the difference between authentication and authorisation?
- What are OAuth 2.0 and OpenID Connect?
- What is a JWT, and how does a service check one?
- What is broken access control?

---

**Start: [Part 1: Identity, and Keycloak](1-identity-and-keycloak.md)**
