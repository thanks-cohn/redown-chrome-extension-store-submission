# ReDown Mini 0.1.18.43 · BLOCKED for submission

Copy this entire directory to retain source, build tools, tests, release bytes, notices and review drafts. The single Store candidate is **ReDown-0.1.18.43-store.zip**. The verified ZIP was delivered separately to the owner because previous GitHub binary uploads were rejected. This branch contains its exact unpacked runtime, source, build receipt and checksum. The old 0.1.18.38 ZIP remains available in Git history. To reproduce the new ZIP locally, run the commands below. It contains only runtime files. Do not upload this directory. Publication, installed Chrome verification, connected services and review remain pending.

The original runtime came from thanks-cohn/Click2Cloud at 42f52b11c94b446944cede9ba19548e25a5efbca. Additional tests come from 11c9e056fdf04a42a9a5c0a32e3ed56bec0c0157. The main-v2 receipt lists each runtime digest. Node 24.22.3 and Python 3.12.14 build without external packages or Git. Run from here.

```sh
node build.mjs
python3 package.py
[ -f ReDown-0.1.18.43-store.zip ] || cp dist/redown-mini-0.1.18.43-unpacked.zip ReDown-0.1.18.43-store.zip
python3 verify.py
python3 review/audit.py
npm ci --ignore-scripts
npm test
```

Only tests use fake-indexeddb 6.2.5. The build copies src into dist/unpacked and creates a deterministic ZIP under dist. The verifier compares it to the packaged ZIP, receipt and extension directory. Keep original checksums when reproducing a build.

In a new disposable Chrome 116+ profile open chrome://extensions, enable Developer mode and Load unpacked from extension or dist/unpacked. Verify ID ajppphdiamdobknpamcheohmdbdbeoal and version. Keep a stable path for upgrades and reload after replacing the complete runtime. Other ReDown editions may share this ID. Keep them in separate profiles. For rollback stop saves, finish outstanding Free settlement and verify replication first. Never clear the profile or cloud files to fix an error. A client predating the settlement handoff cannot replay evicted proofs. Recover with this version before testing Alpha rollback in a disposable profile.

See [review notes](review/STORE.md) for providers, shortcuts, QA and data practices. Google Chrome identity, registered provider apps, authorized cloud accounts, existing Supabase licensing services, Stripe Checkout and mail delivery remain external. Public trust roots and OAuth identifiers are included. Never add service secrets. Source changes belong upstream. Edit src/provider-messages.json or src/artwork/license/cluddy-premium.png there and rebuild, requalify and reissue receipts. Mail copy and artwork are maintained separately by the service operator. See LICENSE and the two font licenses under src/fonts.

## AppData candidate

[Qualification and release gates](review/QUALIFICATION.md) · [Reviewer guide and permission rationale](review/STORE.md) · [Privacy notice](review/PRIVACY.md) · [Manual testing](review/MANUAL.md) · [Extracted ZIP test log](review/TESTS.txt) · [Changed files](review/CHANGES.txt)

This candidate retains optional Google Drive application-specific storage for the existing allowance ledger. The shelf removes the Google card paragraph while retaining “Let's get connected!”, opens Google authorization directly without a ReDown confirmation dialog, removes both Manifest UI cards, and collapses the Concurrency controls. The screenshot tagline is “Clickity, Clack!” Settings now shows a decorative mouse cue with the right button highlighted. Existing Manifest commands and stored rules remain intact. Version 0.1.18.43 replaces only the day/night toggle sun asset and updates the version; all prior shelf refinements remain. Source changes are in this branch. The receipt identifies the source commit. The prior ZIP remains in Git history. Do not release while qualification is incomplete.
