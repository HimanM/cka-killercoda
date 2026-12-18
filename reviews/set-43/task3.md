## T28 · A Ready node has an old heartbeat

Worker w2 returned after a restart. Someone ran kubectl wait and immediately saw Ready. The kubelet journal still shows connection errors. Decide whether the node has actually resumed reporting and which service to inspect next.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Name the Lease spec field that must keep advancing after the restart

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/T28.answer`

Select **Check** after solving. For details run `verifyexam T28`. Read the prompt again with `cat ~/T28.txt`. Verify runtime behavior separately.
