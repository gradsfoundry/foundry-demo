# Part 2: Your first token

[Week 7](README.md) › Part 2 of 4

Get a token from Keycloak, and look inside it.

---

## 4. Get a token

In real use, customers sign in through the browser. For testing from the terminal, the team has a small tool that signs in as a test user and saves the token.

```
git checkout main
git pull
git checkout -b sign-in-tool
mkdir tools
cp weeks/week-7-identity-and-access/code/tools/sign-in.py tools/
```
Tokens are secrets too: anyone holding one can act as that user until it expires. The tool saves them in files called `token-alice.txt` and so on, which must never be committed. Add this line to `.gitignore`:
```text
token-*.txt
```
Now sign in as Alice:
```
python tools/sign-in.py alice
```
**You'll see** what is inside her token, for example:
```text
Signed in as alice. Inside the token:
  iss (who issued it):     http://localhost:8080/realms/shop
  preferred_username:      alice
  roles:                   default-roles-shop, customer, offline_access, uma_authorization
  exp (expires):           10:20:05  (in 300 seconds)
Saved in token-alice.txt. Use it with:  curl -H @token-alice.txt ...
```
These fields are called **claims**:
- `iss`, the **issuer**: who created and signed the token. Services only trust tokens from issuers they know.
- `preferred_username`: who the token is for.
- `roles`: the roles Alice has. `customer` is the shop's; the others are Keycloak's defaults.
- `exp`, the **expiry**: the token stops working after 5 minutes. A stolen token is useless soon after.

Open `token-alice.txt`. It holds one line: `Authorization: Bearer eyJ...`. This is the HTTP header a client sends with each request. The long text is the JWT. It has three parts separated by dots: a header, the claims, and the signature.

Read `tools/sign-in.py`: it is short. It sends the username and password to Keycloak's token address, decodes the middle part of the JWT to show the claims, and saves the header.

Ship the tool: *"Add a sign-in tool for testing"*. Check `git status` first: no `token-*.txt` files must be listed.

---

**Next: [Part 3: Orders checks who is asking](3-orders-checks-who-is-asking.md)**
