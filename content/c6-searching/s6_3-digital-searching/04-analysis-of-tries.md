---
title: Analysis of tries
follows: "6.3"
nodes: ["6.3-def-random-trie", "6.3-thm-radix-exchange", "6.3-thm-trie-exact", "6.3-thm-trie-asymptotic", "6.3-alg-radix-exchange", "6.3-alg-trie-exact"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Analysis of tries

### Overview

How many nodes does a trie of $N$ random keys have, and how many digits does a search read? This part answers both questions. First it shows that the nodes of a binary trie are the partitioning stages of radix exchange sort, so that the analysis of the trie is also the analysis of that sort. Then it solves the recurrences in two separate steps. The generating function step turns each recurrence into an exact alternating sum. The asymptotic step turns the sum into a contour integral and reads the answer from its residues. Each result has a table of exact values next to it.

### The ideas

**The model.** The $N$ keys have independent digits, each digit uniform over $\{0,\ldots,M-1\}$, and the digit strings are long enough that the keys are distinct. Then the number of keys that go to a given subtree of the root is a binomial variable with the parameters $N$ and $1/M$, and the subtree is again a random trie of that many keys.

**Three costs.** $A_N$ is the mean number of internal nodes. $C_N$ is the mean total number of digit inspections of the $N$ successful searches, so $C_N/N$ is the mean cost of a successful search. $U_N$ is the mean number of digits read by a failing search for a random argument, for $M=2$. All three are $0$ for $N\le1$.

**The generating function step.** Multiply a recurrence of the form $x_N=t_N+\sum_k(\ldots)x_k$ by $e^{-z}z^N/N!$ and add. The sum over $N$ turns the binomial coefficients into a functional equation $\tilde x(z)=\tau(z)+M\tilde x(z/M)$ for the function $\tilde x(z)=e^{-z}\sum x_Nz^N/N!$. This equation is solved by a series in $z/M^j$, and a coefficient extraction gives $x_N$ as a finite alternating sum.

**The asymptotic step.** An alternating sum $\sum(-1)^n\binom Nn f(n)$ is a contour integral of $f(s)$ times a beta function. Moving the contour to the right replaces the integral by residues. The residue at $s=1$ gives the main term. The poles at the points $1+2\pi ik/\ln M$ give a series of tiny oscillating terms.

### Definitions, results and proofs

**Definition C6.6.3.15 (random trie).** A random $M$-ary trie of $N$ keys is the trie of $N$ keys whose digits are independent and uniform over $\{0,\ldots,M-1\}$; $A_N$ is the mean number of its internal nodes, $C_N$ is the mean of the sum over its keys of the number of digits read to find the key, and, for $M=2$, $U_N$ is the mean number of digits read by a search for a further random key that is not in the trie.

Node: 6.3-def-random-trie · Lean: not yet stated

*Explanation.* By the lemma of the first file, $C_N$ is the sum over the internal nodes of the number of keys below the node. A trie with $0$ or $1$ key has no internal node, so $A_0=A_1=C_0=C_1=U_0=U_1=0$. For a failing search the digit read at the last internal node is the last digit read, and the empty cell or the single leaf that follows costs no further digit.

*Example.* For $N=2$ and $M=2$ the first digits of the two keys differ with probability $\frac12$. Then the trie has one internal node. If they agree, the trie has a node and its subtree is again a random trie of $2$ keys. So $A_2=1+\frac12A_2$ and $A_2=2$. Each key is read at every node, so $C_2=2A_2=4$.

*Example.* For $N=2$ and $M=4$ the first digits agree with probability $\frac14$, so $A_2=1+\frac14A_2$ and $A_2=\frac43$. By the recurrence below, $A_2=1+M^{-1}A_2$ is the same equation.

**Theorem C6.6.3.16 (trie and radix exchange).** For a set $S$ of $N$ distinct bit strings, the subfiles with at least two records that radix exchange sort partitions correspond one to one to the internal nodes of the binary trie of $S$, a subfile of $m$ records to a node with $m$ keys below it, so that the number of partitioning stages is the number of internal nodes and the number of bit inspections, when each stage inspects one bit of each record of its subfile, is the sum over the keys of the digits read by the trie search for the key.

Node: 6.3-thm-radix-exchange · Lean: not yet stated

*Explanation.* The sorting method looks at the first bit and splits the file into the records with $0$ and those with $1$, then does the same with each part on the next bit, and stops on a part with fewer than two records. The theorem says that this recursion is the shape of the trie. So $A_N$ and $C_N$ computed below are, for random keys, the mean number of partitioning stages and the mean number of bit inspections of radix exchange.

*Proof plan.* Both objects are defined by the same recursion on the level and on the set. Induction on the size of the set gives the bijection, and a count of the stages that a key takes part in gives the inspections.

*Example.* Run radix exchange on the six keys of the first file, $10110100$, $00101110$, $10010011$, $01100101$, $10111001$, $00101001$. The stages, with the prefix of the subfile and its size, are $\varepsilon:6$, $0:3$, $00:2$, $001:2$, $0010:2$, $00101:2$, $1:3$, $10:3$, $101:2$, $1011:2$. These are $10$ stages, the $10$ internal nodes of the trie. The sizes add to $27$, the number of digit inspections of the trie for the six keys.

*Example.* For $\{000,001,011,110\}$ the stages are $\varepsilon:4$, $0:3$, $00:2$. There are $3$ stages, $3$ internal nodes, and $4+3+2=9$ inspections, as in the first file.

*Proof.* Radix exchange sort of a set $S$ at the level $l$, where all records of $S$ agree in the first $l$ bits, does nothing if $|S|\le1$. Otherwise it is one stage on the bit $l+1$ with $|S|$ inspections, and it applies the sort at the level $l+1$ to $S_0$ and to $S_1$, the records with the bit $l+1$ equal to $0$ and to $1$. The trie $T(S,l)$ of the definition is empty or a leaf if $|S|\le1$, and otherwise it is an internal node with the subtrees $T(S_0,l+1)$ and $T(S_1,l+1)$. The two recursions have the same shape. By induction on $|S|$, the stages of the sort are the internal nodes of the trie, each with the same set of records. Each internal node of $T(S,l)$ contributes $|S|$ to the sum of the sizes, so the sum of the sizes is the sum over the keys of the number of internal nodes above each key. By the lemma of the first file this number is the number of digits read in the search for the key. $\square$

**Theorem C6.6.3.17 (exact values for tries).** For $N\ge0$ the means of a random $M$-ary trie are $A_N=\sum_{n\ge2}(-1)^n\binom Nn\frac{n-1}{1-M^{1-n}}$ and $C_N=\sum_{n\ge2}(-1)^n\binom Nn\frac{n}{1-M^{1-n}}$, and for $M=2$ also $U_N=\sum_{n\ge2}(-1)^n\binom Nn\frac{n-1}{1-2^{-n}}$.

Node: 6.3-thm-trie-exact · Lean: not yet stated

*Explanation.* These are the exact values, as fractions, for each $N$. The denominators $1-M^{1-n}$ are the reason why the answers have the factor $1/\ln M$ later.

*Proof plan.* (1) Write the recurrences. (2) Move to the Poisson functions $\tilde a$, $\tilde c$, $\tilde u$, which satisfy a functional equation with one unknown. (3) Solve it by a series. (4) Expand in powers of $z$ and read the coefficients back.

*Example.* For $M=2$ and $N=2$ the sum has one term, $n=2$, and it is $\binom22\frac{1}{1-\frac12}=2$ for $A_2$, $\frac{2}{1/2}=4$ for $C_2$ and $\frac1{1-\frac14}=\frac43$ for $U_2$. These are the values found directly in the examples above and below.

*Example.* For $M=2$ and $N=3$ the terms are $n=2$ and $n=3$. For $A_3$: $\binom32\frac1{1/2}-\binom33\frac{2}{3/4}=6-\frac83=\frac{10}3$. For $C_3$: $\frac{3\cdot2}{1/2}-\frac{3}{3/4}=12-4=8$. For $U_3$: $3\cdot\frac1{3/4}-\frac{2}{7/8}=4-\frac{16}7=\frac{12}7$. These agree with the table below.

*Proof.* Step 1, the recurrences. The first digit sends each key to one of $M$ subtrees, and the number of keys in a given subtree is $k$ with the probability $\binom Nk(M-1)^{N-k}M^{-N}$. Each of the $M$ subtrees is a random trie of $k$ keys, and the trie has one more internal node, the root, if $N\ge2$. So $A_N=[N\ge2]+M\sum_k\binom Nk(M-1)^{N-k}M^{-N}A_k$. The same argument, with the $N$ keys that pass the root, gives $C_N=N[N\ge2]+M\sum_k\binom Nk(M-1)^{N-k}M^{-N}C_k$. For $M=2$ and a failing search, the first digit of the argument chooses a subtree, and its size is binomial with the parameters $N$ and $\frac12$, so $U_N=[N\ge2]+2^{-N}\sum_k\binom NkU_k$. These equations hold also for $N=0$ and $N=1$ because all the values vanish there.

Step 2, the Poisson functions. Let $\tilde a(z)=e^{-z}\sum_NA_Nz^N/N!$, and in the same way $\tilde c$ and $\tilde u$. The transform of $[N\ge2]$ is $g(z)=1-(1+z)e^{-z}$, and the transform of $N[N\ge2]$ is $h(z)=z(1-e^{-z})$. The transform of the sum is computed by writing $N=k+m$: $e^{-z}\sum_{k,m}\frac{A_k}{k!\,m!}\bigl(\tfrac zM\bigr)^k\bigl(\tfrac{(M-1)z}M\bigr)^m=e^{-z}e^{(M-1)z/M}\sum_kA_k\frac{(z/M)^k}{k!}=\tilde a(z/M)$. So $\tilde a(z)=g(z)+M\tilde a(z/M)$, $\tilde c(z)=h(z)+M\tilde c(z/M)$ and, for $M=2$, $\tilde u(z)=g(z)+\tilde u(z/2)$.

Step 3, the solution. Repeating the equation $j$ times gives $\tilde a(z)=\sum_{i<j}M^ig(z/M^i)+M^j\tilde a(z/M^j)$. Since $\tilde a(z)=O(z^2)$ near $0$, the last term is $O(M^{-j})$ and tends to $0$. So $\tilde a(z)=\sum_{i\ge0}M^ig(z/M^i)$, and likewise $\tilde c(z)=\sum_iM^ih(z/M^i)$ and $\tilde u(z)=\sum_ig(z/2^i)$.

Step 4, the coefficients. The expansion of $g$ is $g(z)=\sum_{n\ge2}(-1)^n\frac{n-1}{n!}z^n$, because $1-e^{-z}-ze^{-z}$ has the coefficient $(-1)^n\bigl(\frac1{(n-1)!}-\frac1{n!}\bigr)$. The expansion of $h$ is $h(z)=\sum_{n\ge2}(-1)^n\frac n{n!}z^n$. Then $\sum_iM^i(z/M^i)^n=z^n/(1-M^{1-n})$ gives $\tilde a(z)=\sum_{n\ge2}(-1)^n\frac{z^n}{n!}\frac{n-1}{1-M^{1-n}}$. Since $\sum_N\binom Nn z^N e^{-z}/N!=z^n/n!$, multiplying by $e^z$ gives $\sum_NA_N\frac{z^N}{N!}=\sum_N\frac{z^N}{N!}\sum_n\binom Nn(-1)^n\frac{n-1}{1-M^{1-n}}$, and the coefficients of $z^N/N!$ are the formula for $A_N$. The cases $C_N$ and $U_N$ are the same, with $n$ for $n-1$ and, for $U_N$, with $\sum_i2^{-in}=1/(1-2^{-n})$. $\square$

**Theorem C6.6.3.18 (asymptotic values for tries).** For $M\ge2$ and $N\to\infty$, with $L=\ln M$ and $\chi_k=2\pi ik/L$, the means are $A_N=N/L-1/(M-1)+N\delta_A(N)+\eta_A(N)$ with $\eta_A(N)=O(1)$, and $C_N=N\bigl(\log_MN+\gamma/L+\tfrac12\bigr)+N\delta_C(N)+O(1)$, and for $M=2$ also $U_N=\lg N+\frac{\gamma-1}{\ln2}+\frac12+\delta_U(N)+O(1/N)$, where each $\delta$ is a series over $k\ne0$ of terms of size $|\Gamma(\chi_k)|$ times a power of $|\chi_k|$, so a function of $\log_MN$ with period $1$ and tiny amplitude.

Node: 6.3-thm-trie-asymptotic · Lean: not yet stated

*Explanation.* A trie of $N$ keys has about $N/\ln M$ nodes, which is $1.4427N$ for bits, and the search for a key reads about $\log_MN+\gamma/L+\frac12$ digits. The constants of the three formulas are $\kappa=\gamma/\ln2+\frac12\approx1.33275$ for $C_N/N$ and $\lambda=\frac{\gamma-1}{\ln2}+\frac12\approx-0.10995$ for $U_N$. The functions $\delta$ are so small that a table of the sums shows only the main terms. Their size is computed below.

*Proof plan.* (1) The alternating sums of the previous theorem are the integral of a function $f(s)$ times a beta function around the integers $2,\ldots,N$. (2) Open the contour. The sum is then the sum of the residues at the other poles. (3) The poles are at $s=0$ and $s=1$ and at the points $1+\chi_k$ where $1-M^{1-s}$ vanishes. Compute the residues at $s=1$ and $s=0$, which give the main terms and the constants. (4) The poles with $k\ne0$ give the oscillating terms. The circle at infinity gives nothing, by a decay estimate shown in Step 2. The passage from the exact residue series to the asymptotic form uses $B(N+1,-s)=\Gamma(-s)N^{s}(1+O(1/N))$ at each fixed $s$. (5) This estimate is not uniform in $k$, so Step 5 splits the series at $|y|=N^{1/3}$: Stirling's formula handles the small $|y|$, and a product bound handles the large $|y|$.

*Example.* For $M=2$ and $N=1000$: $A_N=1441.7$ against $N/\ln2-1=1441.70$. The deviation $A_N-N/\ln2+1$ is about $1\cdot10^{-3}$, and the amplitude of $N\delta_A$ at this size is $1.6\cdot10^{-3}$.

*Example.* For $M=2$ and $N=1000$: $C_N/N=11.2978$ against $\lg N+\kappa=11.2985$. The difference $-7\cdot10^{-4}$ is the $O(1)$ term divided by $N$. The $O(1)$ term is $-\frac1{2\ln2}=-0.7213$, which comes from $\psi(N)=\ln N-\frac1{2N}+\cdots$ in step 3 below.

*Proof.* Step 1, the contour. Let $f$ be analytic in the half plane $\mathrm{Re}\,s>-\frac12$ except at poles, and let $B(N+1,-s)=N!\,\Gamma(-s)/\Gamma(N+1-s)$. Since $\Gamma(-s)/\Gamma(N+1-s)=1/\bigl((-s)(1-s)\cdots(N-s)\bigr)$, the function $B(N+1,-s)$ has simple poles at $s=0,1,\ldots,N$ and no other poles, and the residue at $s=n$ is $-(-1)^n\binom Nn$. So $\mathrm{Res}_{s=n}\,f(s)B(N+1,-s)=-(-1)^n\binom Nnf(n)$ if $f$ is analytic at $n$. The sum $S=\sum_{n=2}^N(-1)^n\binom Nnf(n)$ is the negative of the sum of the residues at $n=2,\ldots,N$.

Step 2, the residue theorem. The integrand has the decay $|s|^{-N-1}$ on a large circle, because $\Gamma(-s)/\Gamma(N+1-s)$ decays like $|s|^{-N-1}$ and $f$ grows at most like $|s|$ on the circles that avoid the poles. For $N\ge2$ the integral on the circle tends to $0$, so the sum of all the residues in the plane is $0$. Hence $S$ is the sum of the residues of $fB$ at the points $0$, $1$ and at the poles of $f$.

Step 3, the main terms. For $A_N$ take $f(s)=\frac{s-1}{1-M^{1-s}}$. It is analytic at $s=0$ and at $s=1$, with $f(0)=\frac1{M-1}$ and $f(1)=\frac1L$. The residue of $fB$ at $s=0$ is $-f(0)=-\frac1{M-1}$, and at $s=1$ it is $+Nf(1)=\frac NL$. These give $A_N=\frac NL-\frac1{M-1}+\cdots$. For $C_N$ take $f(s)=\frac s{1-M^{1-s}}$. Now $f(0)=0$ and $f$ has a simple pole at $s=1$, so $fB$ has a double pole there. Put $s=1+\varepsilon$. Then $f=\frac1{L\varepsilon}+\bigl(\frac1L+\frac12\bigr)+O(\varepsilon)$, because $1-M^{-\varepsilon}=L\varepsilon\bigl(1-\frac{L\varepsilon}2+\cdots\bigr)$. Also $\Gamma(-1-\varepsilon)=\frac1\varepsilon\bigl(1+(\gamma-1)\varepsilon+\cdots\bigr)$ and $N!/\Gamma(N-\varepsilon)=N\bigl(1+\varepsilon\ln N+\cdots\bigr)$, so $B=\frac N\varepsilon\bigl(1+(\ln N+\gamma-1)\varepsilon+\cdots\bigr)$. Here $N!/\Gamma(N-\varepsilon)=N\bigl(1+\varepsilon\psi(N)+\cdots\bigr)$ with $\psi(N)=\ln N-\frac1{2N}+\cdots$, so that $\ln N$ may stand for $\psi(N)$ up to $O(1/N)$. The coefficient of $\varepsilon^{-1}$ in $fB$ is $N\bigl[\frac{\psi(N)+\gamma-1}L+\frac1L+\frac12\bigr]=N\bigl[\log_MN+\frac\gamma L+\frac12\bigr]-\frac1{2L}+O(1/N)$. For $U_N$ take $f(s)=\frac{s-1}{1-2^{-s}}$. Here $f(1)=0$ and $f$ has a simple pole at $s=0$, so $fB$ has a double pole at $s=0$. Put $s=\varepsilon$. Then $f=-\frac1{\varepsilon\ln2}+\bigl(\frac1{\ln2}-\frac12\bigr)+\cdots$, and $B=-\frac1\varepsilon\bigl(1+(\gamma+\ln N)\varepsilon+\cdots\bigr)$. The coefficient of $\varepsilon^{-1}$ is $\frac{\gamma+\ln N}{\ln2}-\frac1{\ln2}+\frac12=\lg N+\frac{\gamma-1}{\ln2}+\frac12$.

Step 4, the other poles. The function $1-M^{1-s}$ has its other zeros at $s=1+\chi_k$ with $k\ne0$, and $1-2^{-s}$ at $s=\chi_k$ for $M=2$. At such a point $f$ has a simple pole and $fB$ has a simple pole with the residue $\frac{\chi_k}L\,B(N+1,-1-\chi_k)$ for $A_N$, and $B(N+1,-s)=\Gamma(-s)N^{s}\bigl(1+O(1/N)\bigr)$ for fixed $s$. The term for $A_N$ is therefore $N\cdot\frac{\chi_k}L\Gamma(-1-\chi_k)N^{\chi_k}$, a number of absolute value $N\frac{y}{L\sqrt{1+y^2}}|\Gamma(iy)|$ with $y=2\pi k/L$, times a unit complex number that turns once as $\log_MN$ grows by $1$.

Step 5, uniformity in $k$. Write $s=1+iy$ with $y=2\pi k/L$, and compare the exact term $\frac{iy}L B(N+1,-1-iy)$ with the term $\frac{iy}L\Gamma(-1-iy)N^{1+iy}$ of $N\delta_A(N)$. For $|y|\le N^{1/3}$, Stirling's formula gives $\ln\Gamma(N+1)-\ln\Gamma(N-iy)=(1+iy)\ln N+O\bigl((1+y^2)/N\bigr)$ uniformly, so the two terms differ by $O\bigl(N\,|y|(1+y^2)|\Gamma(-1-iy)|/N\bigr)$. Since $|\Gamma(-1-iy)|$ decays like $e^{-\pi|y|/2}$, the sum of these differences over $k$ is $O(1)$. For $|y|>N^{1/3}$, bound the two terms one at a time. The product $\Gamma(N-iy)=\Gamma(-1-iy)\prod_{j=-1}^{N-1}(j-iy)$ gives $\bigl|\frac{iy}LB(N+1,-1-iy)\bigr|=\frac{N}{L\sqrt{1+y^2}}\prod_{j=1}^{N-1}\frac j{\sqrt{j^2+y^2}}$. Each factor is at most $1$, and at most $2^{-1/2}$ when $j\le|y|$, so the term is at most $\frac N{L|y|}2^{-\min(\lfloor|y|\rfloor,N-1)/2}$. For $|y|\ge N$ use $j/\sqrt{j^2+y^2}\le j/|y|$ instead, which gives the bound $N!/(L|y|^N)$, summable over $k$ for $N\ge2$. The sum over $|y|>N^{1/3}$ is then $O\bigl(N2^{-N^{1/3}/2}\bigr)+O\bigl(N!\,N^{1-N}\bigr)$, which tends to $0$. The terms of $N\delta_A$ with $|y|>N^{1/3}$ are $O\bigl(N|y|^{-1/2}e^{-\pi|y|/2}\bigr)$ and their sum also tends to $0$. So the exact residue series and $N\delta_A(N)$ differ by $\eta_A(N)=O(1)$. The same argument, with $B(N+1,-1-\chi_k)$ and $B(N+1,-\chi_k)$, gives the $O(1)$ for $C_N$ and the $O(1/N)$ for $U_N$, where the factor $N$ is absent. $\square$

The size of the oscillation is found from $|\Gamma(iy)|^2=\pi/(y\sinh\pi y)$. For $M=2$ the first pair of poles has $y=2\pi/\ln2=9.0647$, and $|\Gamma(iy)|=5.452\cdot10^{-7}$. The pair $k=\pm1$ gives the amplitudes $1.56\cdot10^{-6}$ for $A_N/N$, $1.57\cdot10^{-6}$ for $C_N/N$ and $1.43\cdot10^{-5}$ for $U_N$. The pairs with $|k|\ge2$ are smaller by a factor of about $e^{-\pi y/2}$ or more: the pair $k=\pm2$ is $4.7\cdot10^{-7}$ times the pair $k=\pm1$. So $|\delta_A(N)|\le1.564\cdot10^{-6}$ and $|\delta_C(N)|\le1.574\cdot10^{-6}$, and both bounds are reached to three digits near $N=2^{30}$. The values are computed from the formulas and checked against the recurrences, for example $A_N-N/\ln2+1$ is $-3.5\cdot10^{-4}$, $-2.3\cdot10^{-4}$, $1.1\cdot10^{-3}$, $-4.6\cdot10^{-3}$ for $N=10,100,1000,3000$, while $N\cdot1.56\cdot10^{-6}$ is $4.7\cdot10^{-3}$ at $N=3000$. For $N=10$ and $100$ the relative error of the beta function, of order $y^2/N$ with $y^2\approx82$, is larger than the oscillation. The exact residue series agrees with the deviation to all the digits shown, and $\eta_A(N)$ is $-3.5\cdot10^{-4}$ at $N=10$, stays below $8\cdot10^{-5}$ in absolute value for $N\ge100$, and for large $N$ oscillates with the amplitude $6.5\cdot10^{-5}$, close to $\frac{y^2}2$ times the amplitude of $\delta_A$. For $M=4$ and $M=16$ the oscillation is far larger, because $y=2\pi/\ln M$ is smaller: the ratio $A_N/N$ for $M=16$ is $0.3198$, $0.3311$, $0.3597$ at $N=10,100,1000$, against $1/\ln16=0.3607$ and a correction of $-\frac1{15N}$.

**The exact values and the main terms, $M=2$.** The columns are $\kappa=\gamma/\ln2+\frac12\approx1.33275$ and $\lambda=\frac{\gamma-1}{\ln2}+\frac12\approx-0.10995$. The values are computed from the recurrences with exact fractions. The fractions that have a denominator up to $1000$ are shown exactly.

| $N$ | $A_N$ | $N/\ln2$ | $C_N/N$ | $\lg N+\kappa$ | $U_N$ | $\lg N+\lambda$ |
|---|---|---|---|---|---|---|
| 2 | 2 | 2.8854 | 2.0000 | 2.3327 | 1.3333 | 0.8901 |
| 3 | 10/3 | 4.3281 | 2.6667 | 2.9177 | 1.7143 | 1.4750 |
| 4 | 100/21 | 5.7708 | 3.1429 | 3.3327 | 2.0571 | 1.8901 |
| 5 | 652/105 | 7.2135 | 3.5048 | 3.6547 | 2.3472 | 2.2120 |
| 6 | 7.6565 | 8.6562 | 3.7942 | 3.9177 | 2.5909 | 2.4750 |
| 7 | 9.1005 | 10.0989 | 4.0348 | 4.1401 | 2.7986 | 2.6974 |
| 8 | 10.5427 | 11.5416 | 4.2408 | 4.3327 | 2.9792 | 2.8901 |
| 9 | 11.9845 | 12.9843 | 4.4211 | 4.5027 | 3.1392 | 3.0600 |
| 10 | 13.4266 | 14.4270 | 4.5813 | 4.6547 | 3.2831 | 3.2120 |
| 11 | 14.8691 | 15.8696 | 4.7256 | 4.7922 | 3.4139 | 3.3495 |
| 12 | 16.3119 | 17.3123 | 4.8567 | 4.9177 | 3.5340 | 3.4750 |
| 16 | 22.0834 | 23.0831 | 5.2872 | 5.3327 | 3.9347 | 3.8901 |
| 20 | 27.8539 | 28.8539 | 5.6183 | 5.6547 | 4.2478 | 4.2120 |
| 25 | 35.0672 | 36.0674 | 5.9475 | 5.9766 | 4.5625 | 4.5339 |
| 30 | 42.2809 | 43.2809 | 6.2155 | 6.2396 | 4.8208 | 4.7969 |

For large $N$ the table is computed by the recurrences in floating point.

| $N$ | $A_N/N$ | $1/\ln2$ | $C_N/N$ | $\lg N+\kappa$ | $U_N$ | $\lg N+\lambda$ |
|---|---|---|---|---|---|---|
| 100 | 1.43269 | 1.44270 | 7.9694 | 7.9766 | 6.5411 | 6.5339 |
| 1000 | 1.44170 | 1.44270 | 11.2978 | 11.2985 | 9.8565 | 9.8558 |
| 3000 | 1.44236 | 1.44270 | 12.8833 | 12.8835 | 11.4410 | 11.4408 |

For $M=4$ the ratio $A_N/N$ is $0.69157$, $0.71688$, $0.72079$ at $N=10,100,1000$, against $1/\ln4=0.72135$.

### Algorithms and programs

**Algorithm C6.6.3.19 (radix exchange).** Input: an array $R[lo..hi]$ of records whose keys agree in their first $l$ bits. Output: the array sorted by the bits $l+1,l+2,\ldots$.

Node: 6.3-alg-radix-exchange · Lean: not yet stated

*The idea.* Move the records with the bit $l+1$ equal to $0$ to the left and those with $1$ to the right by two pointers, then sort both parts on the next bit.

*The steps.*

```text
function radix_exchange(R, lo, hi, l):
    if hi - lo < 1:  return                     // fewer than two records
    i <- lo;  j <- hi
    while i <= j:
        while i <= j and bit(R[i], l+1) = 0:  i <- i + 1
        while i <= j and bit(R[j], l+1) = 1:  j <- j - 1
        if i < j:
            swap R[i], R[j];  i <- i + 1;  j <- j - 1
    radix_exchange(R, lo, j, l+1)
    radix_exchange(R, i,  hi, l+1)
```

*Invariant.* At the head of the outer loop, the records $R[lo..i-1]$ have the bit $l+1$ equal to $0$ and the records $R[j+1..hi]$ have it equal to $1$. At the exit $i>j$, and the two zones cover the whole array, so $i=j+1$. The two calls then act on the zero part and on the one part.

*Termination.* The pointers move towards each other, and the parts are smaller than the file when both bits occur. If all the bits are equal the call is on the whole file at the next level. Since the keys are distinct, the level grows at most to their length.

*A worked run.* Take the records $000,001,011,110$ at the level $0$. The bits $l+1$ are $0,0,0,1$. The pointer $i$ moves to position $3$ and $j$ moves from $3$ to $2$, so the pointers cross with no swap. The parts are $[0..2]$ and $[3..3]$. On $[0..2]$ at the level $1$ the bits are $0,0,1$, so $i$ stops at $2$ and $j$ moves to $1$. The parts are $[0..1]$ and $[2..2]$. On $[0..1]$ at the level $2$ the bits are $0,1$, so $i=1$, $j=0$. The parts are single records. There were three stages with sizes $4,3,2$, as in the example of the theorem.

*Cost.* Each stage inspects each record of its subfile once, plus at most one extra inspection where the pointers meet. By the theorem the mean total is $C_N\approx N\lg N+1.33N$, and the number of stages is $A_N\approx N/\ln2$.

**Algorithm C6.6.3.20 (exact means from the recurrence).** Input: $M$ and $N_{\max}$. Output: $A_N$ for $N\le N_{\max}$ as fractions.

Node: 6.3-alg-trie-exact · Lean: not yet stated

*The idea.* The recurrence contains $A_N$ on both sides, with the weight $M^{1-N}$. Move it to the left.

*The steps.*

```text
A[0] <- 0;  A[1] <- 0
for N <- 2 to Nmax:
    s <- sum over k = 0..N-1 of  binom(N,k) * (M-1)^(N-k) * A[k]
    A[N] <- (1 + s / M^(N-1)) / (1 - 1 / M^(N-1))
```

*Invariant.* After the pass for $N$, $A[0..N]$ are the exact means for $0,\ldots,N$ keys. The values for $C_N$ and $U_N$ are made in the same way, with $N$ in place of $1$ in the first case.

*A worked run.* For $M=2$ and $N=2$: $s=\binom20\cdot1\cdot0+\binom21\cdot1\cdot0=0$, so $A_2=\frac{1}{1-\frac12}=2$. For $N=3$: $s=\binom32\cdot1\cdot A_2=6$ and the other terms vanish, so $A_3=\frac{1+6/4}{1-1/4}=\frac{5/2}{3/4}=\frac{10}3$. For $N=4$: $s=\binom42A_2+\binom43A_3=12+\frac{40}3=\frac{76}3$, so $A_4=\frac{1+\frac{76}{24}}{1-\frac18}=\frac{100}{24}\cdot\frac87=\frac{100}{21}$. These are the entries of the table.

*Cost.* The pass for $N$ uses $N$ terms, so the table up to $N_{\max}$ costs $O(N_{\max}^2)$ multiplications of numbers with growing denominators. The exact value is the alternating sum of the theorem, which has big terms that cancel, so the recurrence is the safe way to compute a value.

### The exercises

The table of the $45$ exercises of Section 6.3 is in the sixth file.

### Lean

The file `TAOCP/V3/S6_3.lean` of tamnd/taocp-lean at main (commit 978c0ec) leaves out the mean costs of the section. The recurrences and the theorems of this part are not stated in Lean yet.

### Notes and history

The link between the trie and radix exchange sort is used in the analysis of the sorting method of 5.2.2. The method of this part, a Poisson transform for the exact formula and a Mellin or contour integral for the asymptotic form, is the method of P5. The oscillating terms with a period of $1$ in $\log_MN$ are typical of all the recurrences that split a file in a fixed ratio. The text of the section says that the two oscillating functions of the binary trie are always less than $10^{-6}$ in absolute value. This is too small: the pair $k=\pm1$ alone has the amplitude $1.573\cdot10^{-6}$ for the cost of a search and $1.564\cdot10^{-6}$ for the number of nodes, so the right bound is $1.6\cdot10^{-6}$. The smaller bound $1.73\cdot10^{-7}$ of the analysis of radix exchange in 5.2.2 is for a function with the factor $\Gamma(-1-\chi_k)$ and no factor $\chi_k$, so it does not transfer.
