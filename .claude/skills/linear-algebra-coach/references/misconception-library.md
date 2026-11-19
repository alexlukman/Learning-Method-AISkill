# Linear Algebra: Misconception Library

Labels: **[Lit]** pattern reported in the linear algebra education literature (the eigenvalue and formalism difficulties are documented by Stewart and Thomas and by Dorier and Sierpinska [verified listings], specific entries not individually re-verified); **[H]** practitioner-reported hypothesis. Use the diagnostic question to test whether this student holds it.

## L1. AB = BA [H]
- **Why:** scalar multiplication commutes.
- **Correct:** matrix multiplication is generally not commutative. It composes maps in an order.
- **Diagnostic:** "Compute AB and BA for A = [[1,1],[0,1]] and B = [[1,0],[1,1]]."
- **Exercise:** interpret both as shear compositions and draw the images of the unit square.
- **Follow-up:** "When does AB = BA hold?" (for example, powers of the same matrix)

## L2. det(A + B) = det(A) + det(B) [H]
- **Why:** linearity is overgeneralized.
- **Correct:** the determinant is linear in each row separately, not in the matrix. det(AB) = det(A) det(B).
- **Diagnostic:** "Take A = I and B = I in 2 by 2. Compare det(A + B) with the sum."
- **Exercise:** check det(2I) for n = 2 and 3.
- **Follow-up:** "What does det(cA) equal?" (c^n det A)

## L3. Pairwise independence is enough [Lit]
- **Why:** "no vector is a multiple of another" feels like independence.
- **Correct:** independence concerns all combinations. (1,0), (0,1), (1,1) are pairwise non-parallel but dependent.
- **Diagnostic:** "Are (1,0), (0,1), (1,1) independent?"
- **Exercise:** find the nontrivial combination equal to 0.
- **Follow-up:** "How many independent vectors can R^2 hold?"

## L4. The zero vector can be an eigenvector, or eigenvalue 0 is not allowed [Lit]
- **Why:** A0 = lambda 0 holds for every lambda, and eigenvalue 0 seems "degenerate".
- **Correct:** eigenvectors are nonzero by definition. Eigenvalue 0 is allowed and means the matrix is singular.
- **Diagnostic:** "Is (0,0) an eigenvector of [[2,1],[1,2]]? Is 0 an eigenvalue of [[1,2],[2,4]]?"
- **Exercise:** find eigenvalues of [[1,2],[2,4]] (0 and 5).
- **Follow-up:** "What does an eigenvalue of 0 say about the null space?"

## L5. Column space and null space are confused [H]
- **Why:** both are "subspaces of a matrix".
- **Correct:** for an m by n matrix, the null space lives in R^n (inputs), the column space lives in R^m (outputs).
- **Diagnostic:** "For A = [[1,2,3],[0,1,1]], in which space does each live?"
- **Exercise:** write one vector from each and say which space it is in.
- **Follow-up:** "Why are rank + nullity equal to n?"

## L6. A^2 = 0 implies A = 0 [H]
- **Why:** x^2 = 0 implies x = 0 for numbers.
- **Correct:** matrices can have nonzero nilpotents: [[0,1],[0,0]].
- **Diagnostic:** "Find a nonzero 2 by 2 matrix with A^2 = 0."
- **Exercise:** interpret as a map that sends the plane into a line that is then sent to 0.
- **Follow-up:** "What are the eigenvalues of a nilpotent matrix?"

## L7. Row operations preserve the column space [H]
- **Why:** row operations "do not change the matrix".
- **Correct:** row operations preserve the row space and null space. They change the column space, but they preserve which columns are dependent.
- **Diagnostic:** "Row reduce [[1,2],[2,4]] and compare the column spaces."
- **Exercise:** pivot columns of the original matrix give a basis for the original column space.
- **Follow-up:** "Why use the original columns, not the reduced ones?"

## L8. Diagonalizable if and only if invertible [Lit/H]
- **Why:** both are "nice" properties.
- **Correct:** independent notions. [[1,0],[0,0]] is diagonalizable and singular. [[1,1],[0,1]] is invertible and not diagonalizable.
- **Diagnostic:** "Give an example for each combination."
- **Exercise:** fill a 2 by 2 table of examples.
- **Follow-up:** "What does diagonalizable require?" (n independent eigenvectors)

## L9. If Ax = b has a solution, it is unique [H]
- **Why:** a single answer from elimination in simple cases.
- **Correct:** solution sets are a particular solution plus the null space. Unique only if the null space is {0}.
- **Diagnostic:** "Describe all solutions of x + y = 2."
- **Exercise:** write the solution in parametric vector form.
- **Follow-up:** "What does a free column tell you?"

## L10. Orthogonal means orthonormal, and projection needs no normalization [H]
- **Why:** terms blur and the projection formula is memorized.
- **Correct:** orthogonal vectors have zero dot product. Orthonormal also have length 1. Projection of b on a is (a.b / a.a) a, which requires the denominator.
- **Diagnostic:** "Project (3,4) onto (2,0) and onto (1,1)."
- **Exercise:** compute with and without normalizing and compare.
- **Follow-up:** "Why does Gram-Schmidt normalize?"
