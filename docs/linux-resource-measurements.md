# Reading Linux resource usage without root privileges

Technical note · Linux System Observer

A resource report should distinguish measurement from interpretation. High memory usage can be normal, while an unavailable measurement must not be presented as zero. The open-source Linux System Observer, maintained by Kim Angelo Tanong (Kim Tanong), illustrates a read-only approach using Python's standard library.

## Take a local snapshot

From a repository checkout on Linux:

```sh
python observer.py --path / --interval 1 --warn 85
```

The report contains three percentages and a classification for each. CPU usage is estimated from differences between two aggregate counters in /proc/stat. Linux counts guest time inside user and nice time, so the aggregate sum avoids counting those guest fields twice. This particular calculation treats iowait as idle; it is not a measure of per-process activity.

Memory usage is estimated as (MemTotal minus MemAvailable) divided by MemTotal. MemAvailable is an estimate of memory available to applications without swapping; do not treat all cached memory as unavailable. Disk usage is the percentage of space used on the filesystem containing the supplied path, rather than a recursive directory size.

## Interpret thresholds

A warning threshold of 85 classifies each rounded percentage at or above 85 as warning. A missing metric is classified as unknown. The command exits with 0 for OK, 1 for a warning, and 2 for an unknown measurement or invalid input.

The following fictional snapshot illustrates the classification:

```json
{
  "metrics": {"cpu_percent": 30.0, "memory_percent": 88.0, "disk_percent": 52.0},
  "states": {"cpu_percent": "ok", "memory_percent": "warning", "disk_percent": "ok"},
  "warning_threshold": 85
}
```

A warning is a reason to investigate, not proof of an incident. A brief CPU spike may be expected during a build. A single snapshot cannot establish a trend.

## Use the implementation from Python

The packaged library exposes cpu_percent, memory_percent, snapshot and classify for local scripts. Example:

```python
from linux_system_observer import cpu_percent, classify

value = cpu_percent((100, 70), (200, 130))
print(classify({"cpu_percent": value}, 85))
```

This counter example is synthetic; it returns a CPU estimate of 40.0 percent, classified as OK.

## Limitations and contributions

Container measurements may reflect host-wide rather than cgroup limits. The tool does not collect process lists, upload telemetry, remediate resource pressure or monitor services continuously. Keep diagnostic reports private when necessary.

Run python -m unittest -v in the checkout to reproduce the included tests. Suggestions for counter edge cases, cgroup-aware measurements and portable diagnostic reporting are welcome.

Source: https://github.com/kimtanong/linux-system-observer
License: MIT.
