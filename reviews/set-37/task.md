## P20 · The failed release contains the right image

In the practice pack’s helm directory, agent is the working P13 chart. The bad copy changes the selector and matching template label to app=changed. Reproduce a failed upgrade and identify what actually changed. Use a fresh practice namespace.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Which Deployment field cannot be changed by the broken upgrade? Give its path beginning with spec

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/P20.answer`

Select **Check** after solving. For details run `verifyexam P20`. Read the prompt again with `cat ~/P20.txt`. Verify runtime behavior separately.
