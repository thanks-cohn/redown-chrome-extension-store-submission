# ReDown · Store draft for 0.1.18.40

**Qualification pending.** The images in fixtures are Chromium renders of the packaged UI with simulated Chrome responses. Replace them with installed screenshots before listing. No credentials or user records are included.

## Listing

**ReDown** · Productivity / Workflow & Planning (confirm the available category). English. Desktop Chrome 116 or later. Incognito unavailable.

Save selected files and visible-tab screenshots to Local, Google Drive, Dropbox or OneDrive.

Right-click an eligible link, image, audio clip or video, or capture your visible tab with a Chrome shortcut. Pick destinations in the side panel. Check History for the outcome. Restricted pages, protected media, authenticated downloads, unsupported URLs and unavailable providers may prevent saving. Site access and a connected account are needed for cloud routes.

Local saves are unlimited. Free includes ten verified right-click outputs and ten screenshot outputs per cloud provider each month. Each destination counts separately. Pending saves may temporarily hold credits. ReDown stores usage locally and can sync a recovery file in your connected Google Drive and OneDrive. With your permission, ReDown also keeps a copy of usage across providers in Google Drive application-specific storage to recover Free balances after reinstall. Dropbox alone cannot restore your balance after reinstall.

Optional Premium removes these cloud limits on up to three installations. The intended price is USD 6.99 once through external Stripe Checkout. Confirm that purchases are open and check the displayed price before paying. Save the emailed license key. Service verification is required periodically. Statutory rights apply. Confirm the seller, availability, taxes, refund terms and supported countries before publishing this text.

[Support](https://redown.online/support.html) · [Activation](https://redown.online/how-to-activate.html) · [Privacy draft](PRIVACY.md). The public privacy URL and live support pages still require verification.

## Single purpose and permissions

ReDown saves content the user selects to destinations the user chooses. Settings control those saves, History shows delivery, diagnostics investigate failures and licensing controls cloud limits.

| Access | Why and when |
|---|---|
| activeTab | A screenshot command grants temporary access for visible-tab capture. |
| scripting | A packaged function reads the active document URL and Chrome document ID to reject a changed target before capture. |
| contextMenus | Projects configured native right-click destinations and handles the user's click. |
| downloads | Starts requested Local downloads and checks browser completion, name and size or source evidence. |
| sidePanel | Hosts provider connections, settings, shortcuts, allowance and History. |
| storage | Persists choices, connection state, journal, outstanding Free outcomes and local diagnostic preferences. |
| identity | Requests Google authorization and launches the Dropbox and Microsoft sign-in redirects. |
| alarms | Wakes the worker for licensing maintenance and asynchronous Free recovery even with the panel closed. |
| webRequest | Temporarily checks redirect headers for the worker's selected GET when fetch hides the redirect. Filters by initiator, tab, request and URL. Does not modify traffic. |
| HTTP and HTTPS sites | Selected files and redirects can be on arbitrary hosts independent of the page. The worker fetches the selected source without site credentials. Chrome site restrictions can prevent access. HTTP is unencrypted. |
| www.googleapis.com | Drive metadata, app-authorized files, uploads, optional application-specific Free usage recovery and verification. |
| api.dropboxapi.com and content.dropboxapi.com | Connection, metadata and file writes. |
| login.microsoftonline.com and graph.microsoft.com | OAuth exchange, account and file operations. |
| Subdomains of 1drv.com, sharepoint.com, onedrive.com, sharepoint-df.com and my.microsoftpersonalcontent.com | Microsoft transfer and verification URLs. |

The explicit HTTPS entries overlap the general HTTPS grant. The general grant also covers licensing requests to the registered Supabase projects. No remote executable code is needed. External services supply data, authorization and payment pages.

## Reviewer walkthrough

1. Open ReDown and check Local in Settings and Screenshots. Save choices. Right-click a public test image and verify a single local file and History result. On an ordinary page use the assigned shortcut shown above the screenshot destinations. Suggested primary Alt+Q, alternate Ctrl+Shift+Y and Settings Ctrl+Shift+8 (Mac Control for the latter two). See chrome://extensions/shortcuts for conflicts and changes.
2. Connect a disposable provider account using its normal consent screen. Close the panel immediately and use the first eligible right-click. Check the actual cloud folder, filename and bytes. A verified Free output reduces only its provider/action balance. Repeat with a screenshot. Expand Remaining Saves and check that nearby controls stay in place.
3. For assigned sandbox testing, open chrome-extension://ajppphdiamdobknpamcheohmdbdbeoal/qa-diagnostics.html and arrange a private test assignment with the operator through an approved secure channel. Select Verify QA assignment. Confirm **Private test mode** before checkout. If unavailable, stop. No payment or production credentials are required for Free review. Test checkout only with operator-provided Stripe test instructions, check the test inbox, activate on a second disposable installation and check Manage License. Leave QA returns to the production context. No test authorization should grant a production license.
4. The diagnostics link opens the extension's support view. Debug Mode allows session recording and the command console. Try help and status. Stop recording and use Forget for disposable reports. Keep exports private. These are ordinary support tools available in the same package. Enrollment and license decisions require service authorization.

## Google authorization and review access

The existing Google client uses Chrome Identity. The drive.file scope is for app-authorized destinations, saves, delivery checks and visible recovery. The optional drive.appdata scope lets ReDown read, create and update its own allowance record outside the visible folder. It provides recovery when a visible ledger is changed or missing. It grants no general Drive browsing. No new Chrome permission or host is requested.

In Providers select Connect and read the short explanation in the confirmation dialog before proceeding to Google consent. Cancel closes the dialog without opening authorization. Grant file access and decline the additional storage scope where Google offers granular selection. Verify a cloud save and unchanged access to Local. On an existing file-only connection use **Enable allowance recovery** to grant the additional scope without signing out. Use a disposable Google account allowed by the configured consent screen. After sync, reinstall in a separate clean profile and reconnect that account to check recovery. Log out and use Google Account connections to revoke access. See [manual checks](MANUAL.md) for expected counts and deletion controls.

Free review needs no purchase. Supply any restricted reviewer access only in the store's private review channel, with synthetic data, expiration and a recovery contact. Never share OAuth tokens, real licenses, customer files or personal accounts. If test assignment is unavailable, skip purchase and report the access gap. The QA and diagnostic tools are included in the candidate and must be disclosed to reviewers.

## Suggested dashboard declarations for owner review

Declare the single purpose and each permission in the table above. Explain the need for source access across sites even when the selected file or redirect host differs from the active tab. Declare no remote executable code subject to final policy review. External responses supply files, metadata, service decisions and payment navigation. The release contains local scripts, styles and fonts.

Use the [data inventory](PRIVACY.md) to answer current dashboard questions. Include website content (files, URLs and visible pixels), web history (selected page and source addresses), user activity (commands, outcomes, diagnostics and allowance), identifiable information (account, installation and order identifiers and email), authentication information (grants and license credentials), and financial or payment information (order and payment status). Stripe collects card details on its own page. Confirm whether the current definitions also require personal communications, health or location for user-selected content and processor logs. Do not infer exclusions from local processing. Reconcile exact categories and recipients with the operator before certification.

Confirm no sale, advertising, credit decisions or unrelated use, appropriate restrictions on human access, necessary transfers only and Limited Use compliance before attesting. Provide the published privacy URL, verified support contact and deletion procedure. Replace simulated images with installed screenshots. Remove editorial reminders from public copy only after resolving them.
