## D1 · Choose the right placement rule

A team asks for four outcomes. Run only on SSD nodes, stay close to cache Pods, keep frontends on different hosts and distribute replicas evenly across zones. Which object does the scheduler inspect in each case?

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

One Pod spec key for exact node labels, two affinity subkeys, then the spread key

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/D1.answer`

Select **Check** after solving. For details run `verifyexam D1`. Read the prompt again with `cat ~/D1.txt`. Verify runtime behavior separately.
