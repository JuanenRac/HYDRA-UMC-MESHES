# Contributing to HYDRA-UMC-MESHES 🦾

We welcome contributions to the manifest and the check of the shared mesh package of the HYDRA-UMC apps.

## Technology Stack
- **Language**: Python (standard library only for the check), JSON for the manifest.
- **Tests**: pytest; the tests make real archives from a generator with a fixed seed and need neither hardware nor network.
- **Checks**: `python tools/verify_pack.py` and `python -m pytest tests -q` must pass before a change is sent.

## Guidelines
1. **The meshes are not in this repository.** They live in the release package; here are only the manifest, the checksums and the check. Do not add a mesh file.
2. **The manifest and the checksums move together.** A change to `meshes.pack.json` changes `SHA256SUMS.txt` in the same pull request, and `python tools/verify_pack.py` must say they agree.
3. **Fail closed.** A path that leaves the package, a link, a file the manifest does not list, a wrong size or a wrong SHA-256 is refused and named.
4. **Testing**: add a test for every behaviour you add or fix; no test may need the network.
5. **The READMEs are generated.** The eight READMEs are written from one source in HYDRA-UMC-DOCS; change the source, not the files.
