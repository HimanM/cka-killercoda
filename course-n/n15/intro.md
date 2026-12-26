**Written checkpoint.** No cluster resources are provisioned.

In namespace `shop` for host `store.lab`, route requests with header `X-Track` set to `preview` to Service `canary` (port `80`), and split all other traffic between Services `stable` and `canary` (port `80`) in a `9` to `1` ratio.

### Question

Give stable and canary weights for non-preview requests, reduced to the smallest integers

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/N15.answer`.

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
