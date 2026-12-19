# Name: Kuljeet Choure
# Roll Number: RU-25-10712
# Unit: Unit 4
# Question Number: 4.1 - Multi-File Log Analyzer & Report Generator

"""Generates a sample server.log (24 lines), parses it using context managers
and r/w/a file modes, writes a formatted summary to report.txt, and appends
execution timestamps to audit.txt."""

from collections import Counter
import datetime
from pathlib import Path
import re

BASE_DIR = Path(__file__).resolve().parent
LOG_PATH = BASE_DIR / "server.log"
REPORT_PATH = BASE_DIR / "report.txt"
AUDIT_PATH = BASE_DIR / "audit.txt"

STOPWORDS = {
    "the", "to", "for", "in", "of", "on", "at", "is", "by", "from", "with", "and", "a", "an"
}


def generate_sample_log(path: Path) -> None:
    """Write 24 sample server log lines using 'w' mode."""
    sample_lines = [
        "2026-12-19 08:00:11 INFO Server startup completed on port 8080",
        "2026-12-19 08:02:45 INFO Database connection pool initialized with 10 workers",
        "2026-12-19 08:05:19 INFO User kuljeet authenticated successfully",
        "2026-12-19 08:09:32 WARNING Cache memory usage reached 78 percent threshold",
        "2026-12-19 08:12:04 INFO Scheduled backup job started for database records",
        "2026-12-19 08:15:40 ERROR Database query timeout during backup snapshot",
        "2026-12-19 08:16:02 WARNING Retry attempt 1 initiated for database connection",
        "2026-12-19 08:16:28 INFO Database connection restored after retry attempt",
        "2026-12-19 08:21:14 INFO API request GET /api/v1/students completed in 42ms",
        "2026-12-19 08:24:55 WARNING High latency detected on payment gateway endpoint",
        "2026-12-19 08:28:09 ERROR Authentication token expired for session user42",
        "2026-12-19 08:31:47 INFO User session42 refreshed authentication token",
        "2026-12-19 08:35:12 INFO Cache cleanup freed 256MB memory",
        "2026-12-19 08:39:01 ERROR File upload failed due to permission denied error",
        "2026-12-19 08:42:33 WARNING Disk usage on volume /data exceeded 85 percent",
        "2026-12-19 08:46:18 INFO Report export job queued by user admin",
        "2026-12-19 08:50:44 INFO Report export job completed successfully",
        "2026-12-19 08:53:27 ERROR Network socket timeout while reaching analytics server",
        "2026-12-19 08:55:11 WARNING Analytics server fallback cache activated",
        "2026-12-19 08:58:06 INFO Health check passed for database and cache services",
        "2026-12-19 09:01:22 INFO User guest logged out from portal",
        "2026-12-19 09:04:19 ERROR Database deadlock resolved by transaction rollback",
        "2026-12-19 09:07:50 WARNING API rate limit approached by client 192.168.1.24",
        "2026-12-19 09:10:05 INFO Server metrics snapshot saved to disk",
    ]
    with open(path, "w", encoding="utf-8") as log_file:
        for line in sample_lines:
            log_file.write(line + "\n")


def analyze_log_file(path: Path) -> dict[str, object]:
    """Read and parse server.log using 'r' mode."""
    severity_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    word_counter: Counter[str] = Counter()
    total_lines = 0
    total_words = 0
    total_chars = 0

    with open(path, "r", encoding="utf-8") as log_file:
        for line in log_file:
            total_lines += 1
            total_chars += len(line)
            stripped = line.strip()
            if not stripped:
                continue

            tokens = stripped.split()
            total_words += len(tokens)

            # Standard format: YYYY-MM-DD HH:MM:SS LEVEL message...
            if len(tokens) >= 3 and tokens[2] in severity_counts:
                severity_counts[tokens[2]] += 1
                message_text = " ".join(tokens[3:])
            else:
                message_text = stripped

            for word in re.findall(r"[a-zA-Z]+", message_text.lower()):
                if len(word) >= 3 and word not in STOPWORDS:
                    word_counter[word] += 1

    return {
        "total_lines": total_lines,
        "total_words": total_words,
        "total_chars": total_chars,
        "severity_counts": severity_counts,
        "top_words": word_counter.most_common(5),
    }


def write_report(path: Path, stats: dict[str, object]) -> str:
    """Write formatted log analysis report to report.txt using 'w' mode."""
    severity = stats["severity_counts"]
    top_words = stats["top_words"]
    generated_at = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    report_lines = [
        "=" * 58,
        "              SERVER LOG ANALYSIS REPORT",
        f"  Generated At : {generated_at}",
        f"  Source File  : {LOG_PATH.name}",
        "=" * 58,
        f"Total Lines      : {stats['total_lines']}",
        f"Total Words      : {stats['total_words']}",
        f"Total Characters : {stats['total_chars']}",
        "",
        "Severity Breakdown:",
        f"  INFO           : {severity['INFO']}",
        f"  WARNING        : {severity['WARNING']}",
        f"  ERROR          : {severity['ERROR']}",
        "",
        "Top 5 Most Frequent Keywords:",
    ]
    for rank, (word, count) in enumerate(top_words, start=1):
        report_lines.append(f"  {rank}. {word:<15} -> {count} occurrences")
    report_lines.append("=" * 58)

    report_text = "\n".join(report_lines) + "\n"
    with open(path, "w", encoding="utf-8") as report_file:
        report_file.write(report_text)
    return report_text


def append_audit_log(path: Path, stats: dict[str, object]) -> None:
    """Append an execution timestamp entry to audit.txt using 'a' mode."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    severity = stats["severity_counts"]
    entry = (
        f"[{timestamp}] Analyzed {LOG_PATH.name} | Lines={stats['total_lines']} | "
        f"INFO={severity['INFO']}, WARNING={severity['WARNING']}, ERROR={severity['ERROR']} | "
        f"Output={REPORT_PATH.name}\n"
    )
    with open(path, "a", encoding="utf-8") as audit_file:
        audit_file.write(entry)


def main() -> None:
    """Run log generation, analysis, report writing, and audit appending."""
    generate_sample_log(LOG_PATH)
    stats = analyze_log_file(LOG_PATH)
    report_text = write_report(REPORT_PATH, stats)
    append_audit_log(AUDIT_PATH, stats)

    print(report_text)
    print(f"Generated files in {BASE_DIR}:")
    print(f"  - {LOG_PATH.name}")
    print(f"  - {REPORT_PATH.name}")
    print(f"  - {AUDIT_PATH.name}")


if __name__ == "__main__":
    main()
