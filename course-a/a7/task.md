## A7 · Add a highly available control plane

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A stacked-etcd cluster was initialized with api.lab:6443. Add cp2 and cp3 through the existing TCP load balancer. Determine how many member failures a three-member store tolerates.

**Question**

Voters needed for quorum, then simultaneous voter failures tolerated after both joins

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/A7.answer`

Select **Check** after solving. For details run `verifyexam A7`. Read the prompt again with `cat ~/A7.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

External etcd has separate membership. Adding an API server there does not add an etcd voter. When quorum survives, follow the member replacement procedure for that topology.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Check the stable control-plane endpoint and the current voting members. Join one control plane at a time and confirm API readiness and member health before moving to the next.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubeadm high availability**. Choose [Creating Highly Available Clusters with kubeadm](https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/high-availability/), then use Ctrl+F for `control plane`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/A7.answer`

```plain
2 1
```{{copy}}

**Plan the endpoint and quorum**

The load balancer forwards to healthy API servers on 6443. Its DNS name belongs in the serving certificate. Each control plane needs a unique address. Verify connectivity and clock synchronization first. Preserve a backup before changing membership.

Voting members · Majority and failure tolerance  

1 or 2 · One of one or two of two. Neither arrangement can lose a voter.  

3 · Two votes required. One voter can be lost.  

5 · Three votes required. Two voters can be lost.  

**Join one healthy node at a time**

On the existing control plane, generate a short-lived join command and upload shared certificates. Keep both the token and the printed decryption key private. The uploaded certificates are normally removed after two hours.

```bash
sudo kubeadm token create --print-join-command
sudo kubeadm init phase upload-certs --upload-certs
```{{copy}}

Replace TOKEN, HASH and KEY with the trusted output values. Use the new node’s actual IP. Keep the sha256 prefix exactly once.

```bash
sudo kubeadm join api.lab:6443 --token TOKEN \
  --discovery-token-ca-cert-hash sha256:HASH \
  --control-plane --certificate-key KEY \
  --apiserver-advertise-address=10.0.0.12
```{{copy}}

Verify readiness, local static Pods and the API through the balancer. With the T4 environment run etcdctl member list and etcdctl endpoint health --cluster. Add the healthy backend before repeating for cp3.

External etcd has separate membership. Adding an API server there does not add an etcd voter. When quorum survives, follow the member replacement procedure for that topology.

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

Terminal help: `startexam help A7`
