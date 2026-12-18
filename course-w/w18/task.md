## W18 · Mount settings and select a single Secret key

Supply a directory of public settings and expose only one Secret key to a consumer. The existing shop/app-config ConfigMap contains a key called mode. The existing db-secret holds DB_PASSWORD. Keep the credential out of logs.

Use Pod settings with container app. Mount config read-only at /etc/app. Map only DB_PASSWORD.

Select **Check** after solving. For details run `verifyexam W18`. Read the prompt again with `cat ~/W18.txt`. Verify runtime behavior separately.
