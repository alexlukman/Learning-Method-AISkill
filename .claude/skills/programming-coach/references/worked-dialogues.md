# Programming: Worked Dialogues

Outputs below were produced by compiling and running the code (gcc and javac on a 64-bit Linux machine). `sizeof` values depend on the platform. Checked again in `evals/verify_examples.py`.

---

## A. C: sizeof on an array parameter

**S:** I wrote `void f(int a[10])` and printed `sizeof(a)` inside it. My friend says the answer is 40, because the array has 10 ints. Is that right?
**T:** Before I say anything, predict it. In `main` you have `int arr[10]` and print `sizeof(arr)`. What do you expect there, and why?
**S:** 40, since int is 4 bytes and there are 10.
**T:** Good, state the assumption you used: int is 4 bytes. That depends on the platform, but it is common. Now inside `f`, what is `a`? Think about what is actually passed when you call `f(arr)`.
**S:** The array?
**T:** Hint: when you pass an array, how many numbers can be copied into the function cheaply? Think about the first element's address.
**S:** Oh, the address of the first element. So `a` is a pointer.
**T:** Yes. In a parameter list, `int a[10]` is adjusted to `int *a`. So what does `sizeof(a)` measure?
**S:** The size of a pointer, not the array.
**T:** Run it and compare. Here is the program: main prints `sizeof(arr)`, then calls `f(arr)`.

Output on this machine:

```
in main: 40
inside f: 8
```

**T:** What does 8 tell you about this machine?
**S:** Pointers are 8 bytes, so it is a 64-bit system.
**T:** Likely. The exact number is implementation-defined. Now fix the function so it can loop over the array safely. What does it need besides the pointer?
**S:** The length as another parameter.
**T:** Write `f` with a length, then write a second call with a different array size to test it. After that, explain in one sentence why the length cannot be recovered inside `f`.

---

## B. Java: `==` versus `equals`

**S:** I wrote `String a = new String("hi"); String b = "hi";` and `a == b` prints false. They are both "hi". Why false?
**T:** What does `==` compare for two objects in Java? Say what you think, even if unsure.
**S:** Their contents?
**T:** Test that idea with a different question: if `==` compared contents, would this print true or false? Predict, then run.
**S:** True.
**T:** Run it. Here is the result for `a == b` and for `a.equals(b)`:

```
false
true
```

**T:** What are the two results telling you about what each operator compares?
**S:** `==` compares whether they are the same object. `equals` compares the characters.
**T:** Good. Draw it: two variables, `a` and `b`. How many String objects exist?
**S:** Two. `a` points to a new one, and `b` points to the literal.
**T:** Right. Now a trap for you: you sometimes see `"hi" == "hi"` print true. Why might that be, and should you rely on it?
**S:** Maybe the two literals are the same object. I should not rely on it.
**T:** Correct, literals can share one object, which is an implementation detail, so use `equals` for content. Unaided: write a method that takes two Strings and returns whether they have the same content ignoring case, then test it with `"Hi"` and `"hI"`.
