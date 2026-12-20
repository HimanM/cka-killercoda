## J26 · Read a Corefile without replacing it

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

A change to upstream DNS broke only names outside the cluster. Preserve internal records and diagnose the forwarding path. This excerpt is an example, never a drop-in replacement for your cluster.

**Question**

Corefile plugin for internal discovery followed by the upstream forwarding plugin

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J26.answer`

Select **Check** after solving. For details run `verifyexam J26`. Read the prompt again with `cat ~/J26.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Preserve the old Corefile and existing zone blocks. Fix just the failing upstream. Check automatic reload first. Restart a managed Deployment only if needed and authorized, then repeat both lookup types.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Compare the requested suffix with the zone handled by the kubernetes plugin. Check whether queries arrive before changing the configuration. Preserve unrelated directives and retest more than one name.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **customizing DNS service**. Choose [Customizing DNS Service](https://kubernetes.io/docs/tasks/administer-cluster/dns-custom-nameservers/), then use Ctrl+F for `Corefile`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/J26.answer`

```plain
kubernetes forward
```{{copy}}

```bash
alias k=kubectl
k -n kube-system get cm coredns -o yaml
k -n kube-system logs deploy/coredns --tail=50
k -n tools exec probe -- cat /etc/resolv.conf
k -n tools exec probe -- nslookup kubernetes.default
k -n tools exec probe -- nslookup example.org
```{{copy}}

**Read the directives in the configured server block**

Directive · Question it answers  

.:53 · Which DNS zone and port does this server block serve? Inspect additional blocks for private forwarded zones.  

kubernetes cluster.local · Which suffix is authoritative for cluster objects? Check the actual cluster domain and configured reverse zones.  

forward . /etc/resolv.conf · Where do remaining queries go? Read the effective resolver file and check upstream reachability without creating a loop.  

errors, health, ready · Look for logged errors, process health and readiness separately. A process may be alive before the Kubernetes plugin has synchronized.  

cache, loop, reload · Cached failures may outlive a repair briefly. Loop detection can exit the process. Review reload logs after a ConfigMap edit.  

prometheus, loadbalance · Optional metrics and DNS answer ordering. Address ordering differs from how a Service selects a backend.  

**Check the requesting Pod**

ClusterFirst normally selects cluster DNS. Default follows node resolver settings. Use ClusterFirstWithHostNet for cluster discovery on a hostNetwork Pod. None requires deliberate dnsConfig. Search suffixes and ndots can cause extra queries. Compare a full name ending in a dot.

```bash
alias k=kubectl
k -n tools exec probe -- nslookup kubernetes.default.svc.cluster.local.
k -n kube-system rollout status deploy/coredns
```{{copy}}

Preserve the old Corefile and existing zone blocks. Fix just the failing upstream. Check automatic reload first. Restart a managed Deployment only if needed and authorized, then repeat both lookup types.

**Inspect the Corefile inside the CoreDNS ConfigMap**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
data:
  Corefile: |
    .:53 {
        errors
        kubernetes cluster.local
        forward . /etc/resolv.conf
        loop
        reload
    }
```

</details>

Terminal help: `startexam help J26`
