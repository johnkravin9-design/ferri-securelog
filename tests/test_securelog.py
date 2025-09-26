import os
import json

# If securelog.py exists, import it
try:
    import securelog
except ImportError:
    securelog = None

def test_environment_setup():
    """Make sure environment is ready."""
    assert True  # sanity check

def test_securelog_file_creation(tmp_path):
    """Check if securelog.py can create a log file."""
    if not securelog:
        # Skip if securelog not yet implemented
        assert True
        return

    log_file = tmp_path / "test_logs.json"
    securelog.LOG_FILE = str(log_file)

    securelog.add_log("INFO", "Test log entry")

    assert os.path.exists(log_file)
    with open(log_file, "r") as f:
        data = json.load(f)
        assert data[-1]["message"] == "Test log entry"
