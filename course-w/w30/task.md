Repair standalone Pod `tail` in namespace `studio`:
- Recreate Pod `tail` with container `app` using image `busybox:1.36`, shell command `/bin/sh` `-c`, and argument `tail -f /config/log.txt`.
- Keep volume `feed` from `ConfigMap` `journal` mounted read-only at `/config`.
- Recreate only Pod `tail`.

Select **Check** when finished.

<details><summary>Tip</summary>

A missing executable can fail before any application logs exist. Inspect the runtime error in describe.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

The command overrides the image entrypoint. The args list supplies arguments to it. A command string containing spaces requires a shell or separate argument tokens.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **define a command and arguments for a container**. Choose [Define a Command and Arguments for a Container](https://kubernetes.io/docs/tasks/inject-data-application/define-command-argument-container/), then use Ctrl+F for `args`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

**01   Locate the failed executable**

```bash
kubectl -n studio describe pod tail
kubectl -n studio get cm journal -o yaml
kubectl -n studio get pod tail -o yaml > tail.yaml
vi tail.yaml
```{{copy}}

The executable named shell does not exist. BusyBox includes /bin/sh. Replace just command and args. Keep the existing volume and remove generated metadata and status from the saved object.

**Fields inside app**

```yaml
command: ["/bin/sh", "-c"]
args: ["tail -f /config/log.txt"]
```{{copy}}

**02   Recreate and compare the file with its log**

```bash
kubectl -n studio delete pod tail
kubectl apply -f tail.yaml
kubectl -n studio wait pod/tail --for=condition=Ready --timeout=90s
kubectl -n studio exec tail -- cat /config/log.txt
kubectl -n studio logs tail
```{{copy}}

The first log line should contain the same session value as the file. A tail process remains alive after reading the initial content. Avoid using logs -f when you only need a snapshot.

</details>

Terminal help: startexam help W30
