- Lock: Only one thread can acquire the lock at a time. The same thread cannot acquire it again before releasing it.
- RLock: Only one thread can own the lock at a time, but the same thread can acquire it multiple times.
1. First understand the problem – Race condition
Imagine two threads accessing the same variable.
import threadingcount = 0def increment():    global count    for i in range(100000):        count += 1t1 = threading.Thread(target=increment)t2 = threading.Thread(target=increment)t1.start()t2.start()t1.join()t2.join()print(count)



Expected output:
200000


But why can we get an incorrect result?

Because both threads may read and update the same variable simultaneously.

For example:
Initially: count = 10
Thread 1

Reads 10

Thread 2

Reads 10

Calculates 11
Calculates 11

Both write 11
Race condition
Expected 12, but got 11.


To prevent this problem, we use Lock and RLock.
2. Lock in Python
Lock is used to protect a critical section.

A critical section is the portion of code where shared data is accessed or modified.
Syntax
import threadinglock = threading.Lock()lock.acquire()# Critical sectionlock.release()



There are two important methods:
- acquire() – Acquires the lock.
- release() – Releases the lock.
Example: Two threads using Lock
import threadingcount = 0lock = threading.Lock()def increment():    global count    for i in range(5):        lock.acquire()        count += 1        print(threading.current_thread().name, count)        lock.release()t1 = threading.Thread(target=increment, name="Thread-1")t2 = threading.Thread(target=increment, name="Thread-2")t1.start()t2.start()t1.join()t2.join()print("Final count:", count)



Possible output:
Thread-1 1
Thread-1 2
Thread-2 3
Thread-2 4
Thread-1 5
Thread-2 6
Thread-1 7
Thread-2 8
Thread-1 9
Thread-2 10

Final count: 10


The exact order may change.

What happens here?
1. Thread-1 acquires the lock.
2. Thread-1 enters the critical section.
3. Thread-2 tries to acquire the lock.
4. Thread-2 waits until the lock becomes available.
5. Thread-1 releases the lock.
6. Thread-2 acquires the lock and executes.
Lock execution
Thread-1: acquire()
Lock acquired


Thread-2: acquire()
Waiting


Thread-1: release()
Lock released


Thread-2: Executes critical section
Lock acquired


Important question: What happens if the same thread acquires Lock twice?
Look at this code.
import threadinglock = threading.Lock()def task():    lock.acquire()    print("First acquire")    lock.acquire()    print("Second acquire")    lock.release()    lock.release()t1 = threading.Thread(target=task)t1.start()



Output:
First acquire


Why didn't it print Second acquire?

Because:
1. First acquire() obtains the lock.
2. Second acquire() tries to obtain the same lock again.
3. The lock is already acquired.
4. The same thread cannot acquire it again.
5. Therefore, it waits indefinitely.
Deadlock
This is an important limitation of Lock.
3. RLock in Python
RLock means Reentrant Lock.

It solves the repeated-acquisition problem.

The same thread can acquire an RLock multiple times.
Example
import threadinglock = threading.RLock()def task():    lock.acquire()    print("First acquire")    lock.acquire()    print("Second acquire")    lock.acquire()    print("Third acquire")    lock.release()    print("First release")    lock.release()    print("Second release")    lock.release()    print("Third release")t1 = threading.Thread(target=task)t1.start()t1.join()



Output:
First acquire
Second acquire
Third acquire
First release
Second release
Third release


Why does it work?

Because RLock allows the same thread to acquire the lock repeatedly.
How does RLock work?
It maintains two important things:
1. Owner – Which thread acquired the lock.
2. Recursion count – How many times the thread acquired the lock.
Let's see:
RLock execution
Operation	Count	Status
First acquire	1	Locked
Second acquire	2	Locked
Third acquire	3	Locked
First release	2	Locked
Second release	1	Locked
Third release	0	Unlocked


Important rule:

If you acquire an RLock three times, you must release it three times.

Until the count becomes zero, other threads cannot acquire it.
4. Why do we actually need RLock?
This is the most important part.

Consider a real example of nested function calls.

Function A calls Function B.

Both functions need to access the same shared resource.
Code
import threadinglock = threading.RLock()
                    def function_b():    
                    with lock:        
                      print("Inside function B")def function_a():    
                      with lock:        
                        print("Inside function A")        
                        function_b()       
                        print("Back to function A")
                        t1 = threading.Thread(target=function_a)
                        t1.start()t1.join()



Output:
Inside function A
Inside function B
Back to function A


Let's understand the execution.
Step-by-step execution
1. Function A starts
   
   Acquires RLock. Count = 1.
2. Function A calls Function B
   
   Function B tries to acquire the same RLock.
3. Function B acquires RLock
   
   Same thread owns the lock, so acquisition is allowed. Count = 2.
4. Function B completes
   
   Releases RLock. Count = 1.
5. Function A continues
   
   Prints Back to function A.
6. Function A completes
   
   Releases RLock. Count = 0.

What if we use threading.Lock() instead of threading.RLock()?

The program gets stuck inside Function B because Function B tries to acquire a lock already held by the same thread.

That's why RLock is useful for nested function calls.
5. Lock vs RLock – Final comparison
Feature	Lock	RLock
Allows only one owning thread	Yes	Yes
Same thread acquires multiple times	No	Yes
Tracks owner	No	Yes
Recursion count	No	Yes
Nested function calls	Can deadlock	Supports them

6. SystemVerilog comparison
Since you know SystemVerilog OOP and verification:

Think about two parallel processes accessing the same shared variable.
fork
    begin
        count = count + 1;
    end

    begin
        count = count + 1;
    end
join


Both processes can access the shared variable, which can lead to a race condition.

In Python, we use Lock or RLock to protect shared data.

A SystemVerilog semaphore with one key can provide mutual exclusion, similar to a Python Lock. However, it does not provide RLock's same-thread recursive ownership behavior.
