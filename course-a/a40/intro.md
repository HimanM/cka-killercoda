Configure namespace-scoped workload creation permissions using a reusable `ClusterRole`.

- Create ClusterRole `workload-creator` granting only `create` on `deployments`, `statefulsets`, and `daemonsets` in API group `apps`.
- Create ServiceAccount `deployer` in namespace `ci-ops`.
- Create RoleBinding `deployer-bind` in namespace `ci-ops` binding ClusterRole `workload-creator` to ServiceAccount `deployer` in namespace `ci-ops`.
- Ensure `deployer` has no workload creation permissions in namespace `other-ops`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
