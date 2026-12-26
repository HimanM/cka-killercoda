**Written checkpoint.** No cluster resources are provisioned.

Pod `report` is `Pending` in namespace `away`. It has no affinity block, and its selector matches node `one`, which has sufficient CPU, yet scheduler events report existing Pod anti-affinity. Identify the resident Pod, its namespace, and a permitted hostname for `report` when `guard` runs on node `one` and the other host is `two`.

### Question

Name the resident Pod, its namespace and a permitted hostname for the report when the guard is on one and the other host is two

Write only the requested values in order, separated by spaces with exact capitalization, and save them to `~/D15.answer`.

Select **Check** when finished.

<details><summary>Tip</summary>

Read the event literally. A reference to existing Pods sends you to residents of the candidate domain. A reference to the incoming Pod’s rules sends you back to its own template.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Count distinct eligible hostname values and inspect rules on already scheduled Pods. Required anti-affinity can reject an incoming Pod on behalf of a resident. Use FailedScheduling events to confirm that constraint.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **assigning pods to nodes**. Choose [Assigning Pods to Nodes](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/), then use Ctrl+F for `anti-affinity`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/D15.answer`

```plain
guard pins two
```{{copy}}

**01   Read both sides of the placement decision**

```bash
alias k=kubectl
k -n away describe pod report
k -n away get pod report --show-labels
k get nodes -L kubernetes.io/hostname
k get pods -A --field-selector spec.nodeName=one -o wide
k -n pins get pod guard -o yaml
```{{copy}}

The report has role=report. The guard on one declares the following rule in its Pod spec. A required anti-affinity term on a resident Pod can reject a newcomer even if the newcomer asks for no separation.

**Guard Pod spec fragment**

```yaml
affinity:
  podAntiAffinity:
    requiredDuringSchedulingIgnoredDuringExecution:
      - topologyKey: kubernetes.io/hostname
        namespaces:
          - away
        labelSelector:
          matchLabels:
            role: report
```{{copy}}

**02   Check the namespace as well as the label**

Proposed Pod · Placement result in the lab  

away/report on one · Rejected. The role, namespace and hostname all match the guard’s rule.  

away/moved on two · Assigned. The second hostname is outside the excluded domain.  

pins/other-ns on one · Assigned. Its role matches but its namespace is outside the rule.  

**03   Correct the workload at its source**

If the host restriction is optional, remove the pin to one from the report template. If the task allows only two, use its actual hostname label. For a standalone Pod, make a new permitted candidate from its source YAML. The lab used moved.yaml.

```bash
alias k=kubectl
k create -f moved.yaml
k -n away get pods -o wide
k -n pins get pod guard -o wide
```{{copy}}

Read the event literally. A reference to existing Pods sends you to residents of the candidate domain. A reference to the incoming Pod’s rules sends you back to its own template.

</details>

Terminal help: startexam help D15
