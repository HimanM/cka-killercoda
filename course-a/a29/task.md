## A29 · Grant access from a different namespace

The ServiceAccount reader already exists in ui. Permit it to list Pods in shop and read a known Pod’s log through the API. Do not grant get on Pods, read access elsewhere or access to Secrets. No prior grants exist.

ServiceAccount ui/reader is ready. Keep the grant inside shop.

Select **Check** after solving. For details run `verifyexam A29`. Read the prompt again with `cat ~/A29.txt`. Verify runtime behavior separately.
