"""Test configuration.

Prevent the import-time environment check from spawning the bundled Windows
executable during the test run.  The check has no opt-out switch, so mark
the process as already inside a check via the internal re-entry guard.
This must happen before ``ckks_lite`` is imported by the test modules.
"""

import os

os.environ["CKKS_LITE_ENV_CHECK_ACTIVE"] = "1"
