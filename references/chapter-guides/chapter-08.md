# Chapter 8 - Structuring System Data Requirements

**Printed pages:** 255-306. **Primary skill:** `conceptual-data-modeling`.

## Role of this chapter

The chapter builds the conceptual data model independently of the physical DBMS. It explains what information the organization needs, how facts relate and what business rules govern them.

## Main topics

- **Conceptual data modeling process and deliverables:** gather facts, identify data concepts, model them and validate the result.
- **ER modeling:** entities, attributes, candidate keys/identifiers, optional/derived/multivalued attribute types, relationships and roles.
- **Degree and cardinality:** unary, binary and higher-degree relationships; minimum/maximum participation and optionality.
- **Associative entities:** model relationships that connect multiple entities and may carry their own attributes.
- **Supertypes/subtypes:** represent shared identity/common attributes and specialized subtype facts, with completeness/overlap rules.
- **Business rules:** define allowed values/domains and operational constraints; triggering operations may affect data state.
- **Database patterns:** reusable conceptual models can accelerate design but must be adapted to the organization's actual semantics.
- **Class diagrams appendix:** object/class representations, associations, associative classes, generalization and aggregation.

## Engineering workflow

1. Collect data facts and their lifecycle/source.
2. Define each entity and attribute in business language.
3. Identify candidate keys and prove uniqueness/minimality.
4. Name relationships with verbs; specify degree, cardinality and optionality at both ends.
5. Add associative entities for M:N facts or relationships with their own attributes.
6. Model subtype and recursive structures when business rules require them.
7. Record domains, business rules, triggering behavior and unresolved semantics.
8. Validate with scenarios and edge cases before relational transformation.

## Expected outputs

ERD, entity/attribute catalogue, candidate-key rationale, relationship catalogue, subtype constraints, domain/business-rule register and model validation scenarios.

## Related chapters and skills

- Ch. 6: requirement elicitation.
- Ch. 7: process models and data stores.
- Ch. 9: relational transformation and normalization.
- Skills: `requirements-engineering`, `process-modeling`, `logical-physical-database`.

## Page navigation

Conceptual model pp. 256-260; ER concepts pp. 261-274; subtypes/business rules pp. 274-278; database patterns pp. 279-283; class diagrams pp. 290-302.
