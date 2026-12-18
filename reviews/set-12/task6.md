## G5 · Move TLS termination to the listener

Migrate app.example.com/app from an Ingress. Terminate TLS on edge. Preserve the original Service and the old Ingress while testing. The example files contain the approved leaf chain, private key and trusted CA.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

TLS listener mode and secret reference array key

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/G5.answer`

Select **Check** after solving. For details run `verifyexam G5`. Read the prompt again with `cat ~/G5.txt`. Verify runtime behavior separately.
