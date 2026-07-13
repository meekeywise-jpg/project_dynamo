from pathlib import Path
import json
import re
from collections import Counter

#Things to test:
# the report file exists at a specific path, as valid JSON.
# the report file is not empty.
# total_requests matches the real count.
# unique_ips matches the real count.
# top_path matches the real value.

#Predefined paths to the report and log files
REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log") 

#This is a helper function to compute the expected values from access.log the same way instruction.md states.
def _expected():
    """This computes the true values from access.log the same way instruction.md states."""
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return total, len(ips), paths.most_common(1)[0][0]


#This is a helper function to load the report.json file and return its contents as a dictionary.
def _find_report_json():
    assert REPORT_PATH.exists(), "no report.json found"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_criterion_1_report_exists_and_valid_json():
    """Criterion 1: /app/report.json exists and is valid JSON."""
    assert REPORT_PATH.exists(), "no report.json found"
    with open(REPORT_PATH) as f:
        json.load(f)  # raises json.JSONDecodeError if not valid JSON


def test_creterion_2_report_nonempty():
    """Criterion 2: The report file is not empty."""
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty"

def test_criterion_3_total_requests_correct():
    """Criterion 3: total_requests equals the number of non-blank lines in access.log."""
    expected_total, _, _ = _expected()
    report = _find_report_json()
    assert report.get("total_requests") == expected_total, (
        f"expected total_requests={expected_total}, got {report.get('total_requests')!r}"
    )


def test_criterion_4_unique_ips_correct():
    """Criterion 4: unique_ips equals the number of distinct client IPs in access.log."""
    _, expected_unique_ips, _ = _expected()
    report = _find_report_json()
    assert report.get("unique_ips") == expected_unique_ips, (
        f"expected unique_ips={expected_unique_ips}, got {report.get('unique_ips')!r}"
    )


def test_criterion_5_top_path_correct():
    """Criterion 5: top_path equals the most frequently requested path in access.log."""
    _, _, expected_top_path = _expected()
    report = _find_report_json()
    assert report.get("top_path") == expected_top_path, (
        f"expected top_path={expected_top_path!r}, got {report.get('top_path')!r}"
    )