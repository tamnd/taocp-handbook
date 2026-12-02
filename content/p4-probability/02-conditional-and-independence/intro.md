# Conditional probability and independence

An algorithm that reads its input step by step learns something about the input as it runs, and the analysis must then ask for the probability of an event given what has been seen. That is the conditional probability. Its special case, where the information changes nothing, is independence, and it is the property that lets probabilities of separate steps be multiplied.

Section 2.1 defines the conditional probability and shows that it is a probability space of its own; from the definition come the multiplication rule, the law of total probability and the rule of Bayes. Section 2.2 defines independence for two events and for a family. The smallest examples show that independence of pairs is weaker than independence of the whole family, and the proof that independence survives complements prepares the formula for the probability that at least one of several events occurs. Section 2.3 uses both ideas on two checks that make a random choice: the test of a matrix product by a random $0/1$ vector and the test of a polynomial identity at a random point. Section 2.4 draws from an urn without replacement, which leads to the hypergeometric law and to the posterior probability of a hypothesis.

The chapter serves TAOCP Section 3.3.1, where the trials of a statistical test must be independent, and Section 3.3.2, where the tests draw samples without replacement. It serves Section 4.6.1 through the evaluation of a polynomial at a point, and Section 1.2.10 through the conditional use of the maximum. Chapters 3 to 9 of this volume use the rules of Section 2.1 and the product rule of Section 2.2 on almost every page.

The chapter assumes Chapter 1 of this volume, the binomial coefficients of P2 Chapter 6 and the convolution of P2 Chapter 7.
