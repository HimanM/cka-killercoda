From Pod `probe` in namespace `tools`, only `api.shop` resolves. Repair `HEALTH_URL` in Deployment `probe-client` in namespace `tools` to use the full `/health` URL, verify HTTP from `probe`, and keep CoreDNS unchanged.

Read `HEALTH_URL` before editing, update Deployment `probe-client` in namespace `tools`, and test HTTP from Pod `probe`. Wait for `api`, `probe`, and `probe-client`.

Select **Check** when finished.

<details><summary>Tip</summary>

Cross-namespace Service resolution requires the `<service>.<namespace>` DNS name. Verify the updated `HEALTH_URL` inside the Deployment and test from `probe`.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Read the client search suffix and resolver address. Compare the short name with a fully qualified name from the same Pod, then repeat from another node. A scope-specific failure narrows the component to investigate.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **debugging DNS resolution**. Choose [Debugging DNS Resolution](https://kubernetes.io/docs/tasks/administer-cluster/dns-debugging-resolution/), then use Ctrl+F for `resolv.conf`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**15   Correct the caller in its own namespace**

The short name api starts in tools. The target Service is in shop. First reproduce the scope difference. The first query is expected to fail in this exercise.

```bash
kubectl -n tools exec probe -- nslookup api
kubectl -n tools exec probe -- nslookup api.shop
kubectl -n tools exec probe -- wget -T 3 -qO- http://api.shop/health
```{{copy}}

This caller expects the full endpoint in HEALTH_URL. Update the Deployment, then inspect the replacement environment and test the exact address from the original probe.

```bash
kubectl -n tools set env deploy/probe-client HEALTH_URL=http://api.shop/health
kubectl -n tools rollout status deploy/probe-client
k -n tools exec deploy/probe-client -- printenv HEALTH_URL
```{{copy}}

Expect http://api.shop/health. The probe and the configured caller serve different purposes. Both checks matter.

**Check Pod DNS policy and the peer subdomain**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
spec:
  dnsPolicy: ClusterFirst
  hostname: db-0
  subdomain: peers
```

</details>

Terminal help: startexam help m15
