## D8 · Taints, tolerations and dedicated nodes

Reserve w2 for batch work in a disposable lab. Existing general Pods may remain. A new batch Pod must run only on a batch node. Verify the rule without evicting existing Pods.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Give the taint and the additional Pod field for selecting a dedicated node by exact labels

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/D8.answer`

Select **Check** after solving. For details run `verifyexam D8`. Read the prompt again with `cat ~/D8.txt`. Verify runtime behavior separately.
