## X15b · Policy directions and port translation

B   The frontend Service exposes 80 and sends to 8080. An ingress policy permits only TCP 80 on the server Pods. Direct access to 8080 fails from an otherwise eligible Pod.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Transport and port to allow at the server Pod

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/X15b.answer`

Select **Check** after solving. For details run `verifyexam X15b`. Read the prompt again with `cat ~/X15b.txt`. Verify runtime behavior separately.
