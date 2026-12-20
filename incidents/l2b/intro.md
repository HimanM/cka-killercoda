## L2b · Scheduling filters and deliberate holds

### Repair 36   /   The queue controller has approved one of two scheduling gates. Let the job advance only past that gate.

Remove only queue.example/approved on shop/job. Preserve queue.example/security and the Pod UID. The remaining gate deliberately keeps this Pod unscheduled.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. If setup fails, inspect `~/.cka-start/setup.log`.
