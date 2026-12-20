## W15 · Scale to zero from a queue metric

**Written checkpoint.** No resources are provisioned.

### At idle, a worker should consume no replicas. At least one signal must remain measurable when there are no Pods. Use the existing queue-worker Deployment in shop and an adapter exposing queue_messages_ready.

### Question

Choose External for a metric outside Kubernetes. Give the metric name and minimum replica count

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/W15.answer`

---

**Written review on Kubernetes.** This step grades a short answer. It does not inject the incident.

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
