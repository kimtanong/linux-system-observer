"""Read-only Linux resource snapshot with explicit threshold evaluation."""
import argparse
import json
import shutil
import time
from pathlib import Path


def cpu_counters(text):
    fields = text.splitlines()[0].split()
    if fields[0] != 'cpu' or len(fields) < 5:
        raise ValueError('Missing aggregate CPU counters')
    ticks = [int(x) for x in fields[1:9]]
    return sum(ticks), sum(ticks[3:5])


def cpu_percent(before, after):
    total, idle = (b-a for a,b in zip(before, after))
    if total <= 0 or idle < 0 or idle > total:
        return None
    return round(100*(total-idle)/total, 1)


def memory_percent(text):
    values = {}
    for line in text.splitlines():
        key, sep, value = line.partition(':')
        if sep and key in ('MemTotal', 'MemAvailable'):
            fields = value.split()
            if key in values or len(fields) != 2 or fields[1] != 'kB':
                return None
            try:
                values[key] = int(fields[0])
            except ValueError:
                return None
    total, free = values.get('MemTotal', 0), values.get('MemAvailable')
    if total <= 0 or free is None or not 0 <= free <= total:
        return None
    return round(100*(total-free)/total, 1)


def classify(metrics, limit):
    return {key: ('unknown' if value is None else 'warning' if value >= limit else 'ok')
            for key, value in metrics.items()}


def snapshot(path, interval):
    proc = Path('/proc')
    a = cpu_counters((proc/'stat').read_text())
    time.sleep(interval)
    b = cpu_counters((proc/'stat').read_text())
    disk = shutil.disk_usage(path)
    return {'cpu_percent': cpu_percent(a,b),
            'memory_percent': memory_percent((proc/'meminfo').read_text()),
            'disk_percent': round(100*disk.used/disk.total, 1) if disk.total else None}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--path', default='/')
    p.add_argument('--interval', type=float, default=1)
    p.add_argument('--warn', type=float, default=85)
    args = p.parse_args()
    if not 0.1 <= args.interval <= 60 or not 0 <= args.warn <= 100:
        p.error('interval must be 0.1..60 seconds; warn must be 0..100')
    try:
        values = snapshot(args.path,args.interval)
    except (OSError, ValueError, IndexError) as exc:
        p.exit(2, f'Snapshot unavailable: {exc}\n')
    states = classify(values,args.warn)
    print(json.dumps({'metrics':values,'states':states,'warning_threshold':args.warn},indent=2))
    return 2 if 'unknown' in states.values() else int('warning' in states.values())


if __name__ == '__main__':
    raise SystemExit(main())
