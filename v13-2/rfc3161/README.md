# RFC 3161 timestamp

`SHA256SUMS.tsr` is an RFC 3161 timestamp of `../SHA256SUMS` from DigiCert's public timestamp service (http://timestamp.digicert.com), granted on 2026-12-08 at 18:20:12 UTC. Only the SHA-256 of `SHA256SUMS` was sent (`SHA256SUMS.tsq`).

- `cacert.pem`: DigiCert Trusted Root G4, SHA-256 fingerprint `55:2F:7B:DC:F1:A7:AF:9E:6C:E6:72:01:7F:4F:12:AB:F7:72:40:C7:8E:76:1A:C2:03:D1:D9:D2:0A:C8:99:88`, the root that ships in common operating system and browser trust stores.
- `tsa.crt`: the timestamp responder's certificate (DigiCert SHA256 RSA4096 Timestamp Responder 2026 1) and its issuer (DigiCert Trusted G4 TimeStamping RSA4096 SHA256 2025 CA1), as returned in the reply.

Verify from this folder:

```
openssl ts -verify -in SHA256SUMS.tsr -queryfile SHA256SUMS.tsq -CAfile cacert.pem -untrusted tsa.crt
openssl ts -verify -in SHA256SUMS.tsr -data ../SHA256SUMS -CAfile cacert.pem -untrusted tsa.crt
```

`../SHA256SUMS.ots` is the OpenTimestamps proof of the same file.
