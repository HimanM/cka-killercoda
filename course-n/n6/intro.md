Create a `NetworkPolicy` named `client-egress` in namespace `tools`:
- Apply to Pods with label `role=client` in namespace `tools` (`policyTypes: ["Egress"]`).
- Allow egress DNS traffic (`UDP` and `TCP` port `53`) to `kube-dns` Pods (`k8s-app=kube-dns`) in namespace `kube-system`.
- Allow egress on `TCP` port `8080` to Pods with label `app=api` in namespace `shop`.

The backend server and test client Pods are already deployed.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
