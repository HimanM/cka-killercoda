**A14 · Build a disposable CA and client**

**Written checkpoint.** No cluster resources are provisioned.

In an isolated directory, create a disposable CA and sign a one-day client certificate for user `jane` in group `developers`. Verify both its client-authentication purpose and issuer without modifying cluster PKI.

### Question

OpenSSL verify purpose for client authentication and flag for the issuer file

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/A14.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
