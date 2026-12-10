ThreadPoolExecutor in Python
ThreadPoolExecutor is used to execute multiple tasks concurrently using a pool of threads.

In simple words, instead of creating a new thread for every task, Python maintains a group (pool) of reusable threads.

It is available in the concurrent.futures module.
1. Basic syntax
from concurrent.futures import ThreadPoolExecutordef task():    print("Task executing")with ThreadPoolExecutor(max_workers=3) as executor:    executor.submit(task)



Explanation:
- ThreadPoolExecutor – creates a pool of threads.
- max_workers=3 – maximum of 3 threads can execute tasks concurrently.
- executor.submit(task) – submits a function for execution.
- with – automatically shuts down the executor after the block finishes.
2. Example with multiple tasks
from concurrent.futures import ThreadPoolExecutorimport timedef task(n):    print(f"Task {n} started")    time.sleep(2)    print(f"Task {n} completed")with ThreadPoolExecutor(max_workers=3) as executor:    for i in range(5):        executor.submit(task, i)



Here:
- We have 5 tasks.
- We have only 3 worker threads.
- Initially, 3 tasks can execute concurrently.
- When one thread becomes available, it can execute another task.
Execution concept

Illustrative execution, not exact timing
Thread 1

Task 0


Thread 2

Task 1


Thread 3

Task 2



Available thread

Task 3


Available thread

Task 4



As workers finish, they pick up pending tasks.
3. Important methods
Method	Purpose
submit()	Submit one task
map()	Execute a function on multiple inputs
shutdown()	Stop accepting new tasks and clean up
result()	Get the result returned by a task
done()	Check whether a task has completed

4. Difference between Thread and ThreadPoolExecutor
Thread	ThreadPoolExecutor
Create threads manually	Manages threads automatically
You manage thread lifecycle	Executor manages lifecycle
More manual work	Easier task management
No built-in task queue management	Manages submitted tasks and pending work

5. Comparison with SystemVerilog
Since you know SystemVerilog:
- Python Thread → manually creating a thread.
- Python ThreadPoolExecutor → managing a group of reusable worker threads.
- Python submit() → submitting work to a worker.
- Python Future → represents a result that may become available later.
One important point: Python has a GIL (Global Interpreter Lock). In standard CPython, threads are particularly useful for I/O-bound tasks (file operations, waiting for commands, network operations). They generally don't provide true parallel execution of Python bytecode for CPU-bound tasks.
