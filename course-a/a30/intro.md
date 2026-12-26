Issue a Kubernetes client certificate for user `iris` with no groups. Generate a new RSA private key at `~/iris.key`, submit and approve a `certificates.k8s.io/v1` CertificateSigningRequest named `iris` with a `3600`-second (`1`-hour) lifetime and only `client auth` usage, and save the signed certificate PEM to `~/iris.crt`. Do not grant any RBAC roles.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
