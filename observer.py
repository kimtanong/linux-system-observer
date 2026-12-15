"""Compatibility entry point for source checkouts."""
from linux_system_observer.core import cpu_counters, cpu_percent, memory_percent, snapshot, classify, main
if __name__ == "__main__":
    raise SystemExit(main())
