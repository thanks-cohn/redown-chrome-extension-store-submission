# ReDown draft neghnokjlfnhcmhphbomgfpndfdefekc

Keep the development extension ajppphdiamdobknpamcheohmdbdbeoal and all its credentials. The accepted .43 package is the immutable input. Do not submit it for review with the development client.

1. Open https://console.cloud.google.com/auth/clients?project=763628402500 and check the project number and existing development client against src/manifest.json. If they differ, stop. Create a new client of type Chrome Extension, name it ReDown Chrome Web Store and enter the item ID above. Save and copy the public client ID. Do not change Branding, Audience, Data Access, existing clients or verification settings. If ownership verification is requested, use the Store owner account and follow the prompt for this item. Stop if Google requires a new approval. Confirm existing drive.file and drive.appdata grants separately.
2. In https://www.dropbox.com/developers/apps select app key h0mbahfonf0zkul. Under Settings → OAuth 2 → Redirect URIs add https://neghnokjlfnhcmhphbomgfpndfdefekc.chromiumapp.org/dropbox and save.
3. In https://entra.microsoft.com select App registrations → All applications and search application ID a8e034a8-6462-4022-b3f3-a79ffb6b1b84. Under Authentication add https://neghnokjlfnhcmhphbomgfpndfdefekc.chromiumapp.org/onedrive on the same platform as the existing development callback and save. Keep both development redirects. Do not change permissions, platform or secrets.

From this branch run the following with Node 24 and Python 3.12. Replace the last argument with the new public client ID.

```sh
node build.mjs
python3 package.py
python3 verify.py
python3 review/audit.py
python3 -B -m unittest test_store_id
python3 package_store.py YOUR_PUBLIC_CLIENT_ID
```

The first four commands reproduce and verify .43. The last builds dist/ReDown-0.1.18.44-store.zip and prints its SHA-256. Only the version, Google client ID and three literal development ID references change. The tool verifies the package locally but cannot verify the client registration. Upload .44 to the existing draft only. Confirm the item ID, test provider sign-in, saves, recovery and Premium under the assigned identity before requesting review. A keyless unpacked installation can have a different ID. Profile-local data is separate between different IDs.
