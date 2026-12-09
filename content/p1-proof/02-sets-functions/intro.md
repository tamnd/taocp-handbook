# Sets, functions and finite counting

Sets and functions are the objects of every proof in this volume and in TAOCP. A list of keys is a set, an algorithm computes a function from inputs to outputs, and the number of steps of a loop is the size of a finite set of events. Because so much rests on them, the definitions have to be exact and the basic proofs have to be familiar.

A set is determined by its members, so two sets are equal when they have the same elements, and most proofs about sets take an arbitrary element and follow it through the definitions. A function is a rule with a domain and a codomain, and two questions decide what it can do: can two inputs share an output, and is every output reached? The functions for which the answers are no and yes turn out to be exactly those that have an inverse. Counting then rests on one idea, that two sets have the same size when a bijection joins them, and the sum rule, the product rule and the rule of inclusion and exclusion all follow from it. The pigeonhole principle is the first result of the volume that bears directly on the design of algorithms, since it shows that a hash table of $m$ places cannot hold $m + 1$ keys with no collision.

The chapter prepares TAOCP Section 1.2.3, where the sum over a set of indices needs a finite set and a bijection for the change of the index, and Section 1.2.4, where the floor function is a function in the sense of Section 2. P2 uses the three counting rules without a reference, and Chapter 7 returns to functions as relations.

The chapter assumes Chapter 1. The spine texts are Velleman, *How to Prove It*, Chapters 1, 4 and 5, and Lehman, Leighton and Meyer, *Mathematics for Computer Science*, Chapters 4 and 5. The solutions to the exercises are in the last chapter of the volume.
