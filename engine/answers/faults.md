# Repair lab solutions

Run B1 through B6 only on the dedicated nested kind cluster. Use a new playground for each task. B7 and B8 use the regular CKA playground.

# B1 · Install the first Pod network

Edition 10, page 307

**Task** The new exam cluster has no primary CNI. Restore ordinary Pod networking using the supplied Flannel manifest. Leave the outer host network unchanged. Verify a new Pod IP and a working DNS lookup.

## 01   Launch on the Ubuntu 4GB image

```bash
startexam B1
source ~/fault/env
kubectl config current-context
kubectl get nodes
kubectl -n drill describe pod probe
```

In an automatic scenario skip the first line. The only permitted context is kind-exam. A fresh kubeadm API can run host-network components before normal Pods can obtain a sandbox.

## 02   Verify the intended range

```bash
kubectl get node exam-control-plane -o jsonpath='{.spec.podCIDR}'
grep Network ~/fault/flannel.yaml
kubectl get ds -A
```

The node range must fall inside 10.77.0.0/16. The supplied manifest is pinned and adjusted for this lab. The ordinary CKA playground already has a network. Stop if you see an existing primary provider here.

## 03   Install and prove it works

```bash
kubectl apply -f ~/fault/flannel.yaml
kubectl -n kube-flannel rollout status ds/kube-flannel-ds
kubectl wait node/exam-control-plane --for=condition=Ready --timeout=180s
kubectl -n kube-system rollout status deploy/coredns
kubectl -n drill get pod probe -o wide
kubectl -n drill exec probe -- nslookup kubernetes.default.svc.cluster.local
verifyexam B1
```

The probe needs an address and CoreDNS needs a ready endpoint. A successful API submission alone proves neither. If Pod creation stalls, read events for image pull failures before changing the network.

> **Tip** Flannel alone supplies Pod connectivity. Standard NetworkPolicy requires a separate enforcing implementation. Use B7 for an enforcement exercise on the stock Cilium playground.


# B2 · Recover a removed Flannel agent

Edition 10, page 308

**Task** A maintenance action removed the node networking DaemonSet after a successful baseline. Existing traffic may still work. Recover the missing component from the supplied manifest without rebuilding the cluster.

## 01   Confirm the missing layer

```bash
startexam B2
source ~/fault/env
k config current-context
k -n kube-flannel get ds,pods,cm
docker exec exam-control-plane ls /etc/cni/net.d
k -n drill get pod probe -o wide
```

The launcher first establishes a working Flannel network. It then removes only the DaemonSet. A surviving config file or a running Pod cannot tell you that the agent is still present. Keep the existing namespace, permissions and address plan.

## 02   Reconcile the pinned installation

```bash
k apply -f ~/fault/flannel.yaml
k -n kube-flannel rollout status ds/kube-flannel-ds --timeout=180s
k -n kube-flannel get pods -o wide
k get node exam-control-plane
```

The manifest contains the same network definition used at bootstrap. Reapplying it restores the absent controller while keeping the other matching objects.

## 03   Test a fresh sandbox

```bash
k -n drill run fresh --image=busybox:1.36 --restart=Never -- sleep 600
k -n drill wait pod/fresh --for=condition=Ready --timeout=120s
k -n drill get pods -o wide
k -n drill exec fresh -- nslookup kubernetes.default.svc.cluster.local
verifyexam B2
```

The verifier checks the agent and original probe. The fresh Pod is independent evidence that the runtime can still invoke CNI ADD.

> **Tip** Skip the launch command in a native scenario. Run the source line in every new terminal and confirm kind-exam. If the initial pre-fault test failed, start a new environment after correcting image or Docker access.


# B3 · DNS fails while the servers are healthy

Edition 10, page 309

**Task** The isolated cluster passed its first DNS test. The probe now times out resolving kubernetes.default. Preserve the existing DNS Service address and both DNS transports. Restore discovery without replacing CoreDNS.

## 01   Compare the Service and servers

```bash
startexam B3
source ~/fault/env
k config current-context
k -n drill exec probe -- cat /etc/resolv.conf
k -n kube-system get svc kube-dns -o yaml
k -n kube-system get pods --show-labels
k -n kube-system get endpointslice -l kubernetes.io/service-name=kube-dns
```

The DNS Pods can be healthy while the Service selects nothing. Compare the selector on the Service to k8s-app on the running DNS Pods. Preserve the IP configured in the probe’s resolver.

## 02   Repair only the mismatch

```bash
k -n kube-system edit svc kube-dns
```

**Service spec excerpt**

```yaml
selector:
  k8s-app: kube-dns
```

Change the value under spec.selector. Editing metadata.labels would merely change how other tools find the Service object.

## 03   Wait for endpoints and retest

```bash
k -n kube-system get endpointslice -l kubernetes.io/service-name=kube-dns
k -n drill exec probe -- cat /etc/resolv.conf
k -n drill exec probe -- nslookup kubernetes.default.svc.cluster.local
verifyexam B3
```

> **Tip** Use only kind-exam. In a native scenario omit startexam. An immediate NXDOMAIN proves a DNS response arrived. A timeout here points first to server reachability and ready destinations.


# B4 · Repair the API with kubectl offline

Edition 10, page 310

**Task** The API process exits after a manifest edit. Recover access in the isolated exam cluster. Preserve the original etcd data and PKI. A copy of the correct manifest is available inside the training node.

## 01   Work below the failed API

```bash
startexam B4
source ~/fault/env
k config current-context
k --request-timeout=4s get --raw=/readyz
docker exec -it exam-control-plane bash
crictl ps -a --name kube-apiserver
crictl logs CONTAINER_ID 2>&1 | tail -25
```

The node shell is inside the disposable Docker container. Replace CONTAINER_ID with the latest failed API container. A connection refusal can come from the API process calling its own dependency.

## 02   Compare both sides inside the node

```bash
cd /etc/kubernetes/manifests
grep -- --listen-client-urls etcd.yaml
grep -- --etcd-servers kube-apiserver.yaml
diff -u /root/api.original kube-apiserver.yaml
```

The client listener is 2379. The API manifest points to 2399. Check that the difference is confined to this endpoint before using the known-good copy.

## 03   Restore the single static manifest

```bash
cp kube-apiserver.yaml /root/api.failed
cp /root/api.original kube-apiserver.yaml
crictl ps --name kube-apiserver
exit
k get --raw='/readyz?verbose'
k -n drill get pods
verifyexam B4
```

Allow time for kubelet reconciliation and retry the readiness check. The verifier checks the original cluster identity and DNS in addition to the repaired endpoint.

> **Tip** Skip startexam in an automatic launch. Never perform this exercise on the outer host. Backups belong outside the watched manifest directory. A bad endpoint alone is no reason to restore a database.


# B5 · Restore forwarding for a new Service

Edition 10, page 311

**Task** The exam cluster still has a working network, but a newly exposed site cannot be reached through its Service. Identify the missing forwarding process and restore it without touching the existing application.

## 01   Prove which implementation should exist

```bash
startexam B5
source ~/fault/env
k config current-context
k -n drill get pods,svc -o wide
k -n drill get endpointslice
k -n kube-system get ds kube-proxy -o wide
k -n kube-system describe ds kube-proxy
k get node exam-control-plane --show-labels
```

This cluster uses Flannel and kube-proxy. A DaemonSet with zero desired Pods can be excluded by its own selector. An older Service may still have surviving forwarding rules.

## 02   Remove only the accidental selector

```bash
k -n kube-system edit ds kube-proxy
```

Under spec.template.spec.nodeSelector remove drill.invalid/pool with value retired. Preserve the existing Linux selector and all other settings. The controller should create a Pod on the training node.

## 03   Verify the new path

```bash
k -n kube-system rollout status ds/kube-proxy --timeout=120s
k -n drill rollout status deploy/site --timeout=120s
k -n drill exec probe -- nslookup site
k -n drill exec probe -- wget -T 3 -O- http://site/
verifyexam B5
```

The final check requires an HTTP response with the nginx welcome page. If DNS still fails, test the numeric Service IP and compare the EndpointSlice addresses to the running Pods.

> **Tip** Omit startexam in native scenarios. The stock CKA session used Cilium in replacement mode. A missing kube-proxy there was expected. Use this repair only in the isolated kind-exam environment.


# B6 · Recover an absent scheduler

Edition 10, page 312

**Task** Existing Pods still serve requests. A new Pod has no assigned node and receives no scheduling decision. Restore the scheduler without assigning the Pod by hand.

## 01   Separate absent decisions from rejected placement

```bash
startexam B6
source ~/fault/env
k config current-context
k get node exam-control-plane
k -n drill describe pod waiting
k -n kube-system get pods -l component=kube-scheduler
docker exec exam-control-plane crictl ps -a --name kube-scheduler
```

An unsatisfied constraint normally generates FailedScheduling. A silent queue with a healthy node and no scheduler points to the component responsible for assignment.

## 02   Locate the displaced file

```bash
docker exec -it exam-control-plane bash
ls /etc/kubernetes/manifests
ls -l /root/kube-scheduler.yaml
grep -E 'image:|kubeconfig' /root/kube-scheduler.yaml
```

Confirm the original file is missing from the watched directory. Inspect the supplied scheduler manifest and verify its client path. Restore only the original file.

```bash
mv /root/kube-scheduler.yaml /etc/kubernetes/manifests/
crictl ps --name kube-scheduler
exit
```

## 03   Let the original Pod progress

```bash
k -n drill wait pod/waiting --for=condition=Ready --timeout=180s
k -n drill get pod waiting -o wide
k -n kube-system get lease kube-scheduler
verifyexam B6
```

A successful assignment and a Ready container are separate milestones. A registry failure after assignment points to another problem. Keep the original Pod to prove that queued work recovered.

> **Tip** Use only kind-exam. Omit the launch command if Killercoda has prepared the scenario. The outer host and its own static manifests are never part of this repair.


# B7 · Find the extra Cilium deny rule

Edition 10, page 313

**Task** In namespace cilium-drill the standard ingress policy allows role=client to app=api on TCP 8080. The authorized client still fails. Remove only the obsolete Cilium deny object, preserve the Kubernetes policy and demonstrate that the wrong client remains blocked.

## 01   Inspect both policy APIs

```bash
startexam B7
k -n cilium-drill get pods --show-labels
k -n cilium-drill get netpol,cnp
k -n cilium-drill get cnp retired -o yaml
k -n cilium-drill get netpol protect -o yaml
```

Use the regular CKA playground with CiliumNetworkPolicy installed. The Cilium ingressDeny selects the same API Pods and blocks the very client that the standard rule permits. An explicit Cilium deny has precedence over an allow.

## 02   Compare the same two requests

```bash
k -n cilium-drill exec good -- wget -T 3 -O- http://api/health
k -n cilium-drill exec bad -- wget -T 3 -O- http://api/health
```

Confirm the server is Ready and api has a ready endpoint. Before repair both calls should fail. Check whether the names resolve before treating a failure as enforcement evidence.

## 03   Remove only the retired rule

```bash
k -n cilium-drill delete cnp retired
k -n cilium-drill get netpol protect
k -n cilium-drill exec good -- wget -T 3 -O- http://api/health
k -n cilium-drill exec bad -- wget -T 3 -O- http://api/health
verifyexam B7
```

Expect ok from good and a failed connection from bad. The verifier sends both requests. Allow time for endpoint policy updates. Keep the original Kubernetes policy in place.

> **Tip** No CNI replacement is required. This fault is confined to the new namespace. In an automatic session omit the startexam line.


# B8 · Replace a broken Helm release

Edition 10, page 314

**Task** The disposable release courier in courier-lab was installed from the wrong chart. Uninstall it, then install the supplied agent chart under the same release name. Use lab.yaml and override image.tag to the string 1.29. Keep the namespace and verify that two replicas are available.

## 01   Check ownership and impact

```bash
startexam B8
cd ~/cka-mock/release
helm list -n courier-lab
helm get manifest courier -n courier-lab
helm history courier -n courier-lab
k -n courier-lab get deploy,svc,pvc
```

The starter release is a disposable chart with a single ConfigMap. Record its name before removal. No persistent storage is part of this exercise. Check that the intended scope is courier-lab.

## 02   Preview the replacement

```bash
helm lint ./agent -f lab.yaml
helm template courier ./agent -n courier-lab -f lab.yaml \
  --set-string image.tag=1.29
```

Confirm the name, target namespace, image and replica count in the rendered Deployment. The task explicitly requires replacement. Using upgrade would preserve release history and fail the fresh-install requirement.

## 03   Replace and verify

```bash
helm uninstall courier -n courier-lab
helm install courier ./agent -n courier-lab -f lab.yaml \
  --set-string image.tag=1.29
helm history courier -n courier-lab
k -n courier-lab rollout status deploy/courier --timeout=180s
k -n courier-lab get cm,deploy
verifyexam B8
```

Expect the old ConfigMap to be gone and the new release to be at revision one. Confirm two available replicas. Chart metadata may still show a different application version from the effective image.

> **Tip** Use the standard Kubernetes playground. Skip startexam in an automatic scenario. An uninstall is appropriate here because the assignment explicitly requires it and the original chart contains only disposable configuration.
