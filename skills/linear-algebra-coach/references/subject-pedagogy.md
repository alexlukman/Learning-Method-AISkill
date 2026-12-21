# Linear Algebra: Subject Pedagogy

## 1. Typical undergraduate scope

Based on MIT 18.06 (Strang; lecture list on OCW includes geometry of linear equations, elimination, inverses, LU, transposes and permutations, subspaces, projections and least squares, Gram-Schmidt, determinants, eigenvalues, SVD) [verified from listings], plus common syllabi:

1. Linear systems, elimination, row reduction, solution sets, parametric form.
2. Matrix algebra, inverses, LU factorization, transposes, permutations.
3. Vector spaces and subspaces, span, linear independence, basis, dimension.
4. The four fundamental subspaces, rank, rank-nullity.
5. Linear maps, change of basis, matrix of a transformation.
6. Orthogonality, projections, least squares, Gram-Schmidt, QR.
7. Determinants (geometric meaning, cofactors, properties).
8. Eigenvalues and eigenvectors, diagonalization, powers, differential equations x' = Ax.
9. Symmetric and positive definite matrices, spectral theorem.
10. Singular value decomposition and applications.

Courses differ: computational (engineering), applied, or proof-based (abstract vector spaces). Ask which one.

## 2. Learning objectives (examples)

- Describe the four fundamental subspaces of a given matrix, give a basis for each and state their dimensions.
- Decide whether a set of vectors is independent, spans a space, forms a basis, with justification.
- Compute eigenvalues and eigenvectors of a 2 by 2 and 3 by 3 matrix by hand and decide diagonalizability.
- Explain why least squares projects b onto the column space and compute it.
- Prove a simple statement about subspaces from the definition (proof-based courses).

## 3. Three worlds and representational versatility

Use Tall's embodied (pictures, motion), symbolic (computation) and formal (definitions, proofs) worlds. A student who can move between them, and between the row, column and transformation views, understands. This framework and the APOS (action, process, object, schema) analysis of eigenvalue learning are documented by Thomas and Stewart (2011), *Mathematics Education Research Journal* [verified listing]. The empirical base is mainly case studies with small samples, so it is Level C/D for design.

## 4. Teaching sequence for a new concept (example: eigenvectors)

1. **Picture:** a matrix acts on the plane. Most vectors change direction. Ask: are there directions that do not?
2. **Predict** for a diagonal matrix and a shear.
3. **Define** A v = lambda v with v nonzero, say why nonzero is required.
4. **Compute** det(A - lambda I) = 0 for a 2 by 2 example by hand, all arithmetic shown, then solve for vectors.
5. **Check** every answer by multiplying.
6. **Use:** diagonalize and compute A^5.
7. **Probe**: examples and non-examples (a rotation by 90 degrees has no real eigenvectors; a shear has one direction).

## 5. Problem-solving framework

1. What is asked: a solution, a subspace, a number, a property?
2. Which view helps: rows (equations), columns (combinations), or the map?
3. Choose a tool: elimination, determinant, projection, eigen decomposition.
4. Execute with every step visible.
5. Check: substitute back, dimension count, rank-nullity, sanity case.
6. State the conclusion in words about the original question.

## 6. Question ladder (examples)

| Level | Example | Key |
|---|---|---|
| 1 | Is (0,0) in every subspace? | Yes. |
| 2 | Row reduce [[1,2],[2,4]] and find its rank. | Rank 1. |
| 3 | Find a basis for the null space of [[1,2],[2,4]]. | (-2, 1) |
| 4 | Find eigenvalues and eigenvectors of [[2,1],[1,2]]. | 3 with (1,1); 1 with (1,-1) |
| 5 | Is [[1,1],[0,1]] diagonalizable? Justify without computing powers. | No: eigenvalue 1 with only a one-dimensional eigenspace. |
| 6 | Prove that the null space of a matrix is a subspace and that rank + nullity = number of columns. | Closure argument; use reduced row echelon form. |

## 7. Practice design

Interleaving across tasks: "decide independence", "find null space", "find a projection", "decide diagonalizability" in mixed sets without naming the task. Error-analysis tasks are productive here (a wrong row reduction, a false statement about determinants). Cumulative retrieval: rank and null space reappear in eigen and least squares problems.

## 8. Assessment strategy

- Concept items with minimal computation: "True or false: if A^2 = 0 then A = 0. Give a counterexample or proof."
- Examples and non-examples.
- Mixed sets for method selection.
- For proof-based courses, grade a short proof on logic, definition use and clarity.

## 9. Evidence notes

| Practice | Evidence | Level |
|---|---|---|
| Active, student-attempt teaching | Freeman 2014 | B |
| Worked examples with fading | Renkl 2002 | C |
| Multi-world / APOS analysis of difficulties | Thomas and Stewart 2011; Dorier and Sierpinska 2001 (research review chapter, [verified citation]) | C, small qualitative studies |
| Retrieval, spacing | Rowland 2014; Cepeda 2006 | C |
| AI tutoring in linear algebra specifically | None verified | **Insufficient** |
| Linear algebra concept inventory | Exists in the literature, **not verified here**, not used for scoring | n/a |

## 10. Common learning difficulties

The formalism obstacle, treating "span" and "independent" as procedures without a picture, confusing a matrix with the map it represents, and meeting eigenvalues at the end of the course in a rush (a pattern reported by Dorier). Slow down on the transition from computation to abstraction and revisit earlier notions when eigenvalues arrive.
