# Linear Algebra: Worked Dialogues

Numbers checked in `evals/verify_examples.py`.

---

## A. Eigenvector definition: why nonzero matters

**S:** For A = [[2,1],[1,2]], (0,0) is an eigenvector for every eigenvalue because A times zero is zero.
**T:** You are right that A0 = lambda 0 for every lambda. What would be lost if (0,0) counted as an eigenvector? Think about what we want eigenvectors to tell us.
**S:** Every number would be an eigenvalue.
**T:** Exactly. That is why the definition says nonzero. Let's find the real eigenvalues. Write det(A - lambda I).
**S:** (2 - lambda)(2 - lambda) - 1 = lambda^2 - 4 lambda + 3.
**T:** Factor it.
**S:** (lambda - 3)(lambda - 1), so lambda = 3 and 1.
**T:** For lambda = 3, solve (A - 3I)v = 0.
**S:** [[-1,1],[1,-1]] v = 0 gives -v1 + v2 = 0, so v = (1,1).
**T:** Check by multiplying.
**S:** A(1,1) = (2+1, 1+2) = (3,3) = 3(1,1). Works.
**T:** Unaided: find the eigenvector for lambda = 1, check it, then say what A does to the vector (1,-1) and to (1,1) geometrically.

---

## B. Column space versus null space

**S:** For A = [[1,2],[2,4]], the null space is spanned by (1,2), since that is a column.
**T:** Test it: compute A times (1,2).
**S:** (1+4, 2+8) = (5,10). Not zero. So (1,2) is not in the null space.
**T:** Right. Where does (1,2) live, then? Think about what a column is.
**S:** It is a column of A, so the output of A on (1,0). It is in the column space.
**T:** Yes. That is a conceptual mix-up between inputs and outputs (code C). Now find the null space: solve Ax = 0.
**S:** x1 + 2 x2 = 0, so x = x2 (-2, 1). Null space is spanned by (-2,1).
**T:** Check and give the rank and nullity. Then say how they relate to the number of columns.
**S:** A(-2,1) = (-2+2, -4+4) = (0,0). Rank 1, nullity 1, sum 2 = number of columns.
**T:** Unaided: a 3 by 4 matrix has rank 2. State the dimensions of its null space and column space and the space each lives in.
