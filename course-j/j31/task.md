## J31 · Read the port and target in an SRV record

Two clients use the DNS lab from N27 and N28. One resolves the Service name, the other discovers named ports through SRV records. Explain why the second client connects to a Pod hostname and what changes when the Pod is unready.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Named port is http over TCP. Give the owner name for the peers SRV query in catalog, cluster domain cluster.local

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J31.answer`

Select **Check** after solving. For details run `verifyexam J31`. Read the prompt again with `cat ~/J31.txt`. Verify runtime behavior separately.
