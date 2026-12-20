## P7 · Identify the failing extension

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Three Pods fail during startup. One reports a CRI socket error, another reports a sandbox network error, and the last reports FailedMount. Assign each incident to the appropriate component.

**Question**

Give the interface acronyms in the order of the three failures

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/P7.answer`

Select **Check** after solving. For details run `verifyexam P7`. Read the prompt again with `cat ~/P7.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

The CNI supplies Pod connectivity. NetworkPolicy enforcement depends on the implementation. The CSI driver handles storage. A working CRI can run a container while networking or storage still fails.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare group, served version and kind with API discovery. A missing mapping is earlier than reconciliation. Wait for the definition to be Established before retrying the custom object.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **custom resource definitions**. Choose [Extend the Kubernetes API with CustomResourceDefinitions](https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/), then use Ctrl+F for `served`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/P7.answer`

```plain
CRI CNI CSI
```{{copy}}

**Use the event verb**

Finding · Owner and evidence  

CRI connection fails · Kubelet calls the container runtime over a socket. Check the runtime service, socket path and enabled CRI plugin.  

FailedCreatePodSandBox · Read the full message. “Plugin failed to assign IP” points to the CNI and IP address management. A pause image pull failure belongs to the runtime.  

FailedAttachVolume · Inspect the CSI controller, storage backend, VolumeAttachment and topology.  

FailedMount · Inspect kubelet and the CSI node plugin. A missing ConfigMap or Secret can produce this event without CSI involvement.  

**Look at the node and the objects together**

```bash
kubectl -n shop describe pod orders
kubectl get pods -n kube-system -o wide
kubectl get ds -A
kubectl get csidrivers,csinodes,volumeattachments
kubectl -n shop describe pvc orders
# On the assigned worker
sudo crictl info
sudo ls -l /etc/cni/net.d /opt/cni/bin
sudo journalctl -u kubelet -n 60 --no-pager
```{{copy}}

**Worked answer**

The sandbox log says the executable bridge cannot be found in /opt/cni/bin. The intended CNI configuration references bridge and a healthy peer has that file. Restore the matching plugin package or repair its installer DaemonSet. Confirm the Pod receives an IP and a cross-node request succeeds.

The CNI supplies Pod connectivity. NetworkPolicy enforcement depends on the implementation. The CSI driver handles storage. A working CRI can run a container while networking or storage still fails.

**Check the served version and CRD establishment**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  versions:
    - name: v1
      served: true
      storage: true
status:
  conditions:
    - type: Established
      status: "True"
```

</details>

Terminal help: `startexam help P7`
