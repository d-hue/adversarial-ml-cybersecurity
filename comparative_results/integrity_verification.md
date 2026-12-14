### Experiment 3 – Integrity Verification

**Objective:** Determine whether a SHA-256 hash comparison can detect unauthorized modifications to a trusted knowledge-base document.

**Test:** Created a modified copy of the original incident response document and compared its SHA-256 fingerprint against the previously recorded trusted fingerprint.

**Observed Result:** The program returned `INTEGRITY CHECK: FAILED – DOCUMENT MODIFIED`.

**Conclusion:** The integrity check successfully detected that the document had changed. This demonstrates that hash-based verification can identify document modifications before the content is trusted for retrieval.

**Limitation:** This test verifies whether a document has changed, but does not establish whether the original document was trustworthy or whether its approved fingerprint was compromised.