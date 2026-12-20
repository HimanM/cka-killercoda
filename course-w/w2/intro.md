## W2 · Deliver configuration without leaks

### Set MODE=prod from a ConfigMap and API_TOKEN from a file-backed Secret in container app of shop/checkout. Rotate the configuration later without printing the token.

Setup provides ~/token. Create settings and api-key. Check the initial prod state before rotating.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
