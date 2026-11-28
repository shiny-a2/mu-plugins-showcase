# Filter background-work reuse — prepared

Prepared on November 28, 2026. Deployment and production acceptance remain pending.

A background filter-preparation pass can repeat the same term aggregation while building several related cached results. The candidate reuses complete results within that one pass, then discards the temporary reuse state. Existing foreground calls, product eligibility, displayed counts and persistent cache lifetimes retain their behavior.

A synthetic 2,501-product fixture using the actual callback and aggregation code reduced recorded SQL statements from 18 to 3 with identical result hashes. Checks include hierarchy, term limits, zero-stock values, different product sets, failed reads and cleanup after exceptions. Forward and reverse patches reproduce the candidate and prior source exactly.

This is a local query-count result, not a production CPU, response-time or Core Web Vitals improvement. The prepared package retains the exact installed baseline because it differs from the canonical source branch. Source reconciliation, coordinated installation, database integration and matched natural before/after measurements remain outstanding. The broader server-pressure investigation is still open.
