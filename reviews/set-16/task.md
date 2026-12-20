## J28 · A small response works, a large one stalls

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A Flannel VXLAN cluster has a 1500-byte IPv4 underlay. A remote HTTP health check succeeds. A large response from the same server hangs. The same transfer works locally. Test the path before blaming DNS or changing the application.

**Question**

Assuming 50 bytes VXLAN overhead, give the inner MTU then IPv4 ICMP payload size for a full-size probe

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J28.answer`

Select **Check** after solving. For details run `verifyexam J28`. Read the prompt again with `cat ~/J28.txt`. Verify runtime behavior separately.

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

Save this line in `~/J28.answer`

```plain
1450 1422
```{{copy}}

**01   Hold the client and backend constant**

```bash
alias k=kubectl
k -n tools get pod probe -o wide
k -n shop get pod -l app=web -o wide
k -n tools exec probe -- wget -T 3 -O- http://10.244.2.8:8080/health
k -n tools exec probe -- wget -T 8 -O /dev/null http://10.244.2.8:8080/file
k -n tools exec probe -- ip link show eth0
```{{copy}}

Use the actual Pod IP, listener and known small and large paths. Repeat from a comparable client on the backend’s node. Confirm the file exists and the server receives both requests. A 404 or authorization error has a different explanation.

**02   On the client node, identify the underlay and tunnel**

```bash
ip route get 10.0.0.12
ip -d link show type vxlan
ip link show
sudo cat /run/flannel/subnet.env
ping -4 -M do -s 1472 -c 3 10.0.0.12
```{{copy}}

Use the actual remote node IP and an iputils ping with permission to send ICMP. A 1472-byte payload plus 8 ICMP and 20 IPv4 header bytes gives a 1500-byte packet. This probes one underlay path. A firewall can drop ICMP even when TCP works.

**03   Work out which MTU is plausible**

With ordinary VXLAN over IPv4, allow 50 bytes for the inner Ethernet header and outer encapsulation. A 1500-byte effective underlay leaves 1450 bytes for the inner IP packet. A 1500-byte Pod interface is suspect on this path. Additional tunnels and IPv6 change the arithmetic.

Compare both nodes. Correct the verified MTU in the network provider’s configuration only when authorized. Recreate a disposable client if required, then repeat the same large HTTP request. Do not apply a universal 1450 setting.

</details>

Terminal help: `startexam help J28`
