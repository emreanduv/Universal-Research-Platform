#!/usr/bin/env python3
"""Mevzuat Rehberi'ni doğrudan başlatır. Bir Mr. Anduv! yapımıdır.

    python3 app/mevzuat_rehberi.py                     # rehber (kurulum gerekmez)
    python3 app/mevzuat_rehberi.py --guncelle tbk      # kanunu mevzuat.gov.tr'den yenile (pdfplumber gerekir)
    python3 tests/test_mevzuat.py                      # test soruları
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from mevzuat.cli import main  # noqa: E402

if __name__ == "__main__":
    main()
