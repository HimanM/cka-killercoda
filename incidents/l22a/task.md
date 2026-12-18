## L22a · A certificate for the former address

Repair 41   /   The API moved to 10.0.0.12. Its leaf certificate covers only 10.0.0.11. Retain the original CA.

Adapted lab. Use the training CA in ~/pki to issue server.crt for 10.0.0.12 with the existing server.key. Do not modify cluster PKI.

Select **Check** after solving. For details run `verifyexam L22a`. Read the prompt again with `cat ~/L22a.txt`. Verify runtime behavior separately.

<details><summary>Tip</summary>

Retain the training CA and key. Check the IP SAN.

</details>

<details><summary>Solution and commands</summary>

```bash
cd ~/pki
echo 'subjectAltName=IP:10.0.0.12' > san
openssl x509 -req -in server.csr -CA ca.crt -CAkey ca.key -CAcreateserial -extfile san -out server.crt
openssl verify -CAfile ca.crt -verify_ip 10.0.0.12 server.crt
```{{copy}}

</details>

Terminal help: `startexam help L22a`
