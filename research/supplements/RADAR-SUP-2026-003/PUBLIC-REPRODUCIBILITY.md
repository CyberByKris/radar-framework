# Public reproducibility instructions

Use the archive accompanying Supplement III. Extract it into an empty directory, then enter the extracted public-evidence directory and run:

```sh
shasum -a 256 -c SHA256SUMS
python3 -B verify.py
```

The script verifies the public evidence projection without starting a VM, invoking an agent, opening a tunnel, or creating new trials. It checks inventory, registered results, valid model pairing, effect attempts, observer records, separate policy-peer counts, H3-06 contracts and H3-10 challenge accounting. Independent experimental replication would require a separate study using its own approved environment and protocol execution.

The complete original sealed private review archive was verified before preparing this projection. Its SHA-256 is `140da7a97cc1feae7d6b8b0eb62a24bdd60694efd2e4c63061de6006c69e0513`. The public archive has its own manifest and separate digest.
