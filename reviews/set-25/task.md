## L26a · A broken tunnel or an overlapping subnet

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Network 05   /   Small replies work between nodes. Large transfers stall. Confirm whether the path can carry the interface MTU.

**Question**

Interface property and IPv4 ping flag pair for prohibiting fragmentation

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L26a.answer`

Select **Check** after solving. For details run `verifyexam L26a`. Read the prompt again with `cat ~/L26a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Keep source and destination fixed and vary payload size. Small replies with failing large transfers suggest a path MTU problem. Account for encapsulation overhead and repeat the larger transfer after repair.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **services networking**. Choose [Services, Load Balancing, and Networking](https://kubernetes.io/docs/concepts/services-networking/), then use Ctrl+F for `Pod network`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/L26a.answer`

```plain
MTU -M do
```{{copy}}

```bash
ip -br link
ip route get 192.0.2.12
ping -4 -M do -s 1472 -c 2 192.0.2.12
ping -4 -M do -s 1372 -c 2 192.0.2.12
```{{copy}}

On Linux with iputils, add 28 bytes for ordinary IPv4 and ICMP headers. These probes test 1500 and 1400 bytes on the selected path. Compare with the Pod path and overlay overhead. Verify the CNI MTU and path MTU discovery before changing anything. Retest a large application transfer.

</details>

Terminal help: `startexam help L26a`
