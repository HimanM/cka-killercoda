In namespace `dns-lab`, Pod `backend` and ClusterIP Service `backend-svc` are already running.

- Using a temporary `busybox:1.36` Pod in namespace `dns-lab`, perform a DNS lookup for the Service FQDN `backend-svc.dns-lab.svc.cluster.local` and save the full lookup output to `~/service-dns.txt`.
- From the same namespace, perform a DNS lookup for the `backend` Pod DNS record (`<pod-ip-with-hyphens>.dns-lab.pod.cluster.local`) and save the full lookup output to `~/pod-dns.txt`.
- Leave Pod `backend` and Service `backend-svc` unchanged.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
