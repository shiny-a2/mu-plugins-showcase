# Filter background-work reuse — installed, measurement pending

Installed on November 28, 2026. Production performance acceptance remains open.

Filter preparation now reuses complete term groups within one background pass rather than repeating the same product-term aggregation for related results. The temporary state is discarded afterward. Foreground calls, product eligibility, displayed counts, existing batching and persistent cache lifetimes retain their behavior.

A synthetic 2,501-product fixture using the actual callback and helper reduced SQL statements from 18 to 3 with identical outputs. The same queries also ran against an isolated local MySQL database, with equal results. Checks cover hierarchy, term limits, zero-stock values, different product sets, failed reads and cleanup after exceptions. These are query-count and correctness results, not a production latency benchmark.

The guarded single-file installation verified the exact prior source, kept known release leases, passed both production PHP syntax checks and verified the installed source. A reverse-patch dry run reproduced the backup exactly. Browser JavaScript and the existing HTML cache stamp were preserved; no global cache purge or service restart was used. The first natural scheduled pass afterward completed successfully.

A slow-hook log omits fast callbacks, and the first host-statistics interval overlaps the old version. Neither proves a measured CPU or p95 improvement. Matched natural traffic, commerce checks and the broader server-pressure investigation remain open. The private release package preserves both the installed baseline and correction; canonical source reconciliation remains separately documented.
