## W14 · Patch the generated HPA locally

### Generate a new shop/web autoscaler, use two metrics and set a 300-second scale-down window without opening an editor. CPU should average 250m per Pod and memory utilization should average 70%.

Use 2 to 8 replicas. Save ~/final.yaml. Do not install the HPA.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
