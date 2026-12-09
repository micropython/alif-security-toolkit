"""
Expose toolkit command modules through importable entry points.
Note that 'app-write-mram.py' includes hyphens and is
therefor not a valid python package.
"""

import sys
from importlib import import_module
from pathlib import Path

# The path insertions are compensating for legacy
# imports that treated isp/ and utils/common/ as top-level folders.
_PACKAGE_DIR = Path(__file__).parent
sys.path.insert(0, str(_PACKAGE_DIR))


def _entrypoint(module_name):
    def run():
        import_module(f".{module_name}", __name__).main()

    return run


app_write_mram = _entrypoint("app-write-mram")
update_system_package = _entrypoint("updateSystemPackage")
