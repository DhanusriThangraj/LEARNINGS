deque means Double-Ended Queue in Python.

It is a data structure that allows you to add and remove elements from both the beginning and the end efficiently.

It is available in the collections module.
1. How to use deque?
from collections import dequedata = deque([10, 20, 30])print(data)



Output:
deque([10, 20, 30])


2. Adding elements
Deque provides two important methods.

A. append() – Add element at the right side (end)
data.append(40)print(data)



Output:
deque([10, 20, 30, 40])


B. appendleft() – Add element at the left side (beginning)
data.appendleft(5)print(data)



Output:
deque([5, 10, 20, 30, 40])


3. Removing elements
A. pop() – Remove from the right side
data.pop()print(data)



Output:
deque([5, 10, 20, 30])


B. popleft() – Remove from the left side
data.popleft()print(data)



Output:
deque([10, 20, 30])


4. Visual understanding
Deque operations
Left
Beginning
Right

10

20

30

40


appendleft(5)

Adds at beginning

append(50)

Adds at end

popleft()

Removes from beginning

pop()

Removes from end



5. Compare with SystemVerilog
Since you know SystemVerilog, think of a queue.

SystemVerilog:
int data[$];

data.push_back(10);
data.push_back(20);
data.push_front(5);

data.pop_front();
data.pop_back();


Python:
from collections import dequedata = deque()data.append(10)data.append(20)data.appendleft(5)data.popleft()data.pop()



SystemVerilog Queue	Python deque
push_back()	append()
push_front()	appendleft()
pop_front()	popleft()
pop_back()	pop()
