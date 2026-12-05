# Part 3: Build and push images

[Week 5](README.md) › Part 3 of 4

On every merge, build the images and push them to the team's artifact registry.

---

## 5. The artifact registry

**Official docs:** [Working with the Container registry](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry)

**What it is:** *"The Container registry stores container images within your organization or personal account, and allows you to associate an image with a repository."* ([GitHub Docs](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry))

**In plain words:** last week you pushed an image to a practice registry on your laptop. Teams use a shared **artifact registry**: a central store for everything their builds produce. Common ones are JFrog Artifactory, Amazon ECR, Docker Hub and GitHub Container Registry, at `ghcr.io`. We use GitHub's. CI pushes each new image there, and servers pull them from there. The image that passed the tests is the exact image that runs in production: nothing is rebuilt along the way.

---

## 6. Secrets in CI

Pushing to a registry needs a password. Passwords never go in Git, and never in a workflow file.

**Official docs:** [Using secrets in GitHub Actions](https://docs.github.com/en/actions/concepts/security/secrets)

**What it is:** *"Secrets are variables that you create to use in GitHub Actions workflows in an organization, repository, or repository environment."* ([GitHub Docs](https://docs.github.com/en/actions/concepts/security/secrets))

**In plain words:** a safe for CI. Workflows can use a secret, but nobody can read it back, and GitHub hides it in logs. For the registry you do not even need to create one: GitHub gives every workflow run a secret called `GITHUB_TOKEN`, a short-lived key that is deleted when the run ends.

| Where | Secrets are kept in |
|---|---|
| Your laptop | `.env`, ignored by Git |
| CI | GitHub Actions secrets, such as `GITHUB_TOKEN` |
| Larger teams | a secrets manager, such as HashiCorp Vault or AWS Secrets Manager |

---

## 7. The images job

```
git checkout main
git pull
git checkout -b build-and-push-images
```
Open `.github/workflows/ci.yml`, and add a second job at the end. `images:` must line up with `test:`.
```yaml
  images:
    needs: test
    if: github.event_name == 'push'
    runs-on: ubuntu-latest
    permissions:
      contents: read
      packages: write
    strategy:
      matrix:
        service: [orders, payments]
    env:
      IMAGE: ghcr.io/${{ github.repository }}/${{ matrix.service }}
    steps:
      - uses: actions/checkout@v7
      - name: Sign in to the registry
        run: echo "${{ secrets.GITHUB_TOKEN }}" | docker login ghcr.io -u "${{ github.actor }}" --password-stdin
      - name: Build the image
        run: docker build -t "$IMAGE:${{ github.sha }}" --label "org.opencontainers.image.source=https://github.com/${{ github.repository }}" services/${{ matrix.service }}
      - name: Push the image
        run: docker push "$IMAGE:${{ github.sha }}"
```
| Line | What it does |
|---|---|
| `needs: test` | runs only after every test job has passed. Broken code never becomes an image. |
| `if: github.event_name == 'push'` | runs only on a push to `main` (a merge), not on pull requests. |
| `permissions: packages: write` | lets this job's `GITHUB_TOKEN` push images, and nothing more. |
| `docker login ... --password-stdin` | signs in to `ghcr.io` with the token, read from a pipe so it never appears in the logs. |
| `$IMAGE:${{ github.sha }}` | tags each image with the **commit ID** it was built from. Months later, you will know exactly which code is running. |
| `--label ...source=...` | links the image to your repo on GitHub. |

```
git commit -am "Build and push images on every merge"
git push -u origin build-and-push-images
```
On the pull request, the tests run, and **images** shows as skipped: pull requests are only tested. Merge it.

Open the **Actions** tab, and the newest **CI** run, for your merge: first the two test jobs, then the two images jobs. When they finish, open your repo's main page: on the right, under **Packages**, are `orders` and `payments`. Open one: its tag is a long commit ID.
```
git checkout main
git pull
git log -1 --format=%H
```
The same ID. From a running image, you can always find the exact code it was built from. This is called **traceability**.

---

**Next: [Part 4: Green tests, broken service](4-green-tests-broken-service.md)**
