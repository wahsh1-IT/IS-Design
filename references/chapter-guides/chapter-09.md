# Chapter 9 - Designing Databases

**Printed pages:** 311-352. **Primary skill:** `logical-physical-database`.

## Role of this chapter

Chapter 9 moves from conceptual entities/relationships to normalized relational structures and then to physical database/file design. Logical correctness comes before performance-oriented physical trade-offs.

## Main topics

- **Relational model:** a relation has attributes/columns and unique rows; each cell contains a single value; row/column ordering does not define meaning.
- **Well-structured relations:** minimize unnecessary redundancy and avoid modification anomalies.
- **Functional dependencies and keys:** determine what attribute sets uniquely determine other attributes from domain knowledge.
- **Normalization:** 1NF atomicity/relation properties; 2NF full-key dependency; 3NF removal of non-key transitive dependencies. Document decomposition and resulting keys.
- **ER-to-relational transformation:** regular/weak entities; 1:1, 1:N, M:N; unary relationships; associative entities; supertype/subtype mapping.
- **Merging relations:** integrate overlapping views while detecting duplicate entity representations, naming conflicts, non-key dependencies and class/subclass situations.
- **Physical database design:** choose fields/types, data integrity constraints, physical tables, row arrangement and controls for files.
- **File organization:** sequential, indexed and hashed approaches have different access trade-offs.
- **Denormalization/partitioning:** optimize workload only with measured justification; understand duplicated facts and update anomalies.

## Engineering workflow

1. Transform the validated ERD into candidate relations.
2. Identify candidate keys, PKs, FKs and relationship attributes.
3. Establish functional dependencies from business rules.
4. Check 1NF, then partial dependencies/2NF, then transitive dependencies/3NF.
5. Validate lossless decomposition and dependency preservation where possible.
6. Merge duplicate views only after checking semantics and non-key dependencies.
7. Define data types, constraints, nullability, referential actions and validation.
8. Tune indexes/file organization with workload evidence; document denormalization trade-offs.

## Expected outputs

Normalized schema, PK/FK map, FD register, decomposition evidence, data dictionary, integrity constraints, physical design and index rationale.

## Related chapters and skills

- Ch. 8: conceptual ER model.
- Ch. 10-11: screen/report data and input constraints.
- Ch. 13-14: migration, backup, testing and maintenance.
- Skills: `conceptual-data-modeling`, `forms-reports-design`, `input-validation`, `design-assurance-review`.

## Page navigation

Relational model p. 317; normalization/FDs pp. 318-321; ER transformation pp. 321-326; merging relations pp. 326-330; physical database pp. 331-342.
