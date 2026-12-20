## A19 · Reconstruct settings when the API is down

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

No ConfigMap is reachable. Decide which values are sufficiently established to restore a missing manifest and which need more evidence. Keep surviving state untouched.

**Question**

Name the API server flags for the Service CIDR and datastore endpoints

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A19.answer`

Select **Check** after solving. For details run `verifyexam A19`. Read the prompt again with `cat ~/A19.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

A certificate may cover several addresses. A SAN establishes coverage, not which address the balancer currently owns. Stop when the proposed identity or storage topology is still ambiguous.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the recorded kubeadm settings with the live manifests. Preserve service CIDR, endpoint, certificates and version. A generated default is only a starting point when original settings are missing.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm config**. Choose [kubeadm Configuration (v1beta4)](https://kubernetes.io/docs/reference/config-api/kubeadm-config.v1beta4/), then use Ctrl+F for `ClusterConfiguration`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A19.answer`

```plain
--service-cluster-ip-range --etcd-servers
```{{copy}}

**01   Gather independent records**

```bash
sudo -i
ip -br addr
ip route
crictl info
cd /etc/kubernetes/manifests
grep -E 'advertise-address|service-cluster|etcd-|image:' kube-apiserver.yaml
grep -E 'cluster-cidr|allocate-node-cidrs|image:' kube-controller-manager.yaml
grep -E 'data-dir|client-urls|peer-urls|name=' etcd.yaml
grep -E 'clusterDNS|clusterDomain|cgroupDriver' /var/lib/kubelet/config.yaml
cat /var/lib/kubelet/instance-config.yaml
```{{copy}}

If any file is missing, use an authenticated backup or surviving peer. Peer-specific advertise addresses, member names and local mount paths must still match this host.

Question · Evidence and decision  

API address or VIP? · localAPIEndpoint identifies this API instance. controlPlaneEndpoint is the shared address used by clients. Compare kubeconfigs, load-balancer records and certificate SANs.  

Which network? · Extract the Service range and Pod allocation flags separately. Check the CNI pool source and DNS address. Do not infer Pod CIDR solely from serviceClusterIPRange.  

Which data? · An external etcd URL does not justify generating a local member. Check actual mounts, client URLs and peer topology before touching data.  

Which version? · Read running or saved image tags and kubeadm version. Preserve component flags, audit files, encryption configuration and host volumes.  

**02   Match the proposed change to the evidence**

```bash
openssl x509 -in /etc/kubernetes/pki/apiserver.crt \
  -noout -ext subjectAltName
kubeadm config validate --config /root/recovery.yaml
```{{copy}}

A certificate may cover several addresses. A SAN establishes coverage, not which address the balancer currently owns. Stop when the proposed identity or storage topology is still ambiguous.

**Distinguish the shared endpoint from a node address**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
apiVersion: kubeadm.k8s.io/v1beta4
kind: ClusterConfiguration
controlPlaneEndpoint: api.lab:6443
networking:
  serviceSubnet: 10.96.0.0/12
```

</details>

Terminal help: `startexam help A19`
