# Changelog

## [Unreleased]

- READMEs: the safety note says which real machines motion commands have moved (a 3D printer and a pick and place machine, not a CNC or a laser).

- A `.gitattributes` file keeps the line endings consistent on every platform.

### Changed

- The lock of the shared tools records the current text of `tools/status_lights.py` and `tools/universal_readme_check.py`.
- The name and e-mail of the author are now in the file headers.

## [0.1.4] - The package check runs as a program under test, with a coverage floor of 100 percent

- **The shared project tool is refreshed:** `doctor` counts a CHANGELOG note written right under the version heading, and the ecosystem release check reports a clear problem when `repositories` is not a list.
- **The README is regenerated from its source:** the iOS app is listed as SwiftUI, and the status table and the "At a glance" section carry 72 tests.

- **The check of the package runs as a program under test, and its coverage floor is 100 %:** a test runs `tools/verify_pack.py` as the program it is and checks its exit status, which covers the last line that no test reached; the floor of the workflow `Package tests` goes from 95 % to 100 % (line and branch) and the eight READMEs say so.

- **The shared tool lock no longer names the removed workflow:** `tools/shared_tools.lock.json` drops `dashboard-dispatch.yml`, which is not part of the repository any more.

- **No workflow runs on a timer any more:** the scheduled triggers (and the notice sent to the central dashboard, where there was one) are removed, so GitHub Actions only works on the software of this repository when it changes or when a person starts it.

## [0.1.3] - Hardening and fixes

- **No compiled Python file is versioned:** two `.pyc` files were removed from the repository, `.gitignore` keeps them out and a test fails if one is tracked again.

## [0.1.2]

- **The README follows the universal layout of the family:** the eight READMEs are written from a source in HYDRA-UMC-DOCS (banner, description, honesty paragraph, At a glance, Project status, Overview, Role, Architecture, Quick start, Testing, Repository Structure, Roadmap and Known limits, Related Projects, Documentation, Contributing, Author and Licence), with an architecture picture and a repository-structure picture drawn from `docs/architecture.json` and `docs/structure.json`. The repository also gains `CONTRIBUTING.md`, `SUPPORT.md` and `CODE_OF_CONDUCT.md`.
- **The content of the archive can be checked before it is unpacked, and a copy of the manifest can be compared:** `verify_pack.py --archive-members FILE.tgz` reads the archive as a stream and refuses links, files the manifest does not list, wrong sizes or SHA-256 and missing files; `--consumer-manifest PATH` says which entries of another program's copy of `meshes.pack.json` differ. `SHA256SUMS.txt` now lists the manifest itself.

## [0.1.1]

- **The check of the package manifest also checks the sizes and the download address:** the size of the archive and of every file, when given, must be a whole number of bytes (zero or more; a boolean, a fraction, a negative or a text is named), and the download address of the archive must be an https address with a host, without credentials, query or fragment, whose last path part is the archive name. The check reads the address as a URL (it does not search the text). Tests cover each case.
- **The check of the package manifest refuses more bad paths:** a path with a backslash that climbs out of the package (`a\..\..\x`) is refused on Linux as it would be on Windows, as are an empty path, an empty or `.` component, and two paths that differ only in case (they clash on Windows and macOS); tests cover each.
- **The download of the package can be checked on the disk, and its failures are simulated:** `tools/verify_pack.py --archive FILE` checks a downloaded archive against the manifest (present, the size, the SHA-256) and `--extracted DIR` checks the folder it was unpacked into (every file present, of the size and the SHA-256 the manifest says, and no file the manifest does not list). `tests/test_download_simulation.py` makes a real archive from a generator with a fixed seed and fails the download in every way a download fails (cut short, a bit flipped, padded, empty, absent) and the unpacking in every way an unpacking fails (a file missing, cut, changed, a stray file, half the files), in an order drawn from the seed; each failure is named, the repeat after an interrupted download is clean and a package that arrives whole says nothing. The evidence level is `simulator`; a download of the real package from the release by the apps stays pending.

- **The check of the package manifest is tested:** `tests/test_verify_pack.py` runs it on thirty packages made by a generator with a fixed seed (it says nothing about a package that is not damaged) and on the same packages damaged one way at a time (a malformed hash, a path that leaves the package, a path twice, a checksum file that names another archive or another hash, an archive without a name, a manifest with no files), and requires every damage to be named. The workflow "Package tests" runs them on every change under line and branch coverage and holds a floor of 95 % on `tools/verify_pack.py`.

- **The repository has a security policy:** `SECURITY.md` says where to report a vulnerability privately, like every repository of the ecosystem.

- Build version synchronized with `hydra-umc.project.json` and the repository-native version source.

## [0.1.0] - The first revision of the shared mesh package

- **One package for the meshes of the desktop and web apps:** the release `meshes-1` carries one archive with every distinct STL and GLB mesh stored once, and a manifest with the SHA-256 of the archive and of each file.
- **A check of the manifest:** `tools/verify_pack.py` confirms that the manifest and the checksum file agree and that no path leaves the package; the CI runs it.
