# Multilinked structures

Section 2.4 of TAOCP is one long example. A compiler for a language with nested record declarations must store the declarations, check each qualified name that a program uses, and find the pairs of fields that a group move copies. The section designs the tables for these three jobs, and it shows that each link field of a node is a clue that saves a search.

The chapter has one file. It explains the declarations and the three rules for level numbers and names, the five links of a data table node, Algorithm A that builds the table with a stack, Algorithm B that checks a qualified reference, and Algorithm C that finds the corresponding pairs of two groups. Each algorithm runs by hand on one pair of declarations that the chapter made up, with a table of states. The chapter then counts the use of each link, shows which link can go and at what price, and checks the two-link layout in consecutive memory.

Read Sections 2.3.1 to 2.3.3 first, for the tree links, and Section 2.2.3 for the stack. The X1 volume has solutions for all 15 exercises of this section, and the exercise table names them.
