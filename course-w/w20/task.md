## W20 · CPU peaks during initialization

The only worker in pool compact has 1000m of unreserved CPU. The application requests 100m, a native sidecar requests 350m and setup needs 800m. Preserve all requests. The observer is required only while the application is running.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Peak CPU with observer first and then with setup first, including units

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/W20.answer`

Select **Check** after solving. For details run `verifyexam W20`. Read the prompt again with `cat ~/W20.txt`. Verify runtime behavior separately.
