## W20 · CPU peaks during initialization

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

The only worker in pool compact has 1000m of unreserved CPU. The application requests 100m, a native sidecar requests 350m and setup needs 800m. Preserve all requests. The observer is required only while the application is running.

**Question**

Peak CPU with observer first and then with setup first, including units

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/W20.answer`

Select **Check** after solving. For details run `verifyexam W20`. Read the prompt again with `cat ~/W20.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

If the observer must capture setup logs, the reorder violates the requirement. Find capacity for 1150m plus any Pod overhead. Repeat the calculation independently for memory.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Identify restartable init containers by their container-level restart policy. They overlap later phases. Count overlapping requests when finding the peak and verify that the main Job can still complete.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **sidecar containers**. Choose [Sidecar Containers](https://kubernetes.io/docs/concepts/workloads/pods/sidecar-containers/), then use Ctrl+F for `restartPolicy`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/W20.answer`

```plain
1150m 800m
```{{copy}}

**01   Check which containers overlap**

```bash
alias k=kubectl
k -n fit describe pod observer-first
k -n fit get pod observer-first -o yaml
k describe node small
```{{copy}}

A regular init container exits before the next starts. An init container with restartPolicy Always stays running. Once started, its requests count during later initialization and application phases.

Order · CPU required in each phase  

Observer first · 350m, then 350m + 800m, then 350m + 100m. Peak 1150m. The event reported Insufficient cpu.  

Prepare first · 800m, then 350m, then 350m + 100m. Peak 800m. The scheduler assigned the new candidate to small.  

**02   Change order only if the dependency allows it**

Move the entire prepare entry ahead of observer in the source manifest. The fragment below shows the two entries in full. Keep the main application in containers.

**Pod spec fragment**

```yaml
initContainers:
  - name: prepare
    image: busybox:1.36
    command: ["echo", "prepared"]
    resources:
      requests:
        cpu: 800m
  - name: observer
    image: busybox:1.36
    restartPolicy: Always
    command: ["sleep", "3600"]
    resources:
      requests:
        cpu: 350m
```{{copy}}

```bash
alias k=kubectl
k -n fit get pods -o wide
k -n fit describe pod prepare-first
```{{copy}}

If the observer must capture setup logs, the reorder violates the requirement. Find capacity for 1150m plus any Pod overhead. Repeat the calculation independently for memory.

</details>

Terminal help: `startexam help W20`
