# Loop invariants and termination

A loop runs its body again and again, and a proof about a loop cannot follow the passes one by one, because their number is not known in advance. The way out is to stop looking at the passes and look for one statement that never changes its truth: an invariant. If the statement is true when the loop starts, and each pass keeps it true, then it is true after every pass, however many there are. The proof is an induction on the passes, and the chapters on induction have prepared it.

An invariant alone proves less than it seems to. It says what is true if the loop stops, and says nothing about whether the loop stops. A loop that never ends has every invariant one cares to name, and satisfies every promise about its exit, since the exit never comes. So a second quantity is needed, a variant, which falls at each pass in a well-founded set and so cannot fall forever. Together the two give total correctness: the loop ends, and it ends with the right answer. The limits of the method show in the Collatz process, where an invariant is easy to state and no variant is known.

The method is then applied to Algorithm 1.1E of TAOCP, to the extended algorithm of Section 1.2.1, where the assertions are attached to the arrows of a flow chart, and to a second algorithm for the greatest common divisor that uses shifts. These are the proofs that TAOCP gives for its algorithms, and later volumes use an invariant for every loop that they prove correct.

The chapter assumes Chapters 1 to 7: the induction of Chapter 4, the Euclid algorithm of Chapter 5 and the well-founded relations of Chapter 7. The spine texts are Lehman, Leighton and Meyer, *Mathematics for Computer Science*, Chapter 6, and Velleman, *How to Prove It*, Chapter 6.
