## m13 · Timed case 13

Create shop/logger with a writer and a reader that share a log through an emptyDir. Stream the writer’s lines through reader’s standard output and confirm the file survives a single container restart.

Use the name logs for your shared volume and mount it at /var/log and /logs respectively. Namespace shop is ready. Use BusyBox 1.36. No logger should exist.

Select **Check** after solving. For details run `verifyexam m13`. Read the prompt again with `cat ~/m13.txt`. Verify runtime behavior separately.
