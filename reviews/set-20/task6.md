## L12b · Unknown targets and an idle queue

Repair 39   /   A queue worker must wake from zero. A CPU-only HPA with minimum zero fails validation.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Two metric types permitting scale to zero with the feature enabled, alphabetical order

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/L12b.answer`

Select **Check** after solving. For details run `verifyexam L12b`. Read the prompt again with `cat ~/L12b.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Use the evidence in the question. Enter only the values in the requested order.

</details>

<details><summary>Solution and commands</summary>

Save this line in `~/L12b.answer`

```plain
External Object
```{{copy}}

```bash
alias k=kubectl
k api-versions | grep metrics
k -n shop describe hpa queue-worker
k explain hpa.spec.metrics.external
```{{copy}}

A CPU sample cannot exist without a running Pod. Use a supported object or external metric that remains available at zero. Check the feature, adapter, metric identity and target. Test a zero backlog and a real backlog separately. See W15 for the manifest.

Manual scaling to zero with a positive HPA minimum can deactivate scaling. Inspect conditions before assuming an adapter failure.

</details>

Terminal help: `startexam help L12b`
