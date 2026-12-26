Using the training CA in `~/pki`, issue a new `~/pki/server.crt` covering IP SAN `10.0.0.12` with the existing `~/pki/server.key` while retaining `~/pki/ca.crt` and `~/pki/ca.key`.

Modify only files in `~/pki` and do not change cluster PKI.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
