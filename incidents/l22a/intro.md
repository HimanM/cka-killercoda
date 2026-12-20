## L22a · A certificate for the former address

### Repair 41   /   The API moved to 10.0.0.12. Its leaf certificate covers only 10.0.0.11. Retain the original CA.

Adapted lab. Use the training CA in ~/pki to issue server.crt for 10.0.0.12 with the existing server.key. Do not modify cluster PKI.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
