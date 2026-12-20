## W20 · CPU peaks during initialization

**Written checkpoint.** No resources are provisioned.

### The only worker in pool compact has 1000m of unreserved CPU. The application requests 100m, a native sidecar requests 350m and setup needs 800m. Preserve all requests. The observer is required only while the application is running.

### Question

Peak CPU with observer first and then with setup first, including units

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/W20.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
