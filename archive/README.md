# Historical deployment source

`deploy-reality.sh.txt` is a non-executable archival transcription of the owner-supplied standalone Xray deployment script. It is not the active 3x-ui deployment, an installation recommendation, or a hardened release. The original Chinese comments and behavior are retained for provenance. No live UUID, private key or VPS address was observed in the supplied source. Public third-party domain names appear as historical test candidates, not as evidence of authorization to assess those systems.

The transcription passed `bash -n` locally; it has not been executed or tested against a VPS. See [static source review](../docs/deployment-source-review.md). Do not run it on the current host: it modifies SSH, firewall, packages and service state, and overwrites the standalone Xray configuration.
