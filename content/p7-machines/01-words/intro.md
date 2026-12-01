# Machine words and number representations

A machine keeps a number in a fixed number of places. The place has a finite set of digits, and the number of places is the width of the word. Every statement about what a program computes depends on this fact: a sum can leave the range of the word, and a product can lose its high part. This chapter gives the exact rules, so that a later chapter can prove a program correct on the machine and not on the integers of mathematics.

Section 1 defines the representation of a natural number in radix $b$, proves that the representation exists and is unique, and gives the algorithms of conversion. Section 2 adds the sign. It compares sign and magnitude, ones complement and twos complement, proves the rule of the overflow, and gives the value of a word of MIX. Section 3 cuts a word into bytes and fields, with the rules of load and store that MIX uses for its field specification $(L:R)$.

The chapter is the base of the case studies of chapters 3 and 4, and of TAOCP Section 1.3.1. It uses only P1: induction, the division with remainder and the floor function. The Lean parts name the declarations of the project in `TAOCP/MIX/Word.lean` and `TAOCP/MIX/Field.lean`, and the lemmas of Mathlib on digits.
