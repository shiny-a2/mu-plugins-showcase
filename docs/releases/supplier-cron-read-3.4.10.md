# Scheduled supplier catalogue read 3.4.10

The catalogue sync can read its approved supplier snapshot during the existing scheduled run. The change limits the exception to the expected read request and pagination format while retaining the existing network guard and write restrictions.

Tests exercised the scheduled WordPress request path and rejection of requests outside the approved scope. The first production run after installation completed, and an independent readback matched the company-level inventory observations and catalog prices. The verification also checked physical inventory allocations and product discounts for the matched products.

The release is versioned, and the previous production file is available for rollback.
