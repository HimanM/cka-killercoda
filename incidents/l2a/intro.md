## L2a · Scheduling filters and deliberate holds

### Repair 03   /   Only w2 has disk=ssd. Its taint reads dedicated=batch:NoSchedule. A matching Deployment still cannot schedule.

exam-worker represents w2. Get the batch Deployment in drill running there. Keep disk=ssd, dedicated=batch:NoSchedule and the existing scheduling requirements. Add only a precise toleration. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

---

Wait for **Ready** before working. Open the first step for **Check** and hints. Allow several minutes for the nested cluster. If setup fails, inspect `~/.cka-start/setup.log`.
