import sys
from pathlib import Path

# Add backend/ to sys.path so imports like `from core.database import ...` resolve cleanly on Vercel
BACKEND_DIR = Path(__file__).resolve().parent.parent / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from main import app  # noqa: E402, F401
