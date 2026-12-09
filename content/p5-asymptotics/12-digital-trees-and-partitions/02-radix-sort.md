---
title: Radix exchange sorting and digital search trees
follows: "5.2.5"
sources: [Knu98, FlSe09, GrKn90, dBr81]
reads_with: [FlSe09:B.7, GrKn90:3, dBr81:6]
requires: [P3, P4.8, P5.4, P5.7, P5.8, P5.11]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Radix exchange sorting and digital search trees

### Statement

Radix exchange sorting looks at the keys one bit at a time, from the left. It splits the file into the keys that begin with $0$ and the keys that begin with $1$, by one scan with exchanges, and then sorts the two parts by their second bit, and so on, until a part holds at most one key. The recursion tree of this procedure is the trie of the keys, and the work is the number of bit inspections, which is the sum over the internal nodes of the trie of the number of keys below the node. So the previous section has already done the analysis, and what is left for this section is to see it as a recurrence, to solve the recurrence in general by the same transform, and to apply that solution to a tree in which the recurrence is not the one of the trie: the digital search tree.

**Definition P5.12.19 (bit inspections of radix exchange).** Let $K$ be a set of $n$ distinct keys. The procedure $\mathrm{RX}(K)$ does nothing when $n\le1$. Otherwise it inspects the first bit of each of the $n$ keys, which costs $n$, splits $K$ into $K_0$ and $K_1$ according to this bit, removes the first bit from the keys of each part, and applies $\mathrm{RX}$ to $K_0$ and to $K_1$. The number $B(K)$ of bit inspections is the sum of the costs of all the calls. For random keys let $B_n$ be its mean.

Node: none · Lean: not yet stated

**Example P5.12.20 (two keys).** For $K=\{0110\ldots,0101\ldots\}$ the first call inspects $2$ bits and puts both keys into $K_0$. The second call, on $110\ldots$ and $101\ldots$, inspects $2$ bits and puts both keys into one part. The third call has the keys $10\ldots$ and $01\ldots$ and inspects $2$ bits and splits them, and the two calls that follow have one key each and cost nothing. The total is $B(K)=2+2+2=6$: three calls with two keys each, one per internal node $\varepsilon$, $0$ and $01$ of the trie.

**Example P5.12.21 (three keys).** For $K=\{0001\ldots,0010\ldots,1\ldots\}$ the first call inspects $3$ bits and gives $K_0=\{001\ldots,010\ldots\}$ and $K_1=\{\ldots\}$ with one key. The next call inspects $2$ bits and keeps the two keys together, the one after it inspects $2$ bits and separates them. So $B(K)=3+2+2=7$, the sum over $\varepsilon$, $0$, $00$ of the numbers of keys $3$, $2$, $2$.

**Theorem P5.12.22 (the cost of radix exchange).** For every $n\ge0$, $B_n=nD_n$, where $D_n$ is the mean depth of Section 12.1. The numbers $B_n$ satisfy $B_0=B_1=0$ and
$$B_n=n+2^{1-n}\sum_{k=0}^n\binom nkB_k\qquad(n\ge2),$$
and
$$B_n=\sum_{k=2}^n(-1)^k\binom nk\frac{k}{1-2^{1-k}}.$$

Node: none · Lean: not yet stated

**Theorem P5.12.23 (a binary recurrence and its Poisson form).** Let $a_0=a_1=0$ and let $a_n$ ($n\ge2$) be numbers with $A(z)=\sum_na_nz^n/n!$ entire. Let $x_0=x_1=0$ and
$$x_n=a_n+2^{1-n}\sum_{k=0}^n\binom nkx_k\qquad(n\ge2).$$
Put $\tilde a(z)=e^{-z}A(z)$ and $\tilde a_k=k![z^k]\tilde a(z)=\sum_{j=2}^k(-1)^{k-j}\binom kja_j$. Then
$$x_n=\sum_{k=2}^n\binom nk\frac{\tilde a_k}{1-2^{1-k}},\qquad e^{-z}\sum_{n\ge0}x_n\frac{z^n}{n!}=\sum_{d\ge0}2^d\,\tilde a\Bigl(\frac z{2^d}\Bigr)\quad(z\in\mathbb C).$$

Node: none · Lean: not yet stated

The second formula is the Poisson form: if the number of keys is not $n$ but a Poisson variable with mean $z$, the mean cost is $\sum_nx_ne^{-z}z^n/n!$, and the theorem says that this is the harmonic sum over the levels of the tree. The first formula is the way back to a fixed $n$.

**Example P5.12.24 ($a_n=1$).** Here $A(z)=e^z-1-z$, $\tilde a(z)=1-(1+z)e^{-z}$, and $\tilde a_k=(-1)^k(k-1)$ for $k\ge2$. The first formula is the formula for $s_n$ of Section 12.1, and the second formula is $F(z)=\sum_d2^dg(z/2^d)$. The recurrence $x_n=1+2^{1-n}\sum_k\binom nkx_k$ is the one for the mean size of a trie.

**Example P5.12.25 ($a_n=n(n-1)/2$).** Here $A(z)=\frac12z^2e^z$, $\tilde a(z)=\frac12z^2$, $\tilde a_2=1$ and $\tilde a_k=0$ for $k\ge3$, so the first formula gives $x_n=\binom n2/(1-\frac12)=n(n-1)$ and the second gives $\sum_d2^d\frac12z^24^{-d}=z^2$. For $n=3$ the recurrence reads $x_3=3+\frac14(3x_2+x_3)$ with $x_2=2$, which gives $x_3=6$.

**Theorem P5.12.26 (radix exchange for large $n$).** With $\delta_D$ the periodic function of Section 12.1, as $n\to\infty$,
$$B_n=n\log_2n+n\Bigl(\frac\gamma{\ln2}+\frac12+\delta_D(\log_2n)\Bigr)+O(1),\qquad |\delta_D|<1.6\cdot10^{-6}.$$

Node: none · Lean: not yet stated

So the number of bit inspections per key is $\log_2n+1.3327$. For a file of $10^6$ random keys that is $21.26$ inspections per key, against the $19.93$ that $\log_2n$ alone suggests.

The second tree of the section stores a key in every node.

**Definition P5.12.27 (the digital search tree).** Let $\kappa_1,\dots,\kappa_n$ be keys, inserted in this order into a binary tree. The tree is empty at first. The key $\kappa_j$ goes to the first empty position on its path: starting at the root, if the current node is occupied move to the left child if the bit number $d+1$ of $\kappa_j$ is $0$ and to the right child if it is $1$, where $d$ is the depth of the current node, and put $\kappa_j$ in the first empty node reached. The root has depth $0$. The internal path length $T(\kappa_1,\dots,\kappa_n)$ is the sum of the depths of the keys, and $1+T/n$ is the mean number of nodes visited by a successful search. For random keys let $T_n$ be the mean of $T$.

Node: none · Lean: `TAOCP.S6_3.Dst`

**Example P5.12.28 (a small tree).** The keys $010\ldots,011\ldots,001\ldots$ in this order: the first goes to the root, the second moves left (first bit $0$) to an empty node at depth $1$, and the third moves left to the occupied node, then to its left child (second bit $0$), which is empty, at depth $2$. So $T=0+1+2=3$ and the mean search visits $1+\frac33=2$ nodes.

**Example P5.12.29 (two orders).** The keys $01\ldots,00\ldots,1\ldots$ give $T=0+1+1=2$, since the three keys occupy the root and its two children. The mean of $T$ over all the possibilities for $n=3$ is $T_3=\frac52$: the second and third keys go to different sides with probability $\frac12$, and then $T=2$, and to the same side with probability $\frac12$, and then $T=3$.

The exact mean is known from P4 Chapter 8, where $T_n$ is called $L_n$: the recurrence at the root and the alternating sum below are Theorem P4.8.114. The alternating sum is useless for large $n$, since its terms are of the size $\binom nk$, and the third form below, which has only positive terms, is the one that the Mellin transform can take.

**Theorem P5.12.30 (the mean path length of a digital search tree).** Let $Q_m=\prod_{i=1}^m(1-2^{-i})$ and $Q_\infty=\prod_{i\ge1}(1-2^{-i})=0.2887881$. Then $T_0=T_1=0$,
$$T_{n+1}=n+2^{1-n}\sum_{k=0}^n\binom nkT_k\qquad(n\ge0),$$
$$T_n=\sum_{k=2}^n(-1)^k\binom nkQ_{k-2}=Q_\infty\sum_{m\ge0}\frac{2^m}{Q_m}\Bigl((1-2^{-m})^n-1+n2^{-m}\Bigr).$$

Node: none · Lean: not yet stated

**Theorem P5.12.31 (digital search trees for large $n$).** Let $\alpha=\sum_{k\ge1}1/(2^k-1)=1.6066952$, $\chi_k=2\pi ik/\ln2$ and
$$\delta_T(u)=\frac1{\ln2}\sum_{k\ne0}\Gamma(-1+\chi_k)e^{-2\pi iku}.$$
Then $\delta_T$ is real, continuous, of period $1$, mean $0$ and $|\delta_T|<1.8\cdot10^{-7}$, and as $n\to\infty$
$$T_n=n\log_2n+n\Bigl(\frac{\gamma-1}{\ln2}+\frac12-\alpha+\delta_T(\log_2n)\Bigr)+\log_2n+O(1).$$
The constant is $\frac{\gamma-1}{\ln 2}+\frac12-\alpha=-1.7166440$. The theorem does not determine the term $O(1)$: it is bounded, but its constant part is not found here.

Node: none · Lean: not yet stated

So a successful search in a digital search tree visits $\log_2n-0.7166$ nodes, plus a term of order $\log n/n$. This agrees with the form of $L_n/n$ quoted without proof in P4 Chapter 8, with the error $O(\log n/n)$.

### Proof

*Proof of the cost of radix exchange.* In the recursion tree of $\mathrm{RX}(K)$ the calls with at least two keys are exactly the internal nodes $w$ of the trie $T(K)$, the call at $w$ being applied to the keys that begin with $w$ with the first $|w|$ bits removed. The cost of the call is the number $n_w$ of such keys, so $B(K)=\sum_wn_w$. Count the pairs (key, internal node that is a prefix of the key): this is $\sum_wn_w$ when summed by the node, and it is $\sum_\kappa d(\kappa)$ when summed by the key. Hence $B(K)=\sum_\kappa d(\kappa)$ and $B_n=nD_n$. For the recurrence, the number of keys of $K$ that begin with $0$ is binomial with parameters $n$ and $\frac12$, and given that it is $k$ the two parts are sets of $k$ and $n-k$ random keys, with their first bits removed, which are independent random keys again. So $B_n=n+\sum_k\binom nk2^{-n}(B_k+B_{n-k})=n+2^{1-n}\sum_k\binom nkB_k$. The binomial form is the formula for $nD_n$ of Section 12.1. $\square$

*Proof of the binary recurrence.* The recurrence holds for $n=0$ and $n=1$ as well, because $x_0=a_0+2x_0$ and $x_1=a_1+x_0+x_1$ have the solution $x_0=x_1=0$ when $a_0=a_1=0$. So the exponential generating functions satisfy $X(z)=A(z)+2e^{z/2}X(z/2)$, because $\sum_n\frac{w^n}{n!}\sum_k\binom nkx_k=e^wX(w)$ and $2^{1-n}z^n=2(z/2)^n$. Multiply by $e^{-z}$ and put $\tilde X(z)=e^{-z}X(z)$: since $e^{-z}\cdot2e^{z/2}X(z/2)=2\tilde X(z/2)$,
$$\tilde X(z)=\tilde a(z)+2\tilde X(z/2).$$
Write $\tilde X(z)=\sum_k\tilde x_kz^k/k!$. The coefficient of $z^k/k!$ gives $\tilde x_k=\tilde a_k+2^{1-k}\tilde x_k$. For $k\ge2$ this gives $\tilde x_k=\tilde a_k/(1-2^{1-k})$. For $k=0$ it gives $\tilde x_0=-\tilde a_0=0$, and $\tilde x_1=x_1-x_0=0$. The relation $X=e^z\tilde X$ gives $x_n=\sum_k\binom nk\tilde x_k$, which is the first formula. For the second, $\tilde a(z)=O(z^2)$ since $\tilde a_0=a_0=0$ and $\tilde a_1=a_1-a_0=0$, and $\tilde a$ is entire. Hence $\sum_d2^d\tilde a(z/2^d)$ converges uniformly on compact sets (its terms are $O(2^{-d}|z|^2)$) to an entire function $G$ with $G(z)=\tilde a(z)+2G(z/2)$. The coefficients of $G$ satisfy the same relation as the $\tilde x_k$, with the same starting values $G_0=G_1=0$ and the unique solution $\tilde x_k$ for $k\ge2$. So $G=\tilde X$. $\square$

*Proof of the theorem for large $n$.* By the first theorem, $B_n=nD_n$, and by Section 12.1, $D_n=\log_2n+\gamma/\ln2+\frac12+\delta_D(\log_2n)+O(1/n)$. Multiply by $n$. The bound on $\delta_D$ is the one of Section 12.1. $\square$

*Proof of the formulas for $T_n$.* The recurrence and the first closed form are Theorem P4.8.114, whose proof conditions on the number $k$ of keys that go to the left of the root and solves the recurrence through the exponential generating function, exactly as in the proof of the binary recurrence above but with a derivative on the left, since the tree with $n+1$ keys has $n$ keys below the root. The value $T_1=0$ is the recurrence at $n=0$.

For the second closed form, the idea is to expand each $Q_{k-2}$ as a power series in $2^{-(k-1)}$, so that the alternating sum over $k$ becomes a binomial expansion that can be summed in closed form, as the level sums of Section 12.1 were. The expansion is Euler's identity. For $|x|<1$ and $q=\frac12$,
$$\prod_{i\ge0}\frac1{1-xq^i}=\sum_{m\ge0}\frac{x^m}{Q_m}.$$
Indeed, the left side $f(x)$ is analytic in $|x|<1$ and satisfies $(1-x)f(x)=f(qx)$, so its coefficients $c_m$ satisfy $c_m-c_{m-1}=q^mc_m$, that is, $c_m=c_{m-1}/(1-q^m)$ with $c_0=1$. With $x=2^{-(k-1)}\le\frac12$ the left side is the reciprocal of $\prod_{i\ge0}(1-2^{-(k-1)-i})=\prod_{i\ge k-1}(1-2^{-i})=Q_\infty/Q_{k-2}$, so $Q_{k-2}=Q_\infty\sum_m2^{-(k-1)m}/Q_m$. Insert this into the sum over $k$. The sum over $k$ is finite, so it commutes with the sum over $m$, and with $p=2^{-m}$ one has $\sum_{k=2}^n(-1)^k\binom nkp^{k-1}=\bigl((1-p)^n-1+np\bigr)/p$. This is the second form. $\square$

*Proof of the theorem on digital search trees for large $n$.* The idea is the one of Section 12.1: replace $(1-2^{-m})^n$ by $e^{-n2^{-m}}$, which costs $O(1)$, and read the asymptotics of the resulting harmonic sum off the poles of its Mellin transform. The new feature is that the transform has a product in the denominator, whose zeros give poles beyond those of $\Gamma$.

The Poisson function is $\Phi(x)=Q_\infty\sum_{m\ge0}Q_m^{-1}2^m\,g_2(x2^{-m})$ with $g_2(y)=e^{-y}-1+y$, which satisfies $0\le g_2(y)\le\min(y^2/2,y)$. The terms are nonnegative, and $Q_m^{-1}\le Q_\infty^{-1}$, so $\Phi$ converges, is continuous and $\Phi(x)=O(x^2)$ at $0$.

The return to $n$ comes first. By the inequality $0\le e^{-mp}-(1-p)^m\le\frac12mp^2e^{-(m-1)p}$ proved in Section 12.1, the term of level $m$ of $T_n$ and of $\Phi(n)$ differ by at most $Q_\infty Q_m^{-1}2^m\cdot\frac12np^2e^{-(n-1)p}\le\frac e2\,x\,e^{-x}$, with $p=2^{-m}$ and $x=np$, since $Q_m\ge Q_\infty$. The numbers $x=n2^{-m}$ form a geometric sequence of ratio $\frac12$, so the sum is bounded: $T_n=\Phi(n)+O(1)$.

The transform. Integration by parts, as in Section 12.1, gives $g_2^*(s)=-\frac1s\int_0^\infty y^s(1-e^{-y})dy=\Gamma(s+1)/s=\Gamma(s)$ for $-2<\operatorname{Re}s<-1$, and the substitution $x=2^my$ gives $2^{m(1+s)}g_2^*(s)$ for the term of level $m$. For $\operatorname{Re}s<-1$ the sum over $m$ of $2^{m(1+s)}/Q_m$ is Euler's sum with $x=2^{1+s}$, of modulus less than $1$. Hence, for $-2<\operatorname{Re}s<-1$,
$$\Phi^*(s)=Q_\infty\,\Gamma(s)\sum_{m\ge0}\frac{2^{m(1+s)}}{Q_m}=\frac{Q_\infty\,\Gamma(s)}{\prod_{i\ge0}\bigl(1-2^{1+s-i}\bigr)}.$$
The product is an entire function of $s$, its zeros are at $s=i-1+\chi_k$ with $i\ge0$ and $k\in\mathbb Z$, and it is periodic in $\operatorname{Im}s$ with period $2\pi/\ln2$. As in Section 12.1, the periodicity and the decay of $\Gamma$ give the hypotheses of the lemma on shifting the line, with $a=-2$ and $b=-1$. The poles with $\operatorname{Re}s<\frac12$ are at $s=-1+\chi_k$ for all $k$ (a double pole for $k=0$, where $\Gamma$ has a pole and the factor $i=0$ vanishes), at $s=0$ (a double pole: the pole of $\Gamma$ and the zero of the factor $i=1$), and at $s=\chi_k$ for $k\ne0$ (simple).

The residues. At $s=-1+\chi_k$, $k\ne0$, the factor $i=0$ vanishes with the derivative $-\ln2$, and the remaining factors have the product $\prod_{i\ge1}(1-2^{-i})=Q_\infty$, because $2^{1+s}=2^{\chi_k}=1$. So the residue is $-\Gamma(-1+\chi_k)x^{1-\chi_k}/\ln2$, and its negative is $x\,\Gamma(-1+\chi_k)e^{-2\pi ik\log_2x}/\ln2$, the term of $x\,\delta_T(\log_2x)$. At $s=\chi_k$, $k\ne0$, the factor $i=1$ vanishes, and the residue is $\Gamma(\chi_k)x^{-\chi_k}/\ln2$, a bounded oscillating term, which is $O(1)$. At $s=0$ the function is $Q_\infty\bigl(\frac1s-\gamma+O(s)\bigr)x^{-s}$ divided by $(-1+O(s))(-s\ln2)(1+O(s))Q_\infty(1+O(s))$, that is, $\frac1{s^2\ln2}\bigl(1+c_1s+O(s^2)\bigr)\bigl(1-s\ln x+O(s^2)\bigr)$ for a constant $c_1$, so the residue is $-\log_2x+c_1/\ln2$ and its negative is $\log_2x+O(1)$.

At $s=-1$, put $s=-1+\varepsilon$. The factor $i=0$ is $1-2^\varepsilon=-\varepsilon\ln2\,(1+\frac12\varepsilon\ln2+O(\varepsilon^2))$. For the factors $i\ge1$, $\ln\prod_{i\ge1}(1-2^{\varepsilon-i})$ has the derivative $-\ln2\sum_{i\ge1}2^{\varepsilon-i}/(1-2^{\varepsilon-i})$, which at $\varepsilon=0$ is $-\ln2\sum_i1/(2^i-1)=-\alpha\ln2$, so the product is $Q_\infty(1-\alpha\varepsilon\ln2+O(\varepsilon^2))$. With $\Gamma(-1+\varepsilon)=-\frac1\varepsilon+\gamma-1+O(\varepsilon)$ (because $\Gamma(\varepsilon)/(\varepsilon-1)$ with $\Gamma(\varepsilon)=\frac1\varepsilon-\gamma+\dots$) and $x^{-s}=x\,(1-\varepsilon\ln x+\dots)$,
$$\Phi^*(s)x^{-s}=\frac{x}{\varepsilon^2\ln2}\Bigl(1-(\gamma-1)\varepsilon-\varepsilon\ln x-\tfrac12\varepsilon\ln2+\alpha\varepsilon\ln2+O(\varepsilon^2)\Bigr).$$
The residue is $\frac x{\ln2}\bigl(1-\gamma-\ln x-\frac12\ln2+\alpha\ln2\bigr)$ and its negative is $x\bigl(\log_2x+\frac{\gamma-1}{\ln2}+\frac12-\alpha\bigr)$. Collecting, by the lemma with $M=\frac12$,
$$\Phi(x)=x\log_2x+x\Bigl(\frac{\gamma-1}{\ln2}+\frac12-\alpha+\delta_T(\log_2x)\Bigr)+\log_2x+O(1).$$
The statements on $\delta_T$ follow as in Section 12.1: $\Gamma(\bar s)=\overline{\Gamma(s)}$ makes it real, and $|\Gamma(-1+iy)|=|\Gamma(iy)|/\sqrt{1+y^2}$ with $|\Gamma(iy)|^2=\pi/(y\sinh\pi y)$ gives, at $y=2\pi/\ln2$, the modulus $8.625\cdot10^{-8}$ of the term $k=\pm1$ and hence the bound $1.8\cdot10^{-7}$ with the terms $|k|\ge2$ adding less than $10^{-13}$. $\square$

### Examples

**Example P5.12.32 (a table).** The exact values are
$$\begin{array}{c|ccccccc}n&2&3&4&5&6&7&8\\\hline B_n&4&8&\frac{88}7&\frac{368}{21}&\frac{4940}{217}&\frac{7880}{279}&\frac{1202128}{35433}\\ T_n&1&\frac52&\frac{35}8&\frac{419}{64}&\frac{9179}{1024}&\frac{379771}{32768}&\frac{30193947}{2097152}\end{array}$$
and for large $n$, $B_{100}=796.937$, $B_{1000}=11297.81$, $T_{100}=500.3805$ and $T_{1000}=8260.112$.

**Example P5.12.33 (radix exchange against its formula).** At $n=100$ the formula without $\delta_D$ gives $664.386+133.275=797.661$ against $B_{100}=796.937$. At $n=1000$ it gives $9965.784+1332.746=11298.530$ against $11297.810$. In both cases the difference is $-0.72$, which is the $O(1)$ of the theorem, in fact $n$ times the $-0.72/n$ of Section 12.1. The inspections per key are $7.969$ at $n=100$ and $11.298$ at $n=1000$, against $\log_2n=6.644$ and $9.966$.

**Example P5.12.34 (digital search tree against its formula).** At $n=100$ the main terms $n\log_2n+n(-1.716644)$ give $664.386-171.664=492.722$, adding $\log_2n=6.644$ gives $499.366$, against $T_{100}=500.3805$: the difference is $1.015$. The theorem only says that the difference $T_n-n\log_2n-n(-1.716644+\delta_T(\log_2n))-\log_2n$ stays bounded. Computed from the second closed form, it is $1.0155$ at $n=100$, $1.0058$ at $n=1000$, $1.0048$ at $n=10^4$, $1.00471$ at $n=10^5$ and $1.00470$ at $n=10^6$, so it decreases along these values. This is an observation over $100\le n\le10^6$, not a theorem: the numbers suggest the limit $\frac\gamma{\ln2}+\frac52-\alpha-\frac1{2\ln2}=1.00470$, which Exercise 10 explains in part, but the proof above does not determine it. The mean number of nodes visited by a successful search is $1+T_n/n=6.0038$ at $n=100$ and $9.2601$ at $n=1000$, against $\log_2n-0.7166=5.927$ and $9.249$.

### Exercises

The first two exercises check the cost of radix exchange on small files. Exercise 3 uses the binary recurrence for a cost that counts triples of keys, and Exercise 4 finds the Poisson form of $B_n$ from the trie. Exercises 5 and 6 test Euler's identity and the closed form of $T_n$. Exercises 7 and 8 compute the constants, Exercise 9 fills in the inequality behind the return to fixed $n$, and Exercise 10 finds the constant of the Poisson model, which is the closest that this section comes to the term $O(1)$ of the digital search tree.

1. [10] Compute $B_4$ from $B_4=4D_4$ and from the recurrence.
2. [M20] Verify that $B_3=8$ satisfies the recurrence of the cost of radix exchange.
3. [M22] Solve $x_n=\binom n3+2^{1-n}\sum_k\binom nkx_k$ ($n\ge2$) with $x_0=x_1=0$ by the first formula of the binary recurrence, check $x_3$ and $x_4$ from the recurrence, and explain the answer as a count of the triples of keys and the internal nodes above them.
4. [M24] Show that the Poisson form of the sequence $B_n$ is $\sum_nB_ne^{-z}z^n/n!=zU(z)$ with $U(z)=\sum_{d\ge0}(1-e^{-z/2^d})$.
5. [M20] Use Euler's identity at $x=\frac12$ to show $Q_\infty\sum_{m\ge0}2^{-m}/Q_m=1$, and verify it numerically to $4$ places.
6. [M20] Compute $T_4$ from the first closed form of $T_n$ and check it against $T_4=\frac{35}8$ from the recurrence.
7. [M24] Show that $\alpha=\sum_{k\ge1}1/(2^k-1)=\sum_{m\ge1}d(m)/2^m$, where $d(m)$ is the number of divisors of $m$, and use it to compute $\alpha$ to $6$ places.
8. [M22] Find the mean number of nodes visited by a successful search in a digital search tree of $n=1000$ keys from the theorem, without the $\log_2n$ term, and compare it with $9.2601$.
9. [HM24] Prove the inequality $0\le e^{-mp}-(1-p)^m\le\frac12mp^2e^{-(m-1)p}$ for $0\le p\le1$ and $m\ge1$.
10. [HM28] Show that the coefficient of $\log_2x$ in $\Phi(x)$ is $1$ by computing the residue of $\Phi^*(s)x^{-s}$ at $s=0$, and that the constant term there is $\gamma/\ln2+\frac52-\alpha=1.72605$, up to the oscillating terms from the poles $s=\chi_k$, $k\ne0$.

### Lean

The project states the digital search tree as `TAOCP.S6_3.Dst`, with the proof `TAOCP.S6_3.Dst.search_iff` that the search finds a key if and only if it is present, the bound `TAOCP.S6_3.Dst.cost_le` of the number of nodes visited by a search by the length of the key plus one, and the internal path length `TAOCP.S6_3.Dst.ipl`. The radix distribution sorts of TAOCP Section 5.2.5 are in `TAOCP.S5_2_5` (`radix`, `radix_perm`), but the project has no statement about radix exchange sorting or about any average case of this section. In Mathlib the Mellin transform is `mellin`, its inversion is `mellinInv_mellin_eq`, and the gamma function has `Complex.Gamma_eq_integral` and the reflection formula `Complex.Gamma_mul_Gamma_one_sub`. The identity of Euler for $\prod_i(1-xq^i)^{-1}$ and the shift of contour are not in Mathlib in these forms.

### Notes and history

Radix exchange sorting was described by Hildebrandt and Isbitz in 1959. The digital search tree is due to Coffman and Eve (1970). The constant $\alpha=\sum_k1/(2^k-1)=1.60669515\ldots$ is the Erdős-Borwein constant, which Erdős proved irrational in 1948, and it occurs here as the logarithmic derivative of $\prod_{i\ge1}(1-2^{-i})$. The path length of the digital search tree is the standard example of a recurrence that is not a pure harmonic sum, since its transform has the extra poles at $s=\chi_k$ and $s=1+\chi_k$ that come from the denominator $\prod_{i\ge0}(1-2^{1+s-i})$; they give the terms of order $1$ and $1/x$ in $\Phi(x)$. The treatment by Poisson transform and Mellin transform is the one of FlSe09 Section B.7. TAOCP Section 5.2.5 has the exact formula for the mean number of inspections of radix exchange sorting and its large $n$ form, which the section above recovers from the trie.
