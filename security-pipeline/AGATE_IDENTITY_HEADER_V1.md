# AGATE 380-character identity header — v1

This implementation separates the AGATE identity header from the AGATE liveness
heartbeat. The header is exactly 380 ASCII characters and begins with `AGATE`.
It contains a readable business name, a station identifier such as `NODE-01`,
a solution ID, key ID, timestamp, nonce, and an HMAC-SHA-256 authenticator.
Unused characters are trailing spaces and are included in the fixed-width
transport field.

## Security boundary

- Provision a unique random HMAC key per node through a secret manager or
  hardware-backed keystore. Never commit keys to Git or embed them in software.
- Verify the HMAC, expected company, expected node, and freshness at the
  receiving boundary. Track nonce values server-side to reject replay.
- A valid header authenticates an identity claim; it does not encrypt payloads,
  prove a machine is uncompromised, or prevent reverse engineering by itself.
- The 27-second AGATE heartbeat remains a separate liveness protocol.
- SolveX Crystal Clear Box and the decentralized software pipeline must enforce
  artifact isolation, least-privilege execution, tenant separation, redacted
  evidence, and controlled release. Do not expose source, model weights,
  proprietary paradox-resolution logic, signing keys, or internal traces.
- Do not describe black boxes as impossible to leak. Treat containment as a
  defense-in-depth property and test egress, logs, crash dumps, backups,
  debugging interfaces, and customer-visible outputs.

## Compatibility

The legacy `gatekeeper.sh` currently interprets its 380-byte field as a
Base64-encoded OpenSSL signature. This human-readable AGATE v1 header is a
different wire format. Keep the legacy verifier unchanged until a versioned
migration updates both sender and receiver and passes integration tests.
