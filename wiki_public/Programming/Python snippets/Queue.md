---
type: snippet
level: 1-foundation
subject: Python snippets
source: programming_cookbook/handy_snippets/queue.py
tags: [programming/handy-snippets, level/1-foundation]
---
# Queue

Map: [[Python snippets (map)]] · Source: `programming_cookbook/handy_snippets/queue.py`

> [!abstract] Overview *(added)*
> `queue.Queue` is a **thread-safe** first-in, first-out (FIFO) queue: several threads can `put` and `get` items without corrupting it, because it locks internally. This makes it the standard way to pass work from a **producer** thread to a **consumer** thread, as in the example.
>
> `q.task_done()` tells the queue one item is finished, and `q.join()` waits until every item put on the queue has been marked done. Without threads, use the faster [[Deque|`collections.deque`]].

## Code

```python
import queue
import threading
import time

q = queue.Queue()

def producer():
    for i in range(5):
        print(f"Producing {i}")
        q.put(i)
        time.sleep(0.5)

def consumer():
    while True:
        item = q.get()
        print(f"Consuming {item}")
        q.task_done()

threading.Thread(target=producer).start()
threading.Thread(target=consumer, daemon=True).start()

q.join()  # Wait until all items are processed

# Ensures safe communication between threads.
# If you’re not dealing with threads you can use collections.deque.
```
