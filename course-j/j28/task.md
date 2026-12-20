## J28 · A small response works, a large one stalls

A Flannel VXLAN cluster has a 1500-byte IPv4 underlay. A remote HTTP health check succeeds. A large response from the same server hangs. The same transfer works locally. Test the path before blaming DNS or changing the application.

Adapted lab. Repair the interface MTU inside exam-worker. Use the underlay MTU minus 50 bytes for IPv4 VXLAN. Verify the corrected flannel.1 setting. This lab grades the interface, not an external WAN. Use only kind-exam. Run `source ~/fault/env` in every terminal. Enter the node with `docker exec -it exam-control-plane bash` or `docker exec -it exam-worker bash`. Use the actual lab names and IPs.

Select **Check** after solving. For details run `verifyexam J28`. Read the prompt again with `cat ~/J28.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Subtract the VXLAN overhead from this node’s underlay MTU.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Keep source and destination fixed and vary payload size. Small replies with failing large transfers suggest a path MTU problem. Account for encapsulation overhead and repeat the larger transfer after repair.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **services networking**. Choose [Services, Load Balancing, and Networking](https://kubernetes.io/docs/concepts/services-networking/), then use Ctrl+F for `Pod network`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Only in the dedicated lab. Run `source ~/fault/env` and confirm `kind-exam` first.



```bash
docker exec -it exam-worker bash
cat /sys/class/net/eth0/mtu
ip link set flannel.1 mtu CORRECT_MTU
exit
```{{copy}}

Replace CORRECT_MTU with the printed value minus 50.

**Read node networking evidence alongside CNI logs**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  podCIDR: 10.244.1.0/24
status:
  conditions:
    - type: Ready
      status: "False"
      reason: KubeletNotReady
```

</details>

Terminal help: `startexam help J28`
