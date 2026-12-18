## N5 · Write a narrow ingress policy

Allow only Pods labelled role=client in namespace tools to reach shop Pods labelled app=api on TCP 8080. Leave other destination Pods unchanged. Assume no competing allows and unrestricted client egress.

Use NetworkPolicy allow-client. Test tools/good, tools/wrong and shop/local.

Select **Check** after solving. For details run `verifyexam N5`. Read the prompt again with `cat ~/N5.txt`. Verify runtime behavior separately.
