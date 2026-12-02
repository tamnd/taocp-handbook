# Operational semantics

To prove something about a program, one must first say what the program means, and a meaning is exact enough for a proof only if it is a mathematical object. The operational semantics of this chapter takes the meaning of a program to be what a machine does when it runs it. Chapter 2 already did this with a step function; here the machine is abstract, and its state is a map from variable names to integers.

The chapter starts with the while language, its states and the value of an expression, and proves two lemmas on expressions that every later proof uses. The small step relation then describes a run one step at a time; it is deterministic and a statement that has not finished can always move. The big step relation relates a statement and a state directly to the final state, and the two relations agree. Last, a fragment of the language is compiled into programs of the machine S8 of chapter 2, and the big step relation is the specification that the compiler must meet.

The chapter uses P1 (induction on a derivation is induction on its height, as in P1 Chapter 6) and P7.2 for S8. The assignment is written `:=`, the empty program $E$ and a state $\sigma$. Chapter 9 reads a triple $\{P\}\,S\,\{Q\}$ in the semantics of this chapter, and chapter 11 gives the same language as an inductive type of Lean.
