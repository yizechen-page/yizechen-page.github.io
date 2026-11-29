# Faster constraint screening for unit commitment

## Research question

Which transmission constraints can be removed before solving unit commitment?

## Approach

The method uses the vertices of an outer approximation to the feasible region to identify redundant constraints. Tightened variable bounds reduce the number of linear programs needed for screening, and matrix operations test the resulting vertices.

## Why it matters

Constraint screening can reduce the computational burden of repeated scheduling problems while retaining the constraints that matter.
