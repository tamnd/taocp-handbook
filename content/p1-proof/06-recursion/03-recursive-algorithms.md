---
title: Recursive algorithms
sources: [Vel19, LLM18]
reads_with: [Vel19:6.3, LLM18:6.3, LLM18:7.2]
requires: [P1.4, P1.5, P1.6]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Recursive algorithms

### Statement

A *recursive procedure* is a procedure that calls itself on a smaller argument. Read this way it is a recursive definition of a function, with the calls as the steps, so the induction that proves it correct is the one that fits its recursion: weak induction for a call on $n - 1$, strong induction for a call on $\lfloor n/2 \rfloor$ or on a remainder, and structural induction for a call on a part of a list or a tree.

**Definition P1.6.26 (a proof of a recursive procedure).** To prove that a procedure $\mathrm{P}(x)$ returns a value with the property $Q(x)$ for every legal input $x$, prove two things. *Termination*: each chain of calls ends, which follows if the argument decreases in a well-ordered measure (a natural number) at each call. *Correctness*: by induction on the measure, assume that every call on a smaller argument returns a value with the property, and show that the value returned for $x$ has it.

**Example P1.6.27 (the power by squaring).** The procedure $\mathrm{pw}(x, n)$ for $n \ge 0$ is: if $n = 0$ return $1$; if $n$ is even let $y = \mathrm{pw}(x, n/2)$ and return $y \cdot y$; if $n$ is odd return $x \cdot \mathrm{pw}(x, n - 1)$. Claim: $\mathrm{pw}(x, n) = x^n$. The measure is $n$. Termination: the calls are on $n/2 < n$ and $n - 1 < n$ (for $n \ge 1$). Correctness by strong induction on $n$: for $n = 0$ the value is $1 = x^0$. For even $n \ge 2$ the hypothesis gives $y = x^{n/2}$ and $y \cdot y = x^n$. For odd $n$ the hypothesis gives $\mathrm{pw}(x, n - 1) = x^{n-1}$, and $x \cdot x^{n-1} = x^n$.

How much is saved is a count of multiplications, and the count has a neat form in the binary notation of $n$. Halving removes the last binary digit, one multiplication each time; a digit $1$ costs one more, for the odd step that turns it into $0$. The theorem makes this precise.

**Theorem P1.6.28 (the cost of the power).** For $n \ge 1$ the procedure $\mathrm{pw}(x, n)$ makes $\lfloor \log_2 n \rfloor + \nu(n)$ multiplications, where $\nu(n)$ is the number of $1$s in the binary form of $n$.

*Proof.* Let $M(n)$ be the number of multiplications. Then $M(0) = 0$, $M(n) = M(n/2) + 1$ for even $n \ge 2$ and $M(n) = M(n - 1) + 1$ for odd $n$. The proof is a strong induction that follows these three equations. For $n = 1$: $M(1) = M(0) + 1 = 1 = 0 + 1$. For even $n \ge 2$: $\lfloor \log_2 (n/2) \rfloor = \lfloor \log_2 n \rfloor - 1$ and $\nu(n/2) = \nu(n)$, so $M(n) = \lfloor \log_2 n \rfloor - 1 + \nu(n) + 1$. For odd $n \ge 3$: $\lfloor \log_2 (n - 1) \rfloor = \lfloor \log_2 n \rfloor$ and $\nu(n - 1) = \nu(n) - 1$, so $M(n) = \lfloor \log_2 n \rfloor + \nu(n) - 1 + 1$. $\square$

For $n = 1000 = 1111101000_2$ the count is $9 + 6 = 15$, against $999$ for the product of $1000$ factors. For $n = 100$ it is $6 + 3 = 9$.

**Example P1.6.29 (the towers of Hanoi).** There are three pegs and $n$ disks of different sizes on the first peg, the smaller above the larger. A move takes the top disk of one peg to another peg and never puts a disk on a smaller one. The task is to move all disks to the second peg. The procedure $\mathrm{H}(n, a, b, c)$ for $n \ge 0$ moves $n$ disks from peg $a$ to peg $b$ using peg $c$: if $n = 0$ do nothing; otherwise do $\mathrm{H}(n - 1, a, c, b)$, move one disk from $a$ to $b$, do $\mathrm{H}(n - 1, c, b, a)$.

The theorem has three claims: the procedure obeys the rules, it uses $2^n-1$ moves, and no procedure does better. The first two follow the recursion. The third needs a new idea, the observation that the largest disk cannot move until all the others have been got out of the way, and that they must then be moved again after it.

**Theorem P1.6.30 (Hanoi).** $\mathrm{H}(n, a, b, c)$ moves the $n$ top disks of $a$ to $b$ by $2^n - 1$ legal moves, and no solution has fewer moves.

*Proof.* The number of moves is $H(0) = 0$ and $H(n) = 2H(n - 1) + 1$, so $H(n) = 2^n - 1$ by induction ($H(k + 1) = 2(2^k - 1) + 1 = 2^{k+1} - 1$).

Correctness is by induction on $n$, for the $n$ top disks of $a$. The first call moves the $n - 1$ smaller ones to $c$; this is legal, since the largest disk lies still on $a$ beneath them and does not obstruct. The move of the largest disk is legal because $b$ has no smaller disk on top. The second call moves the $n - 1$ disks from $c$ onto the largest on $b$, and no disk is bigger than a disk that it is put on.

For minimality, let $m(n)$ be the least number of moves of any solution. The largest disk must move at least once. Just before its first move, the $n - 1$ other disks are all on the peg that is neither its source nor its target, so at least $m(n - 1)$ moves have been made before it (the smaller disks move as in a game with $n - 1$ disks). After its last move the largest disk is on the second peg and does not move again. At that time the other $n - 1$ disks are all on the peg that is neither the source nor the target of that move, and at least $m(n - 1)$ more moves are needed to put them on the second peg. The moves before the first move of the largest disk and those after its last move are different moves, and the largest disk moves at least once in between. So $m(n) \ge 2m(n - 1) + 1$, and $m(n) \ge 2^n - 1$ by induction. $\square$

**Example P1.6.31.** For $\mathrm{H}(3, a, b, c)$ the moves, written as (from, to), are $(a, b), (a, c), (b, c), (a, b), (c, a), (c, b), (a, b)$, and $7 = 2^3 - 1$: the first three moves clear the two small disks to $c$, the fourth moves the largest, and the last three bring the small disks back on top of it. For $n = 10$ the number is $1023$, and for $n = 64$ it is $18446744073709551615$.

**Example P1.6.32 (binary search).** A sorted array of $n$ keys is searched for a key $x$. The procedure compares $x$ with the middle key, and continues in the left half or the right half. Let $C(n)$ be the greatest number of comparisons for an array of $n$ keys. Then $C(0) = 0$ and $C(n) \le C(\lfloor n/2 \rfloor) + 1$ for $n \ge 1$ since each half has at most $\lfloor n/2 \rfloor$ keys. By strong induction $C(n) \le \lfloor \log_2 n \rfloor + 1$: if $2^m \le n < 2^{m+1}$, then $\lfloor n/2 \rfloor < 2^m$, so $C(\lfloor n/2 \rfloor) \le m$ (for $n \ge 2$, by the hypothesis) and $C(n) \le m + 1$. Searching for every key in arrays of $n = 1, 2, 3, 7, 8, 15, 100, 1000$ keys gives the worst cases $1, 2, 2, 3, 4, 4, 7, 10$, which are equal to the bound, so the bound is exact for these sizes.

### Proof

A recursion whose last act is the recursive call (*tail recursion*), or that can be arranged to be so by a new argument, an *accumulator*, turns into a loop. The loop is correct by a statement that holds before each pass, an *invariant* (Chapter 8).

**Example P1.6.33 (the power as a loop).** Let $r \gets 1$, $b \gets x$, $e \gets n$. While $e > 0$: if $e$ is odd, $r \gets r \cdot b$; then $b \gets b \cdot b$ and $e \gets \lfloor e/2 \rfloor$. The invariant is $r \cdot b^e = x^n$, which says that the part of the answer still to be computed is $b^e$ and the part already computed is $r$. At the start it is $1 \cdot x^n = x^n$. In a pass with $e$ even, $r b^e = r (b^2)^{e/2}$. In a pass with $e$ odd, $r b^e = (rb) (b^2)^{(e-1)/2}$ and $\lfloor e/2 \rfloor = (e - 1)/2$. When $e = 0$ the invariant is $r = x^n$. For $x = 3$ and $n = 10$ the values of $e$ are $10, 5, 2, 1, 0$, and $r$ becomes $3^2 = 9$ and then $9 \cdot 3^8 = 3^{10} = 59049$.

**Example P1.6.34 (Euclid's algorithm).** The procedure $\mathrm{E}(m, n)$: if $n = 0$ return $m$, else return $\mathrm{E}(n, m \bmod n)$ is tail recursive, and the loop is Algorithm 1.1E of TAOCP, with the invariant $\gcd(m, n) = \gcd(M, N)$.

The converse is not always so simple. A recursion such as Hanoi, with two calls, does not become a loop without a stack. The *depth* of the recursion, the length of the longest chain of calls, is the amount of memory used by the stack: it is $n$ for Hanoi and about $\log_2 n$ for binary search.

### Examples

**Example P1.6.35 (a procedure that is not correct).** Let $\mathrm{S}(n)$ be: if $n = 0$ return $0$, else return $n + \mathrm{S}(n - 2)$. For $n = 1$ the chain goes $1, -1, -3, \dots$ and never reaches $0$. The termination proof fails: the measure $n$ does not decrease to a well-ordered base, since $n - 2$ may be negative. For even $n$ the procedure is right and returns $n(n + 2)/4$.

**Example P1.6.36 (a count by recursion).** The number $c(n)$ of ways to climb $n$ steps by steps of $1$ or $2$ satisfies $c(0) = 1$, $c(1) = 1$ and $c(n) = c(n - 1) + c(n - 2)$, because the last step is a $1$ or a $2$, so $c(n) = F_{n+1}$. For $n = 10$ there are $89$ ways.

**Example P1.6.37 (merge of two lists).** The recursive merge of two sorted lists: $\mathrm{mg}(\mathrm{nil}, y) = y$, $\mathrm{mg}(x, \mathrm{nil}) = x$, and for $x = \mathrm{cons}(a, x')$, $y = \mathrm{cons}(b, y')$ it returns $\mathrm{cons}(a, \mathrm{mg}(x', y))$ if $a \le b$ and $\mathrm{cons}(b, \mathrm{mg}(x, y'))$ otherwise. The measure is $\mathrm{len}(x) + \mathrm{len}(y)$, which decreases by $1$ at each call, and neither length alone would do, since one call shortens $x$ and the next may shorten $y$. By induction on the measure the result is sorted and has the elements of both lists.

### Exercises

Exercises 1 and 2 are hand runs of the procedures. Exercises 3 to 8 prove costs and correctness, each by the induction that fits its recursion. Exercise 5 checks the invariant of the power loop, which Chapter 8 develops, Exercise 9 combines correctness with a bound on the calls of Euclid's algorithm, and Exercise 10 turns the lower bound for Hanoi into uniqueness.

1. [10] Trace $\mathrm{pw}(2, 10)$ by hand and count the multiplications.
2. [12] Write the moves of $\mathrm{H}(3, a, b, c)$ that move three disks from $a$ to $b$.
3. [14] Prove that $\mathrm{H}(n, a, b, c)$ makes $2^n - 1$ moves, and find the time for $n = 64$ at one move per second, in years (a computer is enough).
4. [14] Prove that the number of ways to climb $n$ steps with steps of $1$ or $2$ is $F_{n+1}$.
5. [15] Prove that the loop for the power has the invariant $r \cdot b^e = x^n$, and trace it for $x = 2$ and $n = 13$.
6. [M18] Prove that $\mathrm{pw}(x, n)$ makes $\lfloor \log_2 n \rfloor + \nu(n)$ multiplications and find $n \le 100$ for which it is greatest.
7. [M20] Prove that binary search on $n$ sorted keys needs at most $\lfloor \log_2 n \rfloor + 1$ comparisons.
8. [M22] Prove that the recursive merge of two sorted lists returns a sorted list with all elements of both.
9. [M24] Prove that the procedure $\mathrm{E}(m, n)$ of the text returns $\gcd(m, n)$ for $m, n \ge 0$, and that it makes at most $n + 1$ calls for $n \ge 1$. Count the calls for $(89, 55)$.
10. [M25] Prove that Hanoi has a unique shortest solution, by showing that in each shortest solution the largest disk moves exactly once.

### Lean

Lean accepts a recursive function when it can see that the argument gets smaller. For a measure that is not the structural one the author names the measure and, if Lean cannot find it, proves the decrease; the greatest common divisor of the library is defined in this way. That the power by squaring equals $x^n$ is proved by strong induction on $n$ with a split on the parity, as in the text.

### Notes and history

The towers of Hanoi are a puzzle of Lucas of 1883, and the story of the monks and the sixty-four disks goes with it. The method of binary search was described by Mauchly in 1946 and the first fully correct programs came later, a point that Knuth makes in Volume 3. The power by squaring is old, and TAOCP discusses it with its history in Section 4.6.3. The loop and the invariant are the subject of Chapter 8.
