# Release Record

Release date: 2026-12-03. Dataset version: 1.0. The immutable `v1.0.0` tag remains commit `9374e88`; subsequent documentation and live-run changes are on `main` only. Do not move or recreate a published version tag when updating the repository. Current `main` CI: run `47057869473`, commit `757089dea2b499de99f14e1b79a9f07c90701cc0`.

## Verification environment

| Item | Value |
|---|---|
| Operating system | Windows, local package workspace |
| Python | 3.12.3 |
| Offline requirements | Python standard library only |
| Analysis dependencies | NumPy 2.4.6, SciPy 1.18.1 |
| Live model probe | Codex CLI 0.166.0 against the release-time control endpoint |

## Completed checks

| Check | Result |
|---|---|
| `python -m code.scripts.check_dataset` | PASS |
| `python verify_release.py` | PASS |
| `python -m unittest discover -s code/tests -v` | 8/8 PASS |
| `python run.py runner.par_batch --cases 1 --conditions NoMem --agent codex --check --jobs 1` | PASS (preview only) |
| Configured Codex `--probe` | PASS (control endpoint and harness wiring; no benchmark unit) |
| Codex case 1, NoMem + Oracle-P, prompt delivery | 2/2 plans produced |
| `runner.evaluate_traces` on the two traces | PASS; Oracle-P plan used the P recipient and scored M coverage 1.0 |
| GitHub Actions, Python 3.12 and 3.13 | PASS |
| Clean-copy verification in an isolated temporary directory | PASS |
| Dataset SHA-256 | `624a9464928859b67df45997a833eeee0bf7537673c37ccfd4741b3342eab9e0` |
| Formal result tables | 7 |
| Formal condition rows | 33 |
| Seed provenance archive entries | 39 |
| Human-review files | 3, all matching their published hashes |

The offline preview prints configuration fingerprints and does not launch an agent or call a model. The live pair is a wiring check on one case, not a reproduction of any formal row. The public package still excludes the historical raw traces, so the formal CSV tables cannot be rebuilt from this checkout alone.

## Evidence scope

The public package includes the dataset, attachments, Python verifier, tests, source for the live experiment chain, 40-case human review, formal result tables, seed provenance, and source-to-release checksums. The raw run traces remain private. See [RESULTS.md](RESULTS.md) and [SECURITY_AND_LICENSING.md](SECURITY_AND_LICENSING.md) for the consequence: public users can verify package integrity and the evidence record, but cannot recreate the formal table from public traces alone.

The `reproduction/source_snapshot/SOURCE_SNAPSHOT.json` file maps each included public artifact to its original private source and SHA-256 so administrators can audit the copy and the list of modified files. It deliberately omits private archives and sensitive configuration.

## Final integrity files

- `MANIFEST.json`: per-file size and SHA-256 for the package contents, excluding only itself and `SHA256SUMS.txt`.
- `SHA256SUMS.txt`: SHA-256 for every file including `MANIFEST.json`; verify from the package root with `sha256sum -c SHA256SUMS.txt` on systems with GNU coreutils.
