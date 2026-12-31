# Privacy and data handling

The [RME: Private PDF Scanner Privacy Policy](https://synapseworks.org/rme-pdf-scanner/privacy/) is the canonical public policy for the Android application. This page is a summary; report any discrepancy to SynapseWorks.

## Local document data

Scans, imported pages, OCR, and searchable-PDF content are processed on the device. When you choose **Save to RME**, pages, thumbnails, metadata, and OCR text you have generated can remain in an app-private local library. RME has no document backend, proprietary cloud storage or sync, account system, advertising, or RME-operated tracking or analytics service. It does not send library content to an RME server.

In 1.10.0, optional draft recovery keeps one unfinished scan in private storage on this device. It is off by default. Saving to the library, discarding the draft or turning recovery off removes the draft. Drafts are excluded from backups and automatic filing.

Optional automatic filing writes additional PDFs of new camera scans to a Downloads folder outside app lock. Apps with access to that folder can read them. Computer delivery needs separate approval in RME Sync. Pausing delivery leaves phone copies enabled. Stop phone copies separately in Scanner and delete any existing files manually.

Deleting a saved document moves it to the Recycle bin and removes it from active search. Documents and their data stay in the app-private bin until you restore them, permanently delete them, empty the bin, or remove the app’s data. New portable backups exclude the bin and can optionally be encrypted with a password. Permanent deletion leaves imported source files, exports and existing backups alone. Android automatic backup and device transfer are disabled for private app data.

## Android and outside services

- RME's current manifest requests neither `INTERNET` nor `ACCESS_NETWORK_STATE`, and declares no broad storage access.
- RME asks for camera permission when you choose direct capture for documents, batches, open books, ID cards, QR codes, business cards, receipts or tables. Capture stays on the device and does not record audio. You can decline and import a file instead. Google auto scan in Tools uses Google’s own camera controls.
- Android's system picker provides imports and export destinations, and the Sharesheet provides incoming supported files and outgoing shares.
- External providers, viewers, and share targets operate under their own terms and privacy policies.

Google ML Kit documents document and OCR content processing as on-device. Latin OCR is bundled; additional Chinese, Japanese, Korean, and Devanagari OCR models may be downloaded by Google Play services. The SDK may transmit encrypted technical diagnostics such as device and app information, configuration, performance or error data, and installation identifiers. This is separate from RME-operated analytics and does not include document content according to Google's disclosure. Google Play services may need network access to obtain or update scanner components and optional OCR models.

Read the official [ML Kit data-disclosure guidance](https://developers.google.com/ml-kit/android-data-disclosure) and [ML Kit terms and privacy information](https://developers.google.com/ml-kit/terms).

## Optional Google Play features

In the Google Play edition, open More → Offline languages to choose a language and confirm the download. Google Play supplies the Romanian, Irish or shared multilingual pack. Play uses device metadata and the app version to deliver compatible packs and maintain them after updates. Google says it encrypts this data and deletes it after a fixed retention period. A download request identifies the pack. It contains no scanned pages, OCR text or translation drafts.

RME verifies each pack before installing it in private storage excluded from automatic backup. Translation runs on your device after installation. You can remove a pack in Offline languages. Removing the shared pack removes all its languages. Removing a pack leaves your saved documents and exports in place.

If you choose to rate RME through the Google Play review prompt, Google Play handles the rating and any text you submit. Reviews are generally public. In closed testing they are shared privately with the developer. You can delete your review through Google Play or your Google Account.

Google explains its handling of [asset delivery](https://developer.android.com/guide/playcore/asset-delivery#data-safety) and [Play reviews](https://developer.android.com/guide/playcore/in-app-review#data-safety).

When you choose Copy, Android’s clipboard receives the selected text, such as recognized text, a QR result or an edited draft. Android and apps with clipboard access control what happens to that copy.

If you choose to save a reviewed business card as a contact, Android opens the contact editor with the fields you selected. The contacts app handles the save and any account sync you have enabled.

## Website privacy is separate

The SynapseWorks website has separate [privacy](https://synapseworks.org/privacy/) and [cookie](https://synapseworks.org/cookie-policy/) policies. Its optional iOS-interest signal is a website feature, separate from the Android app; see the [product privacy policy](https://synapseworks.org/rme-pdf-scanner/privacy/) for the disclosure.

For questions, contact [support@synapseworks.org](mailto:support@synapseworks.org) or [security@synapseworks.org](mailto:security@synapseworks.org).
