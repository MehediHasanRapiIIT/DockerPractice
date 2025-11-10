# Docker Commands

This file documents the Docker commands used in this project.

## Local Development Environments

These commands are used for the `python` and `testapp` applications.

### `docker-compose up`

This command starts the services defined in the `docker-compose.yml` file.

**Example:**

```bash
# In the python or testapp directory
docker-compose up
```

### `docker-compose up --build`

This command builds the images and starts the containers.

**Example:**

```bash
# In the python or testapp directory
docker-compose up --build
```

### `docker-compose down`

This command stops and removes the containers, networks, and volumes created by `docker-compose up`.

**Example:**

```bash
# In the python or testapp directory
docker-compose down
```

### `docker-compose exec`

This command allows you to run a command inside a running container.

**Example:**

```bash
# In the python directory
docker-compose exec pythonapp bash
```

### `docker-compose ps`

This command lists the containers for the services defined in the `docker-compose.yml` file.

**Example:**

```bash
# In the python or testapp directory
docker-compose ps
```

### `docker-compose logs`

This command shows the logs from the services.

**Example:**

```bash
# In the python or testapp directory
docker-compose logs
```

### `docker-compose build`

This command builds the services.

**Example:**

```bash
# In the python or testapp directory
docker-compose build
```

### `docker-compose pull`

This command pulls the service images.

**Example:**

```bash
# In the python or testapp directory
docker-compose pull
```

### `docker-compose push`

This command pushes the service images.

**Example:**

```bash
# In the python or testapp directory
docker-compose push
```

### `docker-compose start`

This command starts the services.

**Example:**

```bash
# In the python or testapp directory
docker-compose start
```

### `docker-compose stop`

This command stops the services.

**Example:**

```bash
# In the python or testapp directory
docker-compose stop
```

### `docker-compose restart`

This command restarts the services.

**Example:**

```bash
# In the python or testapp directory
docker-compose restart
```

### `docker-compose down -v`

This command stops and removes the containers, networks, and volumes.

**Example:**

```bash
# In the python or testapp directory
docker-compose down -v
```

### `docker-compose up -d`

This command starts the services in detached mode.

**Example:**

```bash
# In the python or testapp directory
docker-compose up -d
```

### `docker-compose down --rmi all`

This command stops containers and removes all images.

**Example:**

```bash
# In the python or testapp directory
docker-compose down --rmi all
```

### `docker-compose up --no-recreate`

This command starts the services but does not recreate them if they already exist.

**Example:**

```bash
# In the python or testapp directory
docker-compose up --no-recreate
```

### `docker-compose up --force-recreate`

This command recreates the containers even if their configuration and image haven't changed.

**Example:**

```bash
# In the python or testapp directory
docker-compose up --force-recreate
```

### `docker-compose up --build --force-recreate`

This command builds the images and recreates the containers.

**Example:**

```bash
# In the python or testapp directory
docker-compose up --build --force-recreate
```

### `docker-compose rm`

This command removes stopped service containers.

**Example:**

```bash
# In the python or testapp directory
docker-compose rm
```

### `docker-compose run`

This command runs a one-off command on a service.

**Example:**

```bash
# In the python or testapp directory
docker-compose run web rake db:migrate
```

### `docker-compose scale`

This command sets the number of containers for a service.

**Example:**

```bash
# In the python or testapp directory
docker-compose scale web=3
```

## Pre-existing/Managed Environment

These commands were found in the project's context and are likely used for managing a pre-existing environment.

### `docker --version`

This command shows the installed Docker version.

**Example:**

```bash
docker --version
```

### `docker start`

This command starts one or more stopped containers.

**Example:**

```bash
docker start <container_name>
```

### `docker exec`

This command runs a command in a running container. It's often used for configuration.

**Example:**

```bash
docker exec <container_name> <command>
```

### `docker compose start`

This command starts services.

**Example:**

```bash
# In a directory with a docker-compose.yml file
docker compose start
```

### `docker ps`

This command lists all running containers.

**Example:**

```bash
docker ps
```

### `docker logs [container_name]`

This command fetches the logs of a container.

**Example:**

```bash
docker logs <container_name>
```

### `docker stop [container_name]`

This command stops a running container.

**Example:**

```bash
docker stop <container_name>
```

### `docker rm [container_name]`

This command removes a stopped container.

**Example:**

```bash
docker rm <container_name>
```

### `docker images`

This command lists all images.

**Example:**

```bash
docker images
```

### `docker rmi [image_id]`

This command removes an image.

**Example:**

```bash
docker rmi <image_id>
```

### `docker build -t [image_name] .`

This command builds an image from a Dockerfile.

**Example:**

```bash
docker build -t my-image .
```

### `docker run -p [host_port]:[container_port] [image_name]`

This command runs a container from an image and maps a port.

**Example:**

```bash
docker run -p 8080:80 my-image
```

### `docker pull [image_name]`

This command pulls an image from a registry.

**Example:**

```bash
docker pull nginx
```

### `docker push [image_name]`

This command pushes an image to a registry.

**Example:**

```bash
docker push my-image
```

### `docker volume ls`

This command lists all volumes.

**Example:**```bash
docker volume ls
```

### `docker volume rm [volume_name]`

This command removes a volume.

**Example:**

```bash
docker volume rm my-volume
```

### `docker network ls`

This command lists all networks.

**Example:**

```bash
docker network ls
```

### `docker network rm [network_name]`

This command removes a network.

**Example:**

```bash
docker network rm my-network
```

### `docker system prune`

This command removes all unused containers, networks, images (both dangling and unreferenced), and optionally, volumes.

**Example:**

```bash
docker system prune
```

## Pre-existing/Managed Environment

These commands were found in the project's context and are likely used for managing a pre-existing environment.

### `docker --version`

This command shows the installed Docker version.

**Example:**

```bash
docker --version
```

### `docker start`

This command starts one or more stopped containers.

**Example:**

```bash
docker start <container_name>
```

### `docker exec`

This command runs a command in a running container. It's often used for configuration.

**Example:**

```bash
docker exec <container_name> <command>
```

### `docker compose start`

This command starts services.

**Example:**

```bash
# In a directory with a docker-compose.yml file
docker compose start
```

### `docker ps`

This command lists all running containers.

**Example:**

```bash
docker ps
```

### `docker logs [container_name]`

This command fetches the logs of a container.

**Example:**

```bash
docker logs <container_name>
```

### `docker stop [container_name]`

This command stops a running container.

**Example:**

```bash
docker stop <container_name>
```

### `docker rm [container_name]`

This command removes a stopped container.

**Example:**

```bash
docker rm <container_name>
```

### `docker images`

This command lists all images.

**Example:**

```bash
docker images
```

### `docker rmi [image_id]`

This command removes an image.

**Example:**

```bash
docker rmi <image_id>
```

### `docker build -t [image_name] .`

This command builds an image from a Dockerfile.

**Example:**

```bash
docker build -t my-image .
```

### `docker run -p [host_port]:[container_port] [image_name]`

This command runs a container from an image and maps a port.

**Example:**

```bash
docker run -p 8080:80 my-image
```

### `docker pull [image_name]`

This command pulls an image from a registry.

**Example:**

```bash
docker pull nginx
```

### `docker push [image_name]`

This command pushes an image to a registry.

**Example:**

```bash
docker push my-image
```

### `docker volume ls`

This command lists all volumes.

**Example:**```bash
docker volume ls
```

### `docker volume rm [volume_name]`

This command removes a volume.

**Example:**

```bash
docker volume rm my-volume
```

### `docker network ls`

This command lists all networks.

**Example:**

```bash
docker network ls
```

### `docker network rm [network_name]`

This command removes a network.

**Example:**

```bash
docker network rm my-network
```

### `docker system prune`

This command removes all unused containers, networks, images (both dangling and unreferenced), and optionally, volumes.

**Example:**

```bash
docker system prune
```
