# Scheduled catalogue read 3.4.10 candidate

This candidate restores the configured supplier catalogue read during scheduled WordPress processing. It checks the exact read request and its bounded pagination parameters. Other requests continue to use the existing transport policy.

An isolated WordPress runtime exercised the production reader with a two-page fixture, preserved conflicting references for review, and rejected a write request. The change is pending deployment and a readback from the next ordinary scheduled run.
