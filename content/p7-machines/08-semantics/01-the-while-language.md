---
title: The while language
follows: "1.1"
sources: [Knu97]
reads_with: []
requires: [P1, P7.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The while language

### Statement

The language of this chapter has five kinds of statement and no procedure, array or input, yet it has a loop, a test and variables, which is enough to write an algorithm whose data are a few integers, such as Euclid's algorithm.

**Definition P7.8.1 (syntax).** Let $\text{Var}$ be a set of variable names $x, y, z, \dots$. An *expression* $e$ is one of: a numeral $n$ (an integer), a variable $x$, or $e_1 + e_2$, $e_1 - e_2$, $e_1 \cdot e_2$. A *test* $b$ is one of: $\text{true}$, $\text{false}$, $e_1 = e_2$, $e_1 < e_2$, $\neg b_1$, $b_1 \wedge b_2$. A *statement* $S$ is one of:

- $\text{skip}$,
- $x := e$,
- $S_1 ; S_2$,
- $\text{if } b \text{ then } S_1 \text{ else } S_2$,
- $\text{while } b \text{ do } S_1$.

A statement is a tree; parentheses show the tree where the text is ambiguous. The operator ; groups to the right, so $S_1 ; S_2 ; S_3$ means $S_1 ; (S_2 ; S_3)$.

**Example P7.8.2.** The statement $y := 0 ;\ \text{while } \neg(x = 0) \text{ do } (y := y + x ;\ x := x - 1)$ is an assignment followed by a loop whose body is two assignments. Call it $P_{\text{sum}}$. It adds the numbers $x, x - 1, \dots, 1$ into $y$.

**Example P7.8.3.** The statement $\text{while true do skip}$ is a loop whose test is always true and whose body does nothing, so it never stops.

The values of the variables live in a state, which an assignment changes.

**Definition P7.8.4 (state).** A *state* is a function $\sigma$ from $\text{Var}$ to the integers. The *update* $\sigma[x \mapsto v]$ is the state with $\sigma[x \mapsto v](x) = v$ and $\sigma[x \mapsto v](y) = \sigma(y)$ for $y \ne x$.

A state is written as a list of the values of the variables that matter, such as $(x = 3, y = 0)$; the other variables have values that no statement of the example reads.

**Example P7.8.5.** For $\sigma = (x = 3, y = 0)$, the state $\sigma[y \mapsto 7]$ is $(x = 3, y = 7)$, and $\sigma[x \mapsto 1][y \mapsto \sigma(x)]$ is $(x = 1, y = 3)$, since $\sigma(x)$ is the old value $3$.

**Example P7.8.6.** Two updates of the same variable leave only the second: $\sigma[x \mapsto 4][x \mapsto 9]$ is $\sigma[x \mapsto 9]$.

The value of an expression or test in a state is defined by recursion on its tree.

**Definition P7.8.7 (value of an expression and of a test).** The value $\llbracket e \rrbracket\sigma$, an integer, and the value $\llbracket b \rrbracket\sigma$, true or false, are given by recursion on the tree:

$$\llbracket n \rrbracket\sigma = n,\quad \llbracket x \rrbracket\sigma = \sigma(x),\quad \llbracket e_1 \circ e_2 \rrbracket\sigma = \llbracket e_1 \rrbracket\sigma \circ \llbracket e_2 \rrbracket\sigma \ \text{ for } \circ \in \{+, -, \cdot\},$$

$$\llbracket e_1 = e_2 \rrbracket\sigma \text{ is true iff } \llbracket e_1 \rrbracket\sigma = \llbracket e_2 \rrbracket\sigma,\quad \llbracket e_1 < e_2 \rrbracket\sigma \text{ is true iff } \llbracket e_1 \rrbracket\sigma < \llbracket e_2 \rrbracket\sigma,$$

and $\neg$, $\wedge$ act as in logic, $\llbracket\text{true}\rrbracket\sigma$ is true and $\llbracket\text{false}\rrbracket\sigma$ is false.

**Example P7.8.8.** Take $\sigma = (x = 4, y = -2)$. Then $\llbracket x \cdot y + 3 \rrbracket\sigma = 4 \cdot (-2) + 3 = -5$. The test $x \cdot y < 0 \wedge \neg(y = 0)$ has the value true, since $-8 < 0$ and $-2 \ne 0$.

**Example P7.8.9.** Evaluating an expression has no side effect: $\llbracket x + 1 \rrbracket\sigma$ does not change $\sigma$. All the changes of a state come from the assignment.

Two states give the same value to an expression if they agree on the variables it reads. The next definition names those variables, and also the ones that a statement writes.

**Definition P7.8.10 (variables of an expression).** The set $\text{vars}(e)$ is the set of the variables that occur in $e$, defined by recursion: $\text{vars}(n) = \emptyset$, $\text{vars}(x) = \{x\}$, and $\text{vars}(e_1 \circ e_2) = \text{vars}(e_1) \cup \text{vars}(e_2)$. The same definition gives $\text{vars}(b)$. For a statement, $\text{change}(S)$ is the set of the variables that occur on the left of an assignment in $S$.

**Example P7.8.11.** $\text{vars}(x \cdot y + 3) = \{x, y\}$. For $P_{\text{sum}}$ the set $\text{change}(P_{\text{sum}}) = \{x, y\}$, and $\text{change}(\text{while true do skip}) = \emptyset$.

**Example P7.8.12.** For $S = (z := x + 1 ;\ \text{if } z < y \text{ then } w := 0 \text{ else skip})$, $\text{change}(S) = \{z, w\}$ and the variables that $S$ reads are $x, y, z$.

The first lemma says that the variables an expression contains decide its value.

**Theorem P7.8.13 (the value depends on the variables of the expression).** If $\sigma(x) = \tau(x)$ for each $x \in \text{vars}(e)$, then $\llbracket e \rrbracket\sigma = \llbracket e \rrbracket\tau$. The same holds for a test $b$.

*Proof.* Induction on the tree of $e$. For a numeral both values are $n$. For a variable $x$, $\text{vars}(x) = \{x\}$, so $\sigma(x) = \tau(x)$ is the hypothesis. For $e_1 \circ e_2$, the sets $\text{vars}(e_1)$ and $\text{vars}(e_2)$ are in $\text{vars}(e_1 \circ e_2)$, so the hypothesis holds for both parts, and by the induction hypothesis $\llbracket e_i \rrbracket\sigma = \llbracket e_i \rrbracket\tau$. The value of the whole is the same operation applied to the same two numbers. The cases of a test go the same way, since the logical operators act on values that agree. $\square$

**Example P7.8.14.** Take $\sigma = (x = 2, y = 5)$ and $\tau = (x = 2, y = 100)$. They agree on $x$, and $\llbracket x \cdot x + 1 \rrbracket\sigma = 5 = \llbracket x \cdot x + 1 \rrbracket\tau$, because the expression does not read $y$.

**Example P7.8.15.** The hypothesis cannot be dropped. For $x + y$ with the same $\sigma$ and $\tau$, the variable $y$ is in the set and the states differ there, and the values are $7$ and $102$.

The second lemma is needed for assignment. After $x := t$ the variable $x$ holds the value of $t$, so a later expression $e$ should be the same as $e$ with $t$ written in place of $x$. The definition first makes that rewriting precise.

**Definition P7.8.16 (substitution).** The expression $e[t/x]$ is $e$ with the expression $t$ written in place of each occurrence of the variable $x$. It is defined by recursion: $n[t/x] = n$, $x[t/x] = t$, $y[t/x] = y$ for $y \ne x$, and $(e_1 \circ e_2)[t/x] = e_1[t/x] \circ e_2[t/x]$.

**Example P7.8.17.** $(x \cdot x + y)[y + 1 / x] = (y + 1) \cdot (y + 1) + y$.

**Example P7.8.18.** $(z + 2)[y + 1 / x] = z + 2$, since $x$ does not occur.

The lemma says that evaluating $e[t/x]$ in $\sigma$ is evaluating $e$ in the state that $x := t$ would produce.

**Theorem P7.8.19 (the substitution lemma).** For all expressions $e$ and $t$, each variable $x$ and each state $\sigma$,
$$\llbracket e[t/x] \rrbracket\sigma = \llbracket e \rrbracket\bigl(\sigma[x \mapsto \llbracket t \rrbracket\sigma]\bigr).$$

*Proof.* Induction on $e$; the case with content is the variable $x$, where the update supplies the value of $t$. For a numeral $n$: both sides are $n$. For the variable $x$: the left side is $\llbracket t \rrbracket\sigma$, and the right side is $\sigma[x \mapsto \llbracket t \rrbracket\sigma](x) = \llbracket t \rrbracket\sigma$. For a variable $y \ne x$: the left side is $\sigma(y)$, and the right side is $\sigma[x \mapsto \dots](y) = \sigma(y)$. For $e_1 \circ e_2$: the left side is $\llbracket e_1[t/x] \rrbracket\sigma \circ \llbracket e_2[t/x] \rrbracket\sigma$, which by the induction hypothesis is $\llbracket e_1 \rrbracket\sigma' \circ \llbracket e_2 \rrbracket\sigma'$ with $\sigma' = \sigma[x \mapsto \llbracket t \rrbracket\sigma]$, and this is the right side. $\square$

**Example P7.8.20.** Take the expression and substitution of Example P7.8.17 and $\sigma = (x = 2, y = 3)$. Then $\llbracket y + 1 \rrbracket\sigma = 4$ and $\llbracket (y + 1) \cdot (y + 1) + y \rrbracket\sigma = 16 + 3 = 19$. On the other side, $\sigma[x \mapsto 4] = (x = 4, y = 3)$ and $\llbracket x \cdot x + y \rrbracket(x = 4, y = 3) = 16 + 3 = 19$.

**Example P7.8.21.** The lemma says that the assignment $x := t$ followed by a read of $e$ gives the same number as a read of $e[t/x]$ before the assignment. Chapter 9 uses this fact in the rule of assignment.

### Examples

**The values of the loop test.** For $P_{\text{sum}}$ the test $\neg(x = 0)$ has the value true in the state $(x = 2, y = 0)$ and false in $(x = 0, y = 3)$.

**A swap, step by step.** The statement $z := x ;\ x := y ;\ y := z$ exchanges the values of $x$ and $y$ and sets $z$ to the old $x$; From $(x = 1, y = 2, z = 0)$ the three assignments give $(x = 1, y = 2, z = 1)$, then $(x = 2, y = 2, z = 1)$ and then $(x = 2, y = 1, z = 1)$.

**A derived form.** The statement $\text{if } b \text{ then } S$ with no else part is a short way to write $\text{if } b \text{ then } S \text{ else skip}$, so the language needs no new rule for it.

### Exercises

Exercises 1 to 3 evaluate expressions and updates, 4, 5 and 12 prove facts about states and variables, and 6 and 7 work with substitution. Exercises 9 to 11 ask what can be written with the five statements and the few tests of the language.

1. [10] Give $\llbracket x \cdot x - y \rrbracket\sigma$ for $\sigma = (x = -3, y = 5)$.
2. [10] Give the value of $\neg(x < y) \wedge (y = 0)$ for $\sigma = (x = 2, y = 0)$.
3. [10] Let $\sigma(z) = 7$. Give the values $x, y, z$ of the state $\sigma[x \mapsto 2][y \mapsto 3][x \mapsto 4]$.
4. [M20] Prove that $\sigma[x \mapsto v][y \mapsto w] = \sigma[y \mapsto w][x \mapsto v]$ for $x \ne y$, and that $\sigma[x \mapsto v][x \mapsto w] = \sigma[x \mapsto w]$.
5. [M20] Prove by induction that the value of a test $b$ depends only on the variables of $b$.
6. [15] Compute $e[t/x]$ for $e = x \cdot y + x$ and $t = y - 1$, and check the substitution lemma for $\sigma = (x = 5, y = 4)$.
7. [M25] Prove that $\text{vars}(e[t/x]) \subseteq (\text{vars}(e) \setminus \{x\}) \cup \text{vars}(t)$.
8. [15] Give $\text{change}(S)$ and the set of the variables that $S$ reads for $S = (x := y + 1 ;\ \text{while } x < z \text{ do } y := y + x)$.
9. [20] Write the statement $\text{repeat } S \text{ until } b$ (run $S$, then test, stop when $b$ is true) with the five statements of the language.
10. [20] Write $\text{if } b_1 \vee b_2 \text{ then } S_1 \text{ else } S_2$, with $\vee$ not in the language of tests, using $\neg$ and $\wedge$ only.
11. [M20] The language has no test $e_1 \le e_2$. Show that $\neg(e_2 < e_1)$ has the same value, in each state, as $e_1 \le e_2$ would have.
12. [M25] Prove that $\sigma[x \mapsto v]$ and $\sigma$ agree on every variable but $x$, and use the theorem on the variables of an expression to show that $\llbracket e \rrbracket\sigma[x \mapsto v] = \llbracket e \rrbracket\sigma$ if $x \notin \text{vars}(e)$.

### Lean

Chapter 11 gives the language in Lean: expressions, tests and statements are inductive types, and the value of an expression and of a test are recursive functions on them. Substitution and the substitution lemma are not stated there. With a function for $e[t/x]$ the lemma is an induction on the expression with one case for each constructor, as in the proof above.

### Notes and history

The while language is a standard core language of the theory of programs; its syntax comes from flow charts and structured programming. A state as a function from names to values, with the update $\sigma[x \mapsto v]$, belongs to the same tradition. The substitution lemma underlies the assignment axiom that Hoare gave in 1969.
