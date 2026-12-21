# Language Notes: Python, C, C++, Java

Use these notes to choose commands, flag pitfalls and keep explanations accurate. Always run code before presenting output. Tool availability varies, so check with `which` before assuming a compiler exists.

## Running code

| Language | Compile or run (typical) | Notes |
|---|---|---|
| Python 3 | `python3 file.py` | Interpreted. Use `python3 -I` when running untrusted files. |
| C | `gcc -std=c11 -Wall -Wextra -o prog file.c && ./prog` | Add `-fsanitize=address,undefined` to catch memory errors while learning. |
| C++ | `g++ -std=c++17 -Wall -Wextra -o prog file.cpp && ./prog` | Same sanitizers apply. |
| Java | `javac Main.java && java Main` | File name must match the public class name. |

If a tool is missing, say so and either install it (if allowed) or reason from the language rules while stating that output was not run.

## Python pitfalls

- Names refer to objects. Assignment copies references, not objects.
- Mutable default arguments are evaluated once.
- `is` versus `==`.
- `/` is true division, `//` is floor division, which floors toward negative infinity.
- Indentation is syntax.
- Integers have arbitrary size. Floats are binary approximations (`0.1 + 0.2 != 0.3`).

## C pitfalls

- Array parameters become pointers, so `sizeof` inside the function gives the pointer size.
- Strings are `char` arrays ending in `'\0'`. Forgetting the terminator or buffer size gives undefined behavior.
- Uninitialized local variables have indeterminate values.
- Returning a pointer to a local variable is a bug.
- `malloc` needs a matching `free`. Check for `NULL`.
- Signed integer overflow is undefined. Integer division truncates toward zero.
- `sizeof` results and type sizes are implementation-defined (common: int is 4 bytes, pointer 8 bytes on 64-bit desktops).
- `scanf` and `gets` risks: use bounded input.

## C++ pitfalls

- Prefer `std::string`, `std::vector` and smart pointers over raw arrays and `new` while learning.
- Copy versus reference parameters: `void f(vector<int> v)` copies. `const vector<int>& v` does not.
- Undefined behavior from out-of-range `operator[]` (use `.at()` while debugging).
- Object lifetime and destructors, rule of three and five at the right stage.
- Dangling references and iterators invalidated by modification.

## Java pitfalls

- `==` on objects compares references, `equals` compares contents.
- Pass by value: object references are copied, so a method can change an object's state but not reassign the caller's variable.
- Integer caching (`Integer a = 127, b = 127; a == b` is true, with 1000 often false) is an implementation detail. Teach `equals` rather than rely on it.
- Checked exceptions, null handling (`NullPointerException`), integer overflow wraps silently.
- `char` arithmetic and integer division.

## Cross-language comparison to use for transfer

| Idea | Python | C | C++ | Java |
|---|---|---|---|---|
| Object identity | `is` | pointer equality | pointer or reference | `==` on references |
| Content equality | `==` | `memcmp` / `strcmp` | `==` on std::string | `equals` |
| Dynamic array | `list` | `malloc` + size | `std::vector` | `ArrayList` |
| Memory freeing | garbage collected | manual `free` | RAII | garbage collected |
| Null | `None` | `NULL` | `nullptr` | `null` |
