Inside `exam-worker`, interface `flannel.1` has an oversized MTU for IPv4 VXLAN encapsulation. Repair the MTU of interface `flannel.1` on `exam-worker` to the underlay `eth0` MTU minus `50` bytes.

Use cluster context `kind-exam` (environment file `~/fault/env`) with nodes `exam-control-plane` and `exam-worker`. Verify the corrected `flannel.1` MTU directly inside `exam-worker`.

Select **Check** when finished.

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

Terminal help: startexam help L26a
