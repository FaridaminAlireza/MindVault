---
type: snippet
level: 1-foundation
subject: Python snippets
source: programming_cookbook/handy_snippets/measure_memory.py
tags: [programming/handy-snippets, level/1-foundation]
---
# Measure memory

Map: [[Python snippets (map)]] · Source: `programming_cookbook/handy_snippets/measure_memory.py`

> [!abstract] Overview *(added)*
> This snippet logs how much **memory** (resident set size, RSS, in MB) and **CPU** (%) the current Python process uses, appending one line per measurement to a text file. It uses the third-party package `psutil` (`pip install psutil`).
>
> RSS is the physical memory the process currently holds. CPU percent is measured over a short interval (0.1 s here), so a single reading is noisy; log several readings, as the example loop does.

## Code

```python
import psutil
import os
import time

# File to save results
output_file = "usage_log.txt"

def log_usage():
    process = psutil.Process(os.getpid())
    
    # Memory usage in MB
    memory_mb = process.memory_info().rss / (1024 * 1024)
    
    # CPU usage percentage over 0.1 second
    cpu_percent = process.cpu_percent(interval=0.1)
    
    log_line = f"Memory Usage: {memory_mb:.2f} MB, CPU Usage: {cpu_percent:.2f}%\n"
    
    # Append to file
    with open(output_file, "a") as f:
        f.write(log_line)

# Example usage
if __name__ == "__main__":
    for i in range(5):
        # Simulate workload
        x = [j**2 for j in range(10**6)]
        log_usage()
        time.sleep(1)
```
