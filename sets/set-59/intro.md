**X22b · Create an HPA or edit one in place**

In namespace `shop`, update existing HorizontalPodAutoscaler `storefront` targeting Deployment `web`. Keep its memory metric and scaling behavior rules, and change the CPU utilization target to `55%` and maximum replicas to `10`.

In namespace `shop`, preserve the existing `70%` memory target and both stabilization windows on HorizontalPodAutoscaler `storefront`.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
