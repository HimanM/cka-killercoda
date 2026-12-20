## J31 · Read the port and target in an SRV record

**Written checkpoint.** No resources are provisioned.

### Two clients use the DNS lab from N27 and N28. One resolves the Service name, the other discovers named ports through SRV records. Explain why the second client connects to a Pod hostname and what changes when the Pod is unready.

### Question

Named port is http over TCP. Give the owner name for the peers SRV query in catalog, cluster domain cluster.local

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J31.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
