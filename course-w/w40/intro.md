Update Deployment `api-server` in namespace `hardened` in place:

- Set `automountServiceAccountToken` to `false` and `terminationGracePeriodSeconds` to `45`.
- Set `runAsNonRoot` to `true`, `runAsUser` to `1000`, `readOnlyRootFilesystem` to `true`, `allowPrivilegeEscalation` to `false`, and drop `ALL` Linux capabilities.
- Mount an `emptyDir` volume at `/tmp`.
- Add a `preStop` exec lifecycle hook that sleeps for `5` seconds.
- Verify that Deployment `api-server` rolls out `Ready` and runs with user ID `1000`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
