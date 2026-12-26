Audit and renew the serving certificate for `kube-apiserver` on `controlplane`.

- Check cluster certificate expiration and save the pre-renewal line for `apiserver` to `~/apiserver-cert-expiry.txt`.
- Renew only the `apiserver` certificate without renewing `apiserver-kubelet-client` or other certificates.
- Ensure the running API server on `127.0.0.1:6443` serves the renewed certificate and the cluster remains healthy.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
