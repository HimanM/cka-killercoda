## J6 · Three different failures in one Service

Service track in trace-one should reach store on its named port http. The Pod has label app=catalog and port http is 80. The Service currently selects app=track and sends requests to 8080. Explain why Ready alone cannot prove the fix.

Repair track in place. The store Pod and a probe are provided.

Select **Check** after solving. For details run `verifyexam J6`. Read the prompt again with `cat ~/J6.txt`. Verify runtime behavior separately.
