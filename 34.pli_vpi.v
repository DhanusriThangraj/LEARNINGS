In DPI (Direct Programming Interface) used in SystemVerilog and C/C++ integration, PLI and VPI are interfaces that allow communication between the Verilog simulator and external programming languages such as C.

Let's understand them one by one.
1. What is PLI?
PLI – Programming Language Interface

PLI is an interface that allows external C programs to interact with Verilog simulation.

It helps you:
- Access Verilog signals from C.
- Read and modify signal values.
- Control simulation.
- Extend Verilog simulator functionality using C code.
PLI has two major interfaces:
1. TF (Task and Function interface)
2. ACC (Access interface)
2. What is VPI?
VPI – Verilog Procedural Interface

VPI is an API defined by the Verilog standard that allows C/C++ code to interact with the Verilog simulator.

Using VPI, you can:
- Read RTL signal values.
- Write values into RTL signals.
- Access module hierarchy.
- Traverse signals, modules, registers, etc.
- Register callbacks for simulation events.
For example, you can access an RTL signal from C code without modifying the RTL.
3. How do PLI and VPI relate to DPI?
Feature	PLI	VPI	DPI
Full form	Programming Language Interface	Verilog Procedural Interface	Direct Programming Interface
Purpose	C interaction with Verilog	Access and control simulator objects	Direct SV and C function calls
Complexity	Older, more complex	More flexible, simulator-oriented	Simpler
Access RTL hierarchy	Yes	Yes	Not directly like VPI
Standard	Legacy interfaces	IEEE Verilog/VPI	IEEE SystemVerilog

4. DPI vs VPI – Simple example
Suppose you have an RTL signal:
module test;
  logic [7:0] data;
endmodule


Using DPI:

SystemVerilog directly calls a C function.

SystemVerilog:
import "DPI-C" function int add(int a, int b);

initial begin
  $display("%0d", add(10, 20));
end


C code:
int add(int a, int b)
{
    return a + b;
}


Here, SystemVerilog calls the C function directly.

Using VPI:

C code can access the simulator's data signal through its hierarchical name and read or modify its value.

For example, VPI can locate:
test.data


and retrieve its current value.
5. Where are they used in VLSI verification?
- DPI: Connecting SystemVerilog testbenches with C/C++ reference models, algorithms and external models.
- VPI: Accessing RTL signals, monitoring simulation events and building simulator utilities.
- PLI: Legacy Verilog-C integration and older simulator extensions.
Important
 Remember this difference:
- DPI = Direct function calls between SystemVerilog and C/C++.
- VPI = C/C++ accesses and controls simulator objects.
- PLI = Older interface family for connecting external programs with Verilog.
Since you're working in Design Verification, DPI is particularly useful when you need to compare RTL outputs against a C reference model, such as a scrambler or de-scrambler implementation.
