In namespace `dns-lab`, Pod `backend` and ClusterIP Service `backend-svc` are already running.

- Using a temporary `busybox:1.36` Pod in namespace `dns-lab`, perform a DNS lookup for the Service FQDN `backend-svc.dns-lab.svc.cluster.local` and save the full lookup output to `~/service-dns.txt`.
- From the same namespace, perform a DNS lookup for the `backend` Pod DNS record (`<pod-ip-with-hyphens>.dns-lab.pod.cluster.local`) and save the full lookup output to `~/pod-dns.txt`.
- Leave Pod `backend` and Service `backend-svc` unchanged.

Select **Check** when finished.

<details><summary>Tip</summary>

Replace dots with hyphens in the backend Pod IP to form the Pod DNS hostname, and verify both outputs include the resolved IP address.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

CoreDNS publishes A records for both ClusterIP Services and individual Pods under distinct suffixes. Verify the resolved IP against the Service ClusterIP or Pod IP rather than the DNS server address.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **dns for services and pods**. Choose [DNS for Services and Pods](https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/), then use Ctrl+F for `pod.cluster.local`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Inspect the Service and Pod IP**

```bash
kubectl -n dns-lab get svc backend-svc -o wide
kubectl -n dns-lab get pod backend -o jsonpath='{.status.podIP}{"\n"}'
```{{copy}}

Convert the Pod IP dots to hyphens (for example `10.244.1.5` becomes `10-244-1-5`).

**02   Query both DNS records from a temporary BusyBox Pod**

**dns-probe.yaml**

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: dns-probe
  namespace: dns-lab
spec:
  restartPolicy: Never
  containers:
    - name: busybox
      image: busybox:1.36
      command: [sleep, "300"]
```{{copy}}

```bash
POD_IP=$(kubectl -n dns-lab get pod backend -o jsonpath='{.status.podIP}')
POD_DNS="${POD_IP//./-}.dns-lab.pod.cluster.local"

kubectl -n dns-lab run dns-probe --rm -i --restart=Never --image=busybox:1.36 -- \
  nslookup backend-svc.dns-lab.svc.cluster.local > ~/service-dns.txt

kubectl -n dns-lab run dns-probe --rm -i --restart=Never --image=busybox:1.36 -- \
  nslookup "$POD_DNS" > ~/pod-dns.txt

cat ~/service-dns.txt ~/pod-dns.txt
```{{copy}}

</details>

Terminal help: startexam help N31
