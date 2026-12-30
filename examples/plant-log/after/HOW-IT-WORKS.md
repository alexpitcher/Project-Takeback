# How Plant Log works

**What runs:** one small Python program, `app.py`, inside a container. The container is a throwaway copy of the app. Docker replaces it whenever the app is updated.

**Where the plants are saved:** in the `data` folder next to this file. `compose.yaml` connects that folder to the container. If that line goes, so do the plants.

**Change something:** edit `app.py`, then run `docker compose up -d --build`. Open http://localhost:8000 and check the list is still there.

**Make a backup:**

```sh
docker compose stop
cp -r data data-backup
docker compose start
```

**Go back to the backup:**

```sh
docker compose stop
mv data data-old
cp -r data-backup data
docker compose start
```

**It's gone and I don't know why:** run `docker compose ps`. If nothing is listed, the app isn't running. If the `data` folder is there, the plants are too. Run `docker compose up -d`.
