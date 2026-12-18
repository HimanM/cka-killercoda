## J9 · NodePort works on one address only

The external tester reaches w1:30080 but fails on w2. From w1, localhost:30080 also fails. Determine which result matters and how to repair the affected external path.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Which Service field may restrict external traffic to local endpoints, and which value does so?

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/J9.answer`

Select **Check** after solving. For details run `verifyexam J9`. Read the prompt again with `cat ~/J9.txt`. Verify runtime behavior separately.
