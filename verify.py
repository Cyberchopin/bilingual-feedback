import json, subprocess, sys
from analyze import classify
from unittest.mock import patch
from io import BytesIO

data = json.loads(subprocess.check_output([sys.executable, "analyze.py", "sample.txt"]))
assert data["counts"] == dict(positive=5, negative=4, mixed=1, neutral=2)
assert [i["line"] for i in data["follow_up"]] == [2,3,4,6,11]
assert data["matrix"]["billing"]["negative"] == 2
assert classify("  ") == ("review","other")
with patch("urllib.request.urlopen", return_value=BytesIO(b'{"response":"{}"}')):
    assert classify("example","mock") == ("review","other")
print(json.dumps(data["matrix"]))
