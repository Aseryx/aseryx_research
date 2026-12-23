# RFC 3161 timestamp

`SHA256SUMS.tsr` is an RFC 3161 timestamp of `../SHA256SUMS` from FreeTSA (https://freetsa.org/tsr), granted on 2026-12-23 at 13:58:19 UTC. Only the SHA-256 of `SHA256SUMS` was sent (`SHA256SUMS.tsq`).

- `cacert.pem`: FreeTSA's root certificate, SHA-256 fingerprint `A6:37:9E:7C:EC:C0:5F:AA:3C:BF:07:60:13:D7:45:E3:27:BB:BA:A3:8C:0B:9A:F2:24:69:D4:70:1D:18:AA:BC`, from https://freetsa.org/files/cacert.pem.
- `tsa.crt`: the timestamp responder's certificate, from https://freetsa.org/files/tsa.crt.

Verify from this folder:

```
openssl ts -verify -in SHA256SUMS.tsr -queryfile SHA256SUMS.tsq -CAfile cacert.pem -untrusted tsa.crt
openssl ts -verify -in SHA256SUMS.tsr -data ../SHA256SUMS -CAfile cacert.pem -untrusted tsa.crt
```

`../SHA256SUMS.ots` is the OpenTimestamps proof of the same file.
