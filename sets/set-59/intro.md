**X22b · Create an HPA or edit one in place**

#### B   A different cluster already has an HPA called storefront targeting web. Keep its memory metric and behavior rules. Change the CPU utilization target to 55 and the upper bound to 10.

Namespace shop. The existing autoscaler has a memory target of 70% and two stabilization windows. Preserve them.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
