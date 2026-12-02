# Machine words and number representations

A machine keeps a number in a fixed number of places, each with a finite set of digits, and the number of places is the width of the word. This one fact separates what a program does on a machine from what its formulas say about the integers: a sum can leave the range of the word, and a product can lose its high part. The chapter makes the rules exact, so that later chapters can prove a program correct on the machine and not on the integers of mathematics.

The first rule is the meaning of a row of digits as a number in radix $b$: every number in range has exactly one row, and two algorithms convert in the two directions. A sign then raises the question of how to write negative numbers. The three usual answers, sign and magnitude, ones complement and twos complement, differ in what happens at the edge of the range, and that difference gives the rule of overflow and the value of a word of MIX. Last, programs use parts of words, so the chapter cuts a word into bytes and fields and proves the laws of load and store for the field specification $(L:R)$ of MIX.

The chapter is the base of the case studies of chapters 3 and 4 and of TAOCP Section 1.3.1. It uses only P1: induction, division with remainder and the floor function. The Lean parts rest on `TAOCP/MIX/Word.lean`, `TAOCP/MIX/Field.lean` and the lemmas of Mathlib on digits.
