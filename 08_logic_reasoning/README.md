# 08. Logic And Reasoning

Logic lets AI reason from facts and rules.

Example:

```text
If it rains, the road is wet.
It rains.
Therefore, the road is wet.
```

## Propositional Logic

**Proposition** (mệnh đề): a statement that is true or false.

| Symbol | Meaning |
| --- | --- |
| `not P` | not P |
| `P and Q` | P and Q |
| `P or Q` | P or Q |
| `P -> Q` | if P then Q |
| `P <-> Q` | P if and only if Q |

## First-Order Logic

First-order logic adds objects, variables, relations, and quantifiers.

**Quantifier** (lượng từ): symbol such as "for all" or "exists".

Example:

```text
For all x, Human(x) -> Mortal(x)
Human(Socrates)
Therefore, Mortal(Socrates)
```

## Inference

| Method | Meaning |
| --- | --- |
| Forward Chaining | start from known facts and infer new facts |
| Backward Chaining | start from goal and prove required facts |
| Resolution | prove by contradiction (chứng minh phản chứng) |
