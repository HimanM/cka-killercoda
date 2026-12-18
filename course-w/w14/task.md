## W14 · Patch the generated HPA locally

Generate a new shop/web autoscaler, use two metrics and set a 300-second scale-down window without opening an editor. CPU should average 250m per Pod and memory utilization should average 70%.

Use 2 to 8 replicas. Save ~/final.yaml. Do not install the HPA.

Select **Check** after solving. For details run `verifyexam W14`. Read the prompt again with `cat ~/W14.txt`. Verify runtime behavior separately.
