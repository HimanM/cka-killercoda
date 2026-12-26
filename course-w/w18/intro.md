Create Pod `settings` in namespace `shop` with container `app` using image `busybox:1.36`:
- Mount existing `ConfigMap` `app-config` as volume `config` at `/etc/app` (`readOnly: true`).
- Expose only key `DB_PASSWORD` from existing `Secret` `db-secret` as environment variable `DB_PASSWORD` (do not use `envFrom`).
- Keep the Pod running (for example, sleeping `3600` seconds).

Do not expose any other keys from `db-secret` or print the credential to container logs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
