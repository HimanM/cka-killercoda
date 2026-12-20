## W18 · Mount settings and select a single Secret key

### Supply a directory of public settings and expose only one Secret key to a consumer. The existing shop/app-config ConfigMap contains a key called mode. The existing db-secret holds DB_PASSWORD. Keep the credential out of logs.

Run Pod shop/settings with container app using busybox:1.36. Keep it running. Mount volume config read-only at /etc/app. Expose only DB_PASSWORD as an environment variable of the same name.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
