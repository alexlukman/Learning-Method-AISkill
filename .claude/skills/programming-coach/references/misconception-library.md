# Programming: Misconception Library

Labels: **[Lit]** pattern reported in computing education research (for example the survey of misconceptions by Qian and Lehman, 2017 [not re-verified]); **[H]** practitioner-reported hypothesis. Test with the diagnostic and, where possible, run the code.

## P1. A variable is a name for a value that changes "in the math sense" [Lit]
- **Why:** `x = x + 1` looks like a false equation.
- **Correct:** assignment evaluates the right side, then stores the result in the left variable.
- **Diagnostic:** "After `x = 3; x = x + 1`, what is x? Why is that not a contradiction?"
- **Exercise:** trace a table of x over several lines.
- **Follow-up:** swap two variables using a temporary.

## P2. Assignment of one variable to another links them [Lit]
- **Why:** `b = a` feels like b follows a.
- **Correct:** for numbers, the value is copied. For lists in Python, the reference is copied, so both names refer to one object.
- **Diagnostic (Python):** "`a = [1,2]; b = a; b.append(3)`. What is a?" (it is [1, 2, 3])
- **Exercise:** draw names as labels attached to objects. Compare `b = a[:]`.
- **Follow-up:** "What does `is` test? What does `==` test?"

## P3. Mutable default arguments are fresh on each call [H/Lit]
- **Why:** reads like a new list per call.
- **Correct:** Python evaluates default values once, when the function is defined.
- **Diagnostic:** "`def f(x, acc=[]): acc.append(x); return acc`. Call `f(1)` then `f(2)`. What is returned?"
- **Exercise:** run it, then fix with `None` as the default.
- **Follow-up:** "Which other default values are risky?"

## P4. Arrays passed to a C function keep their size [H]
- **Why:** in the caller, `sizeof(arr)` gave the full size.
- **Correct:** an array parameter is adjusted to a pointer, so `sizeof` inside the function is the pointer size.
- **Diagnostic:** "Inside `void f(int a[10])`, what is `sizeof(a)`? In main, for `int arr[10]`?"
- **Exercise:** print both and pass the length explicitly.
- **Follow-up:** "How does `char *` strings end?" (null terminator)

## P5. Pointers are the thing they point to [Lit/H]
- **Why:** pointer and value share syntax.
- **Correct:** a pointer stores an address. `*p` follows it. `p + 1` moves by one element, not one byte.
- **Diagnostic:** "What do `p`, `*p` and `&p` mean for `int x = 5; int *p = &x;`?"
- **Exercise:** draw boxes and arrows, then print the addresses and values.
- **Follow-up:** "What happens if p is uninitialized or points to freed memory?" (undefined behavior)

## P6. `==` compares string contents in Java [Lit/H]
- **Why:** Python and many other languages compare contents.
- **Correct:** in Java, `==` on objects compares references. Use `equals` for contents.
- **Diagnostic:** "`new String("hi") == "hi"`? and `.equals`?"
- **Exercise:** run it and explain with a reference diagram.
- **Follow-up:** "Why does `"hi" == "hi"` often print true?" (string literal interning, an implementation detail to not rely on)

## P7. Integer division and overflow behave like math [H]
- **Why:** math intuition.
- **Correct:** in C, C++ and Java, `7 / 2` is 3 for integers. In Python 3, `/` gives a float and `//` floor-divides. Signed overflow is undefined behavior in C and C++, and wraps in Java.
- **Diagnostic:** "What do `7/2`, `-7/2` and `7%3` give in C? In Python?"
- **Exercise:** run both languages and compare for negatives.
- **Follow-up:** "What is the largest int on your machine?"

## P8. The loop variable lives after the loop or the loop runs one extra time [H]
- **Why:** off-by-one confusion between `<` and `<=`, index starts, and ranges.
- **Correct:** Python `range(n)` is 0 to n-1. C and Java loops depend on the condition you write.
- **Diagnostic:** "How many times does `for (i = 1; i <= 5; i++)` run? `for i in range(1, 5)`?"
- **Exercise:** trace the first and last iteration of each.
- **Follow-up:** "How would you test the boundaries?"

## P9. If the program compiles and runs, it is correct [H]
- **Why:** novices see output and stop.
- **Correct:** passing one test shows little. Test edge cases and invalid inputs.
- **Diagnostic:** "Give three inputs for which your function might fail."
- **Exercise:** write a tiny test list before coding.
- **Follow-up:** "How would you know your sorting function works on an empty array?"

## P10. Recursion needs the function to "remember" via loop-like state [H]
- **Why:** hard to picture the call stack.
- **Correct:** each call has its own variables. The base case stops it. Work happens on the way down, up or both.
- **Diagnostic:** "Trace `fact(3)` showing each call and return."
- **Exercise:** draw stack frames.
- **Follow-up:** "What happens without a base case?"
