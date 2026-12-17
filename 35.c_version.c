What Changed Between C89 and C99
In older C89/C90, you had to declare all variables at the very top of a function before any code ran. You were not allowed to write int i = 0 inside the for (...) parentheses:
C89 (Old): int i; for (i = 0; i < 16; i++)
C99 (New): for (int i = 0; i < 16; i++)
Because your Makefile line (gcc -shared -fPIC -I/tool/siemens/questa-2024.3/questasim/include ../src/scrambler.c -o scrambler.so) does not specify which C version to use, the older GCC on your Linux server falls back to C89 and flags lines 72, 78, and 80.
