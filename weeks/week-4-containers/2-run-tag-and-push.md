# Part 2: Run, tag and push

[Week 4](README.md) › Part 2 of 4

Run your images as containers, then tag them and push them to a registry.

---

## 4. Run a container

```
docker run --rm -p 8000:8000 -e PRODUCTS_FILE=/data/products.json -v "${PWD}/data:/data" orders
```
- `-p 8000:8000` connects port 8000 on your laptop to port 8000 in the container. Without it, nothing outside the container can reach the service.
- `-e PRODUCTS_FILE=/data/products.json` sets an environment variable inside the container.
- `-v "${PWD}/data:/data"` shares your repo's `data` folder with the container, as `/data`. `${PWD}` is the current folder.
- `--rm` removes the container when it stops.

In a second terminal:
```
curl.exe http://localhost:8000/products
```
**You'll see** the products, served from inside a container. Press **Ctrl+C** in the first terminal to stop it.

### Run it in the background

```
docker run -d --name orders-test -p 8000:8000 -e PRODUCTS_FILE=/data/products.json -v "${PWD}/data:/data" orders
```
`-d` runs the container in the background, and `--name` gives it a name. Now look at it:
```
docker ps
docker logs orders-test
```
- `docker ps` lists running containers.
- `docker logs` shows what the service printed: Uvicorn's start-up lines.

Stop and remove it:
```
docker stop orders-test
docker rm orders-test
```

---

## 5. Registries and tags

**Official docs:** [Image registries](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-registry/), [docker image tag](https://docs.docker.com/reference/cli/docker/image/tag/)

**In plain words:** a **registry** is a server that stores images, so other machines can download them. Docker Hub is the public one, where `python:3.15-slim` and `hello-world` came from. Companies run private registries, such as GitHub Container Registry, JFrog Artifactory or Amazon ECR. CI pushes images to a registry; servers pull them from it.

An image's full name says where it lives, and which version it is:
```text
localhost:5000/orders:0.1.0
└─registry─┘ └name┘ └tag┘
```
The **tag** is the version. If you leave it out, Docker uses `latest`.

### Run a registry

For practice, run a registry on your laptop. It is itself a container:
```
docker run -d --name registry -p 5000:5000 registry:3
```

### Tag and push

Give your image a full name, pointing at that registry:
```
docker tag orders localhost:5000/orders:0.1.0
```
Push it:
```
docker push localhost:5000/orders:0.1.0
```
**You'll see** each layer pushed, then a line with `digest: sha256:...`. The **digest** is a unique fingerprint of exactly this image.

### Pull it back

Delete the image from your laptop, then pull it from the registry, the way a server would:
```
docker rmi localhost:5000/orders:0.1.0
docker pull localhost:5000/orders:0.1.0
```
**You'll see:** `Downloaded newer image for localhost:5000/orders:0.1.0`.

In week 5, your CI pipeline will do exactly this automatically on every merge, pushing to GitHub's registry.

Stop the practice registry:
```
docker stop registry
docker rm registry
```

Ship the Dockerfiles: *"Add Dockerfiles for orders and payments"*.

---

**Next: [Part 3: Docker Compose and PostgreSQL](3-docker-compose-and-postgresql.md)**
