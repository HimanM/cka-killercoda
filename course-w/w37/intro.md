Create Pod `portal` in namespace `init-lab` with a shared `emptyDir` volume named `web-content`:

- Add init container `prepare` using image `busybox:1.36` that writes `<h1>Ready</h1>` to `index.html` inside volume `web-content`.
- Add main container `web` using image `nginx:1.27` exposing container port `80` and mounting volume `web-content` at `/usr/share/nginx/html`.
- Verify that Pod `portal` is `Ready` and serves `<h1>Ready</h1>` from `/usr/share/nginx/html/index.html`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
