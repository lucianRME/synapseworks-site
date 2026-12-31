# Scanning, library, and export workflow

RME: Private PDF Scanner processes documents locally and leaves external file choices to Android's system picker and Sharesheet.

## Bring pages into RME

Choose **Scan** for the built-in camera. RME asks for camera permission when you choose direct capture. Use Book for a spread, ID for a two-sided card, or batch capture for several pages. You can import files if you decline camera access.

**Optional Google auto scan in Tools**

- Capture pages through Google ML Kit Document Scanner. Google Play services handles camera access for this option. RME requests camera permission separately for its own camera.

**Import existing files**

- Import one or more JPEG, PNG, WebP, or PDF files through Android's picker, including files selected through the guided scanner-migration workflow.
- Receive supported images or PDFs from another app through Android sharing.

The optional Google scanner supports up to 20 pages per scan; ordinary file import and migration can preserve longer documents within RME's safety limits. You can review, reorder, rotate, remove, add, and filter pages before saving or export. PDF import uses temporary app-private copies and rendered pages during preparation.

## Review one new page

After a single capture in the built-in document camera, use **Save to RME** and confirm the suggested name or type a new one. Use **Review corners** to adjust the four corners and four sides instead. Try the directional controls with a keyboard or screen reader. Check that the page still includes small type at the edges.

**Edit original** keeps editing available. Choose **Export PDF** for a separate file. Document Cleanup and Auto Enhance can change how a saved edit looks when reopened. Keep a separate export if its exact appearance matters. Verify recognized amounts against the original before using them.

## Resume an interrupted scan

Enable **More → Recover unfinished scans** before you start. Reopen the app and tap **Resume** to pick up from the last completed save point. Choose **Save to RME** for a new library document or **Save changes** when editing a saved document. **Export PDF** creates a separate copy.

## Save and organize locally

**Save to RME** keeps a private copy of pages, source assets required for portability, thumbnails, document metadata, recognized text, and saved corrections. Saved documents can be reopened, renamed, moved into folders or subfolders, searched across the full library, sorted, and edited. Merge saved documents in a chosen order, or extract or move selected pages to make a new document. Deleting RME's copy does not delete an imported source file.

RME does not upload this library to an RME server or provide proprietary cloud sync. Android automatic backup and device transfer are disabled for app-private data. A separate user-initiated portable backup can preserve the complete library, can be password-encrypted, and can be restored on another phone through files you select with Android's system picker.

Set a local reminder for a document, jump directly to a search match or assemble a separate PDF packet.

## Choose where extra copies go

On Android 10 or later, **More → Automatic filing** lets you choose a Downloads subfolder. Confirm **Turn on phone copies** to file an extra PDF when you save a new camera-only scan. These files are outside app lock. Phone copies continue even if computer delivery is paused. Use **Stop creating phone copies** to stop future copies and remove existing ones manually.

Use **Send to computer** for a single PDF with a compatible RME Sync companion. Approve a folder, computer and transfer separately in Sync for ongoing delivery.

## Create outputs

With **Search and redact**, run offline OCR and select the individual occurrences to hide. Check each page for missed text and adjacent content. Add manual blackouts if needed, then create and inspect the image-only PDF copy. Your original stays unchanged.

| Output | Where it is prepared | How it leaves RME: Private PDF Scanner |
| --- | --- | --- |
| Standard PDF | On the device | Saved through Android's system picker or shared through Android's Sharesheet |
| Searchable PDF | Generated on the device from OCR text | Saved through Android's system picker |
| JPEG page | On the device | Saved through Android's system picker |
| Recognized text | On the device | Copied to the Android clipboard after **Copy Text** |

For a copy you intend to send, **Share-Safe** can apply irreversible blackout redaction and a purpose or date watermark. Direct redaction drag, fit-relative zoom and pan, and the final preview help you inspect the separate output before Save or Share. **Fit Upload Limit** can prepare PDFs toward 200 KB, 500 KB, 1 MB, 2 MB, or a custom target; readable quality and document complexity mean not every target can be reached. **ID / Card Copy** can place a card's front and back on A4 or Letter paper in Auto, Vertical, or Horizontal layouts, with optional redaction.

An external storage provider or share target may handle a file you choose to give it. RME does not receive that provider's account credentials or control its retention practices.

Temporary files used for imports, prepared outputs, and shares are cleaned according to the [RME: Private PDF Scanner privacy policy](https://synapseworks.org/rme-pdf-scanner/privacy/).
