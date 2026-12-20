## P23 · Generate a Secret and update the right Pod

### From the P4 base, set DB_PASSWORD on nginx in dev. Use a generated Secret and keep its reference current.

Use ~/cka-mock/05. Build vault for dev. Generate login from password with dummy content lab-only and no newline. Prefix names with demo- and retain the hash. Check renders the overlay without applying it.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
