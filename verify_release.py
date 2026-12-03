# -*- coding: utf-8 -*-
"""Package-root launcher for the offline release verifier."""
import os
import sys

CODE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "code")
sys.path.insert(0, CODE)
from verify_release import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
