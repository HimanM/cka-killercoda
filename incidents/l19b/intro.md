## L19b · Drain blocked and high priority waiting

### Repair 35   /   A high-priority Pod remains Pending. All matching workers are tainted and preemption is Never.

exam-worker represents w2. Get the batch Deployment in drill running there. Keep disk=ssd, dedicated=batch:NoSchedule and the existing scheduling requirements. Add only a precise toleration. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
