# Part 2: Tests on every pull request

[Week 5](README.md) › Part 2 of 4

Run every service's tests on every pull request, and see CI stop a bug.

---

## 3. The CI workflow

Replace the hello workflow with the real one:
```
git checkout main
git pull
git checkout -b run-tests-in-ci
git rm .github/workflows/hello.yml
```
Create `.github/workflows/ci.yml`:
```yaml
name: CI

on:
  pull_request:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        service: [orders, payments]
    defaults:
      run:
        working-directory: services/${{ matrix.service }}
    steps:
      - uses: actions/checkout@v7
      - uses: astral-sh/setup-uv@v10.4.2
      - run: uv run pytest
```
- `on:` runs the workflow on every pull request, and on every push to `main`, which happens each time a pull request is merged.
- `matrix:` runs the same job once for each service, in parallel. `${{ matrix.service }}` becomes `orders` in one copy and `payments` in the other.
- `working-directory:` runs the commands inside that service's folder.
- `astral-sh/setup-uv` installs uv on the runner. Then `uv run pytest` runs the same command you run on your laptop.

```
git add .github
git commit -m "Run every service's tests in CI"
git push -u origin run-tests-in-ci
```
Open the pull request and scroll to the checks at the bottom. **You'll see:**
```text
✓ CI / test (orders) (pull_request)     Successful in 15s
✓ CI / test (payments) (pull_request)   Successful in 12s
```
Merge it.

---

## 4. CI catches a bug

See what CI is for. Make a mistake on purpose:
```
git checkout main
git pull
git checkout -b change-total
```
In `services/orders/main.py`, change `product["price"] * request.quantity` to `product["price"] + request.quantity`. Commit and push:
```
git commit -am "Change how the order total is calculated"
git push -u origin change-total
```
`-am` stages every changed file that Git already tracks, and commits, in one step.

Open a pull request. **You'll see:**
```text
✗ CI / test (orders) (pull_request)     Failing after 13s
✓ CI / test (payments) (pull_request)   Successful in 12s
```
Click **Details** next to the failing check, and find the failed assertion: `assert 252 == 500`. CI caught the bug before it reached `main`, and shows exactly what is wrong.

Fix it on the same branch: change `+` back to `*`, then:
```
git commit -am "Fix the order total: price times quantity"
git push
```
The pull request runs again and turns green. Since nothing needs to change in `main`, close the pull request without merging (**Close pull request**), and delete the branch:
```
git checkout main
git branch -D change-total
```

---

**Next: [Part 3: Build and push images](3-build-and-push-images.md)**
