## K13 · Publish the automatic scenarios

**Written checkpoint.** Treat the scenario as a description. Files and resources mentioned below are not provisioned in this session. Submit only the requested answer.

Publish one scenario per PDF ID with the task on the left and a Check button. Each numbered set presents one step at a time. For terminal-only practice use K1 and K18.

**Question**

Which field of a scenario step names the script that drives the Check button?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/K13.answer`

Select **Check** after solving. For details run `verifyexam K13`. Read the prompt again with `cat ~/K13.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Creator Scenarios lists the synced exercises. The generic playground keeps its original left panel. Select a scenario by its ID in your creator area to get step-specific Check buttons.

</details>

<details><summary>Solution and commands</summary>

**How to read the evidence**

Verify the context and starting objects before counting an attempt. Reusing an old session can leave successful objects behind or trigger AlreadyExists. Course controls are explained in K20. The kubectl reference covers the terminal checks.

**Find it from kubernetes.io**

Open [Kubernetes documentation](https://kubernetes.io/docs/) and search for **kubectl quick reference**. Choose [kubectl Quick Reference](https://kubernetes.io/docs/reference/kubectl/quick-reference/), then use Ctrl+F for `context`.

Use the exam VM browser. Skip external search results. Follow additional links only when supplied in the task’s Quick Reference.

**Worked solution**

Save this line in `~/K13.answer`

```plain
verify
```{{copy}}

**01   Connect the repository**

The himan-cka profile imports the killercoda branch of HimanM/cka-killercoda. GitHub Actions publishes only the scenario files after checks pass on main. The website, PDF and runner stay on main. For your own profile use a read-only deploy key and a push webhook with JSON content. Keep the secret private.

The root structure.json groups exercises by subject. Each index.json names the task and its verifier. The background script fetches the runner from main and checks the starter files. Wait for Ready and the first question.

**02   Test a complete launch**

Open Q15, DNS egress. Wait for the question. Skip cloning and installation. Inspect the prepared Service and policies before any edit.

```bash
cat ~/q15.txt
k -n pathlab get svc entry
k -n pathlab get netpol
k -n pathlab describe netpol probe-out
```{{copy}}

Expect isolate, echo-in and probe-out. The application rule is present. Complete the DNS rule in K12. Use Check or the terminal verifier, then prove the client behavior.

```bash
verifyexam cka-mock q15
k -n pathlab exec probe -- nslookup entry.pathlab
k -n pathlab exec probe -- wget -T 3 -O- http://entry/
k -n pathlab exec outsider -- wget -T 3 -O- http://entry/
```{{copy}}

**03   Diagnose a missing prompt**

Read the setup log and inspect the creator debug view. If an image pull is still pending, inspect Pod events. Restart an interrupted attempt in a new session.

```bash
tail -30 ~/.cka-start/setup.log
```{{copy}}

Creator Scenarios lists the synced exercises. The generic playground keeps its original left panel. Select a scenario by its ID in your creator area to get step-specific Check buttons.

**Check the active context and its user**

Illustrative excerpt only. Read these fields in your own output. Do not apply this example.

```yaml
current-context: practice
contexts:
  - name: practice
    context:
      cluster: lab
      user: learner
      namespace: shop
```

</details>

Terminal help: `startexam help K13`
