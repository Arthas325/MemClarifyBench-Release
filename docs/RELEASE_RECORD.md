# Release Record

Release date: 2026-12-03. Dataset version: 1.0.

## Verification environment

| Item | Value |
|---|---|
| Operating system | Windows, local package workspace |
| Python | 3.12.3 |
| Offline requirements | Python standard library only |
| Analysis dependencies | NumPy 2.4.6, SciPy 1.18.1 |
| Live model probe | Not executed in this offline release pass |

## Completed checks

| Check | Result |
|---|---|
| `python -m code.scripts.check_dataset` | PASS |
| `python verify_release.py` | PASS |
| `python -m unittest discover -s code/tests -v` | 6/6 PASS |
| `python run.py runner.par_batch --cases 1 --conditions NoMem --agent codex --check --jobs 1` | PASS (preview only) |
| Clean-copy verification in an isolated temporary directory | PASS |
| Dataset SHA-256 | `624a9464928859b67df45997a833eeee0bf7537673c37ccfd4741b3342eab9e0` |
| Formal result tables | 7 |
| Formal condition rows | 33 |
| Seed provenance archive entries | 39 |
| Human-review files | 3, all matching their published hashes |

The offline preview prints a configuration fingerprint; it does not launch an agent or call a model. A live probe still needs a compatible harness installation and simulator credentials and was not attempted or claimed here.

## Evidence scope

The public package includes the dataset, attachments, Python verifier, tests, source for the live experiment chain, 40-case human review, formal result tables, seed provenance, and source-to-release checksums. The raw run traces remain private. See [RESULTS.md](RESULTS.md) and [SECURITY_AND_LICENSING.md](SECURITY_AND_LICENSING.md) for the consequence: public users can verify package integrity and the evidence record, but cannot recreate the formal table from public traces alone.

The `reproduction/source_snapshot/SOURCE_SNAPSHOT.json` file maps each included public artifact to its original private source and SHA-256 so administrators can audit the copy and the list of modified files. It deliberately omits private archives and sensitive configuration.

## Final integrity files

- `MANIFEST.json`: per-file size and SHA-256 for the package contents, excluding only itself and `SHA256SUMS.txt`.
- `SHA256SUMS.txt`: SHA-256 for every file including `MANIFEST.json`; verify from the package root with `sha256sum -c SHA256SUMS.txt` on systems with GNU coreutils.
