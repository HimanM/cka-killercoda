## W4 · Size three replicas on one node

Three identical Pods must share one node. Leave 10% of allocatable CPU and memory free. Other workloads request 600m and 1024Mi. Each new Pod includes a sidecar requesting 50m and 64Mi. Calculate the maximum whole-unit request per main container.

**Written exercise.** Plan the repair without changing this host. Answer the checkpoint below.

Allocatable is 4000m and 8192Mi. Give the CPU and memory per main container including units

Write only the requested values, separated by spaces, with the exact capitalization. Save the file before checking.

`vi ~/W4.answer`

Select **Check** after solving. For details run `verifyexam W4`. Read the prompt again with `cat ~/W4.txt`. Verify runtime behavior separately.
