# Count requests only while the filter is open

Released on November 29, 2026. The archive now serves the script through a content-addressed URL. The previous asset remains available to cached pages.

The current filter can request a result count while its modal is closed. The prepared guard prevents dispatch in that state, cancels scheduled work when closing, and rejects an older response after a newer selection. Counts still refresh while the modal is open.

Local checks reproduce one closed-modal request before the guard and zero afterward, and cover rapid edits, cancellation and out-of-order responses in both script variants. The guard was rebased on the installed prewarm update and preserves its existing query-count and output-parity result. Forward/reverse checks restore the exact prior runtime pair.

This changes user-side requests, not scheduled filter prewarming. Canceling a fetch after dispatch does not prove that server-side work stopped. Cached pages or scripts can delay uptake; the change has not been installed and no production CPU, p95 or error-rate gain is claimed. The broader server-pressure investigation remains open.

The prepared release now includes a paired installer and recovery tool. Nine local tests cover interruption between file replacements, safe recovery of both files, and preservation of unexpected concurrent changes. A delayed browser update is tracked separately from restoring the files on disk. Production installation and response-time measurements are still pending.
