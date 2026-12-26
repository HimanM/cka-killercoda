Configure container `app` in Deployment `checkout` in namespace `shop` with environment variables from a `ConfigMap` and a `Secret`:
- Create `ConfigMap` `settings` in namespace `shop` with key `MODE` set to `prod`, and map it to environment variable `MODE`.
- Create `Secret` `api-key` in namespace `shop` with key `API_TOKEN` populated from `~/token`, and map it to environment variable `API_TOKEN`.
- Use individual `configMapKeyRef` and `secretKeyRef` references rather than `envFrom`.

File `~/token` is provided on disk. Verify `MODE` is `prod` in the running Pod without printing the Secret value.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
