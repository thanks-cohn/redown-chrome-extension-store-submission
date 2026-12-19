# ReDown 0.1.18.43 · submission blocked

Local audit date 2026-12-19 UTC (cloud machine clock). Prepared on main-v2 for owner-authorized promotion to main. Baseline e65768523101e2a4606292ecd19088afdbb44393. Mascot-only runtime source commit 5e1b40d98e6bf8aa9643ffc75aac202b43678a59 (parent fd5746fb93da5c5ac939d77793627f716050593b, owner artwork upload). Prior AppData runtime source commit a4d544f29fc5bb1c2ba67064179ae3f5b40d5356. The packaging commit carries the unpacked runtime, checksum, receipt and evidence; the ZIP itself is delivered separately. Use git rev-parse HEAD for its ID on the delivered checkout. See CHANGES.txt for inventory.

**Candidate** `ReDown-0.1.18.43-store.zip` (verified locally and delivered separately; previous GitHub binary uploads were rejected; reproduce using README), 25,736,172 bytes. SHA-256 a8afff32bb3309bf0792a1970bff05de040dd822b49de7d44c1cd18a66d8c5d0.

## Evidence and limits

* Baseline controller before edits, synthetic canonical JSON with remaining 7 and no contradictory confirmations. Replacing 7 with 10 on both visible copies recovered 10 in all six pools after loss of local state. The story wrapper rejects a mismatched edit. An increase inconsistent with confirmed IDs also fails validation. The shipped controller writes json-v1. With private 7 surviving, the candidate recovered 7 in all six pools, including both Dropbox categories. No Dropbox ledger exists. An installation without lower evidence can still recover 10.
* Node 24.24.0, Python 3.12.16, fake-indexeddb 6.2.5. Source and independent ZIP extraction each passed 61 tests, zero failures or skips. See [extracted results](TESTS.txt). Provider, account, time, payment state and failure cases are synthetic. No real account, customer content, charge or live backend was used. No separate Python saving suite exists here. Python packaging and verification passed. Node continuity cases cover dispatch, settlement and interrupted delivery.
* Repackaging produced identical ZIP bytes. verify.py checked order, paths, modes and 89 member digests against extension, dist/unpacked and the receipt. review/audit.py checked the public key identity, MV3, scopes, file types, 78 distinct manifest and static references and selected credential and execution patterns. Every extracted module passed node --check. Only the runtime ships. The source artwork README is excluded by the builder. Run README commands, then from the root reproduce the extracted suite with the following commands.

```sh
set -eu
work=$(mktemp -d)
unzip -q ReDown-0.1.18.43-store.zip -d "$work/src"
diff -qr "$work/src" extension
cp -r tests "$work"
ln -s "$PWD/node_modules" "$work/node_modules"
cd "$work"
find src -name '*.mjs' -print0 | xargs -0 -n1 node --check
node --test tests/*.mjs
```

## Audit findings

* Recovery uses the existing IndexedDB reducer, period and journal merge, Free access fence and 15-minute alarm. The private and visible readers use different keys and independent discovery. A generation check protects publication, admission and delayed replies. The approved fresh-install hold applies to unreadable granted storage. Known balances and declined-scope operation retain the existing policy. A missing private file is seeded only after complete reconciliation. A known deletion prevents automatic recreation on that installation. Logout does not delete records.
* Repeated review added bounded pagination, rejection of incomplete and null listings, read-only duplicate reconciliation, session checks and write readback tests. The private reader accepts at most eight candidates over four pages. Beyond those limits it fails closed. Duplicate evidence is merged when valid without selecting a write target. Existing visible ambiguity protections remain. A second list narrows create races. Drive filenames are not unique and concurrent independent installations can still create duplicates. Conditional updates use matching strong validators or the same-version v2 fallback. Actual provider behavior remains a release gate. Sync failures retain local settlement and use the existing retry opportunities. A request already accepted remotely cannot be recalled by logout.
* The package still has one content-saving purpose. Manifest comparison with the immediate parent found only the version change; the earlier AppData scope remains unchanged. No additional host access, Dropbox or Microsoft scope, backend, polling, accounting algorithm, schema or save-engine changes. Review [STORE](STORE.md) for the existing broad HTTP/HTTPS grant, overlapping provider entries and per-permission justification. Source URL support includes unencrypted HTTP. Provider authorization, transfer API and licensing endpoints use HTTPS. Require a policy decision about legacy HTTP and broad access before changing functionality.
* Static review found readable local JS and assets, no evident remotely executed script, arbitrary dynamic execution, concealed code, private keys, embedded test credentials, local development server, test modules or source maps. Static scans cannot certify all data flows. Provider downloads, JSON responses, signed licensing data and hosted checkout are data or external navigation. OAuth client identifiers, Stripe price ID, public verification keys and live plus sandbox Supabase project identifiers are present. Existing QA assignment, diagnostics, recording, command console and “Expand All (Development)” remain. Review necessity with the owner before changing those instruments.
* Inspected the historical day/night fixture set, provider markup, keyboard controls, status messages, permission explanations, icons and activation paths. Fixtures predate the disclosure, use simulated responses and include masked QA material. They are unsuitable for listing. The Google card no longer contains the verbose disclosure and retains “Let's get connected!” when disconnected. Both Google authorization controls dispatch directly without a ReDown confirmation popup; Google consent remains authoritative. The screenshot tagline reads “Clickity, Clack!” The Settings header displays a decorative mouse cue with its right button highlighted; no click-handling logic changes. Both Manifest import/export cards are removed from the shelf; command APIs and stored rules remain intact. Concurrency is collapsed by default using a native details/summary element. The replacement sun matches the owner-uploaded PNG exactly; the added test checks its blob digest, theme toggle behavior and accessible labels. Tests exercise direct authorization dispatch and the changed markup; installed visual verification remains pending. Visual, focus, accessibility and actual error handling still require installed testing. Live quote validation checks USD 699 cents on new live checkout. The UI advertises three installations. Confirm price, payment terms, service limits and availability before publishing. Do not infer a working purchase from static code.

## Required submission checklist

- [x] Rebuild, compare receipt, ZIP and unpacked copies, test extracted bytes and review scope delta.
- [ ] **P0** Confirm the existing OAuth project, extension ID, Drive API enablement, consent branding, verified domains, test audience, both scopes and current verification requirements. Do not replace the client or key. Test actual granular denial, file-only restore, token renewal, private metadata, conflict handling, update validators and reinstall recovery.
- [ ] **P0** Complete [manual checks](MANUAL.md) in unmanaged Chrome. Chromium 156 rejected the extracted ZIP's unpacked directory in a disposable profile with “Loading of unpacked extensions is disabled by the administrator.” No installed result is claimed. Verify Local, all cloud routes, Premium sandbox and rollback before release.
- [ ] **P0** Recheck current official policies and resolve any conflicts. Confirm the publisher's identity, support, privacy URL, processors, retention, human access, deletion and Limited Use commitments. Publish owner-approved disclosures and match the dashboard to actual practices. Verify activation and support links. Obtain approval before any unrelated changes to host access, diagnostics, HTTP support or purchase UI.
- [ ] **P1** Validate terms, refunds, taxes, pricing and sandbox separation. Replace screenshots, verify icons at display sizes and complete keyboard, zoom, contrast, narrow layout and screen reader checks. Supply safe reviewer access privately. Finalize listing and category.
- [ ] Re-run qualification after any package change, record hash and sign-off, and use only the matching ZIP. No deployment, store submission or approval has occurred.

## Official references for final review

The network proxy returned HTTP 403 on CONNECT for the following pages on the audit date. This is a local assessment pending current-text review. The last privacy path is a candidate only. Confirm the canonical URL with the owner.

- https://developer.chrome.com/docs/webstore/program-policies/policies
- https://developer.chrome.com/docs/webstore/program-policies/user-data-faq
- https://developer.chrome.com/docs/extensions/develop/migrate/remote-hosted-code
- https://developers.google.com/terms/api-services-user-data-policy
- https://developers.google.com/identity/protocols/oauth2/policies
- https://developers.google.com/workspace/drive/api/guides/appdata
- https://developer.chrome.com/docs/extensions/reference/api/identity
- https://redown.online/support.html
- https://redown.online/how-to-activate.html
- https://redown.online/privacy.html
