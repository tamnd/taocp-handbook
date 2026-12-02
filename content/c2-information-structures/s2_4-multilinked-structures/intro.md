# Multilinked structures

A compiler for a language with nested record declarations must store the declarations, decide which item a qualified name such as DAY OF INV refers to, and find the pairs of fields that a group move copies. Section 2.4 designs the tables for these three jobs, and its lesson is that each link field of a node is a clue that saves a search. The chapter builds a table of five links on one pair of declarations, runs the three algorithms on it step by step, counts what each link buys, and ends with a layout in consecutive memory that needs only two links.
