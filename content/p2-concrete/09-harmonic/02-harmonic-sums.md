---
title: Harmonic sums
sources: [GKP94, Knu97]
reads_with: [GKP94:6.3]
requires: [P1, P2.3, P2.6, P2.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Harmonic sums

### Statement

A sum with $H_k$ in the summand looks hopeless, because $H_k$ has no closed form. Two ideas get around that. Summation by parts (Section 3.2) lets the difference fall on $H_k$, where it is harmless: $\Delta H_k = \frac{1}{k+1}$ often cancels against a factor of the other part. This handles polynomial and binomial weights. A recurrence in $n$ for the whole sum handles weights $\binom nk x^k$. Section 3.2 proved the first two theorems below as examples; they are restated with short proofs, because TAOCP uses them in this form.

**Theorem P2.9.13 (the sum of the harmonic numbers, TAOCP eq. 1.2.7(8)).** For every integer $n \ge 0$,
$$\sum_{k=1}^{n} H_k = (n+1)H_n - n.$$

Lean: not stated.

*Proof.* Write the sum as $\sum_{0 \le k < n+1} H_k$ and use summation by parts, $\sum_{0 \le k < N} u(k)\Delta v(k) = u(N)v(N) - u(0)v(0) - \sum_{0 \le k < N} v(k+1)\Delta u(k)$. Take $u(k) = H_k$ and $v(k) = k$, so $\Delta v = 1$ and $\Delta u(k) = H_{k+1} - H_k = \frac{1}{k+1}$. With $N = n+1$ the formula gives
$$\sum_{0 \le k < n+1} H_k = (n+1)H_{n+1} - \sum_{0 \le k < n+1} (k+1)\cdot\frac{1}{k+1} = (n+1)H_{n+1} - (n+1).$$
Since $H_{n+1} = H_n + \frac{1}{n+1}$, the right side is $(n+1)H_n + 1 - (n+1) = (n+1)H_n - n$. $\square$

**Example P2.9.14.** For $n = 4$ the sum is $1 + \frac32 + \frac{11}{6} + \frac{25}{12} = \frac{12 + 18 + 22 + 25}{12} = \frac{77}{12}$, and the formula gives $5 \cdot \frac{25}{12} - 4 = \frac{125 - 48}{12} = \frac{77}{12}$. For $n = 6$ the formula gives $7 \cdot \frac{49}{20} - 6 = \frac{223}{20}$.

With a binomial weight the cancellation is the absorption identity of Chapter 6.

**Theorem P2.9.15 (binomial weights, TAOCP eq. 1.2.7(9)).** For all integers $m \ge 0$ and $n \ge 0$,
$$\sum_{0 \le k < n} \binom{k}{m} H_k = \binom{n}{m+1}\Bigl(H_n - \frac{1}{m+1}\Bigr).$$

Lean: not stated.

*Proof.* Take $u(k) = H_k$ and $v(k) = \binom{k}{m+1}$. Pascal's rule gives $\Delta v(k) = \binom{k+1}{m+1} - \binom{k}{m+1} = \binom{k}{m}$. Also $\Delta u(k) = \frac{1}{k+1}$ and $v(k+1) = \binom{k+1}{m+1}$. Summation by parts with $N = n$ gives
$$\sum_{0 \le k < n}\binom{k}{m}H_k = H_n\binom{n}{m+1} - H_0\binom{0}{m+1} - \sum_{0 \le k < n}\binom{k+1}{m+1}\frac{1}{k+1}.$$
Here $H_0 = 0$. The absorption identity $\frac{1}{k+1}\binom{k+1}{m+1} = \frac{1}{m+1}\binom{k}{m}$ turns the last sum into $\frac{1}{m+1}\sum_{0 \le k < n}\binom{k}{m} = \frac{1}{m+1}\binom{n}{m+1}$, by summation on the upper index (Section 6.3). $\square$

**Example P2.9.16.** For $m = 0$ the theorem reads $\sum_{0 \le k < n} H_k = n(H_n - 1)$, which is the first theorem with $n$ replaced by $n - 1$. For $m = 1$ and $n = 4$ it reads $H_1 + 2H_2 + 3H_3 = \binom42\bigl(\frac{25}{12} - \frac12\bigr) = 6 \cdot \frac{19}{12} = \frac{19}{2}$, and the left side is $1 + 3 + \frac{11}{2} = \frac{19}{2}$.

**Example P2.9.17.** The weight $k$ gives $\sum_{k=1}^n kH_k = \frac{n(n+1)}{2}H_n - \frac{n(n-1)}{4}$. For this, take $m = 1$ and $n + 1$ in place of $n$: $\sum_{0 \le k \le n} kH_k = \binom{n+1}{2}\bigl(H_{n+1} - \frac12\bigr)$, and put $H_{n+1} = H_n + \frac{1}{n+1}$. For $n = 4$ it gives $10 \cdot \frac{25}{12} - 3 = \frac{107}{6}$, and the direct sum is $1 + 3 + \frac{11}{2} + \frac{25}{3} = \frac{107}{6}$.

Even $H_n$ itself is a binomial sum, and the proof is a recurrence in $n$.

**Theorem P2.9.18 (the alternating sum for $H_n$).** For every integer $n \ge 1$,
$$H_n = \sum_{k=1}^{n}(-1)^{k+1}\frac{1}{k}\binom{n}{k}.$$

Lean: not stated.

*Proof.* Call the right side $T_n$; the idea is to show that $T_n = T_{n-1} + \frac1n$. For $n \ge 2$, Pascal's rule splits $\binom nk = \binom{n-1}{k} + \binom{n-1}{k-1}$, so $T_n = T_{n-1} + \sum_{k=1}^n(-1)^{k+1}\frac1k\binom{n-1}{k-1}$, where $T_{n-1}$ is the part with $\binom{n-1}{k}$ (the term $k = n$ vanishes). Absorption gives $\frac1k\binom{n-1}{k-1} = \frac1n\binom nk$. So the second sum is $\frac1n\sum_{k=1}^n(-1)^{k+1}\binom nk = \frac1n\bigl(1 - (1-1)^n\bigr) = \frac1n$, by the binomial theorem. Then $T_n = T_{n-1} + \frac1n$ with $T_1 = 1$, and $T_n = H_n$ by induction. $\square$

**Example P2.9.19.** For $n = 3$ the sum is $3 - \frac32 + \frac13 = \frac{11}{6} = H_3$. For $n = 4$ it is $4 - 3 + \frac43 - \frac14 = \frac{25}{12} = H_4$.

A weight $x^k$ extends the idea, with $x=-1$ as a separate case.

**Theorem P2.9.20 (the binomial transform of $H_k$, TAOCP eq. 1.2.7(10)).** Let $x$ be a number with $x \ne -1$. For every integer $n \ge 0$,
$$\sum_{k}\binom nk x^k H_k = (1+x)^n\Bigl(H_n - \sum_{k=1}^{n}\frac{1}{k(1+x)^k}\Bigr).$$
For $x = -1$ and $n \ge 1$, the value of the sum is $-\frac1n$.

Lean: not stated.

*Proof.* Pascal's rule splits the binomial and $H_k = H_{k-1} + \frac1k$ splits the summand, which gives a first-order recurrence. Let $S_n$ be the sum. For $n \ge 1$ use Pascal's rule on $\binom nk$:
$$S_n = \sum_k\binom{n-1}{k}x^kH_k + \sum_k\binom{n-1}{k-1}x^kH_k = S_{n-1} + \sum_k\binom{n-1}{k-1}x^k\Bigl(H_{k-1} + \frac1k\Bigr).$$
The part with $H_{k-1}$ is $x\sum_k\binom{n-1}{k-1}x^{k-1}H_{k-1} = xS_{n-1}$. The part with $\frac1k$ is, by absorption, $\frac1n\sum_{k\ge1}\binom nk x^k = \frac{(1+x)^n - 1}{n}$. So
$$S_n = (1+x)S_{n-1} + \frac{(1+x)^n - 1}{n}.$$
For $x = -1$ this gives $S_n = -\frac1n$ for $n \ge 1$. For $x \ne -1$ put $S_n = (1+x)^nT_n$. Then $T_n = T_{n-1} + \frac{1}{n}\bigl(1 - (1+x)^{-n}\bigr)$ and $T_0 = S_0 = 0$. Adding up gives $T_n = H_n - \sum_{k=1}^n\frac{(1+x)^{-k}}{k}$. $\square$

**Example P2.9.21.** For $x = 1$ and $n = 4$ the sum is $\sum_k\binom4kH_k = 4 + 9 + \frac{22}{3} + \frac{25}{12} = \frac{269}{12}$. The formula gives $16\bigl(\frac{25}{12} - \frac12 - \frac18 - \frac1{24} - \frac1{64}\bigr)$. Here $\frac12 + \frac18 + \frac1{24} + \frac1{64} = \frac{96 + 24 + 8 + 3}{192} = \frac{131}{192}$ and $\frac{25}{12} - \frac{131}{192} = \frac{400 - 131}{192} = \frac{269}{192}$, so $16 \cdot \frac{269}{192} = \frac{269}{12}$.

**Example P2.9.22.** For $x = -1$ and $n = 3$: $-3 \cdot 1 + 3 \cdot \frac32 - \frac{11}{6} = -3 + \frac92 - \frac{11}{6} = -\frac13$.

### Proof

Summation by parts moves the difference from $H_k$ to the other factor, where $\frac{1}{k+1}$ cancels against $k+1$. The recurrence in $n$ splits the binomial by Pascal's rule and the summand by $H_k = H_{k-1} + \frac1k$, and absorption collapses the rest.

### Examples

**Example P2.9.23.** To find $\sum_{k=1}^n k^2H_k$, write $k^2 = 2\binom k2 + k$. Then $\sum_{0 \le k < n}k^2H_k = 2\binom n3\bigl(H_n - \frac13\bigr) + \binom n2\bigl(H_n - \frac12\bigr)$. For $n = 3$ this is $2 \cdot \frac32 + 3 \cdot \frac43 = 7$, and the direct sum is $0 + 1 + 4 \cdot \frac32 = 7$.

**Example P2.9.24.** The values of $\sum_{k=1}^nH_k$ for $n = 1, \dots, 6$ are $1$, $\frac52$, $\frac{13}{3}$, $\frac{77}{12}$, $\frac{87}{10}$ and $\frac{223}{20}$. Each is $(n+1)H_n - n$.

### Exercises

Exercises 1 and 4 check the theorems on small cases, and exercise 7 is a short identity of the same kind. Exercises 2, 3 and 8 are summations by parts: choose which factor takes the difference. Exercise 6 reruns Theorem P2.9.20 with another $x$. Exercises 5 and 9 relate the alternating sum for $H_n$ to other sums, the second through binomial inversion (Section 7.2).

1. [10] Evaluate $\sum_{k=1}^{6}H_k$ with the first theorem and check it by adding.
2. [M15] Prove that $\sum_{k=1}^nkH_k = \frac{n(n+1)}{2}H_n - \frac{n(n-1)}{4}$.
3. [M20] Find a closed form of $\sum_{0 \le k < n}k^2H_k$ and check it for $n = 4$.
4. [10] Evaluate $\sum_k\binom 4kH_k$ with the theorem for $x = 1$.
5. [M22] Prove that $\sum_{k=1}^n(-1)^{k+1}\binom nk\frac{1}{k^2} = \sum_{k=1}^n\frac{H_k}{k}$.
6. [M15] Evaluate $\sum_k\binom nk(-2)^kH_k$ in terms of $H_n$ and a sum, and check it for $n = 3$.
7. [10] Prove that $\sum_{k=1}^n(H_n - H_{k-1}) = n$.
8. [M20] Prove that $\sum_{0 \le k < n}\frac{H_k}{(k+1)(k+2)} = \frac{n - H_n}{n+1}$ by summation by parts.
9. [M20] Use binomial inversion (Section 7.2) on the alternating sum for $H_n$ to prove that $\sum_k(-1)^k\binom nkH_k = -\frac1n$ for $n \ge 1$.

### Lean

Mathlib has the harmonic numbers and their step, but no lemma for the sums of this section. The first theorem is a short induction on $n$ in Lean; the binomial weights also need the absorption step relating $(k+1)\binom{k}{m}$ to $\binom{k+1}{m+1}$.

### Notes and history

The sum of the first $n$ harmonic numbers and its generalization to binomial weights are in GKP94 Section 6.3, where summation by parts is the method. TAOCP gives them in Section 1.2.7 as eqs. 1.2.7(8) and 1.2.7(9), and it proves eq. 1.2.7(10) by the same recurrence in $n$ as here, as a step to Theorem 1.2.7A. The alternating sum for $H_n$ is an old identity. Under binomial inversion it pairs with the identity $\sum_k(-1)^k\binom nkH_k = -\frac1n$, as Exercise 9 shows.
