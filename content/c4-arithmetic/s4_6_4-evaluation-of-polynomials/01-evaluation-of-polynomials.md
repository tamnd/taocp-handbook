---
title: Evaluation of polynomials
follows: "4.6.4"
nodes: [4.6.4-thm-remainder, 4.6.4-(3), 4.6.4-(4), 4.6.4-(5), 4.6.4-thm-taylor-shift, 4.6.4-thm-shaw-traub, 4.6.4-(9), 4.6.4-(12), 4.6.4-(16), Theorem 4.6.4E, 4.6.4-def-chain, 4.6.4-lem-params, 4.6.4-lem-union, Theorem 4.6.4M, Theorem 4.6.4A, Theorem 4.6.4C, 4.6.4-thm-horner-optimal, 4.6.4-ex-geometric, 4.6.4-(31), 4.6.4-(33), 4.6.4-(35), 4.6.4-(36), 4.6.4-(37), 4.6.4-thm-yates, 4.6.4-(41), 4.6.4-(42), 4.6.4-(45), 4.6.4-thm-shamir, 4.6.4-(47), 4.6.4-(52), Lemma 4.6.4T, 4.6.4-(58), 4.6.4-(62), 4.6.4-(63), 4.6.4-(73), Theorem 4.6.4W, 4.6.4-cor-field, 4.6.4-alg-horner, 4.6.4-alg-newton-shift, 4.6.4-alg-preconditioning, 4.6.4-alg-interpolation, 4.6.4-alg-fast-multipoint, 4.6.4-(69), 4.6.4-ex-horner-run]
sources: [Knu97]
reads_with: []
requires: [P2, P6, C4.4.6.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Evaluation of polynomials

### Overview

Horner's rule evaluates a polynomial of degree $n$ with $n$ multiplications and $n$ additions, and for a long time that looked like the end of the question. Section 4.6.4 shows that it is not, in two directions. If one polynomial is to be evaluated many times, its coefficients can be replaced in advance by the parameters of a scheme with fewer multiplications: 3 for degree 4, 4 for degree 6, and $\lfloor n/2\rfloor+2$ for every degree $n\ge3$. And a count of the free parameters of such schemes proves that not much more can be saved: a chain that works for all polynomials of degree $n$ needs at least $\lfloor n/2\rfloor+1$ multiplications and $n$ additions. The same point of view handles sums that seem to need many operations, namely determinants, the Hadamard and Fourier transforms and interpolation, and it leads to bilinear forms, where the cheapest scheme is measured by the rank of a three-index array. For the product of two polynomials modulo a third, $p$, that rank is known exactly, as $2n-q$ for $q$ distinct irreducible factors of $p$ (Winograd's theorem). The section uses the division of polynomials of Section 4.6.1 (chapter C4.4.6.1), factorization over a field (Section 4.6.2, chapter C4.4.6.2), addition chains (Section 4.6.3) and linear algebra (P2).

### The ideas

Evaluating $u$ at $x_0$ is a division: $u(x_0)$ is the remainder of $u$ on division by $x-x_0$, and Horner's rule is the long division. Any divisor that vanishes at $x_0$ gives the same value, and a good divisor gives a good scheme. The divisor $x^2-2ax+a^2+b^2$ yields the value at the complex point $a+bi$ from real arithmetic only, and $x^2-x_0^2$ yields a rule that delivers $u(x_0)$ and $u(-x_0)$ together. Dividing the quotient again by $x-x_0$, and again, produces the coefficients of $u(x+x_0)$; for $x_0=1$ no multiplication is needed, and scaling the variable reduces every $x_0$ to that case.

Preparation pays when the same polynomial is evaluated often. A polynomial of degree 4 can be written with 3 multiplications and 5 additions if its coefficients $u_k$ are first replaced by parameters $\alpha_j$, which are found from the $u_k$ by a few rational operations. Their cost is paid once. For degree 6 one root of a cubic equation is needed, or Pan's variant, which costs one more addition and needs no equation.

How far can preparation go? A scheme with $s$ real parameters reaches at most an $s$-dimensional family of polynomials, and a multiplication brings in at most two new independent quantities, an addition at most one. A scheme that computes all polynomials of degree $n$ must reach a family of dimension $n+1$, and that forces enough multiplications and additions. Dimension is made exact, without topology, through the polynomial relations of Definition C4.4.6.4.11.

A formula with many terms can still have a short evaluation. The determinant has $n!$ terms and needs about $\frac23n^3$ operations. A transform with $2^n$ inputs and $2^n$ outputs needs only $n2^n$ additions when the work is arranged in $n$ layers. An interpolation polynomial through $n+1$ points costs $O(n^2)$ operations through divided differences, against $O(n^3)$ for the form of Lagrange.

A set of $s$ bilinear forms in $x_1,\dots,x_m$ and $y_1,\dots,y_n$ is an $m\times n\times s$ array. The least number of products of a linear form in the $x$ with a linear form in the $y$ that suffice to compute it is the rank of the array, and a matrix rank argument often proves a lower bound for it.

A product of polynomials is a Chinese remainder problem. The product $x(u)y(u)$ is known from its residues modulo pairwise coprime factors of a polynomial of degree $\deg x+\deg y$, and a residue modulo a linear factor costs one product. The best choice of factors gives the exact rank.

Where the book leaves a proof to an exercise, this chapter either gives a proof of its own or names the exercise and cites the result.

### Definitions, results and proofs

Every scheme of the first part computes a remainder, so the fact that a remainder gives the value comes first.

**Theorem C4.4.6.4.1 (evaluation as a remainder, TAOCP text after eq. 4.6.4-(3)).** Let $R$ be a commutative ring, $u,f,q,r\in R[x]$ with $u=fq+r$, and $x_0\in R$ with $f(x_0)=0$. Then $u(x_0)=r(x_0)$. For $f=x-x_0$ the remainder $r$ is the constant $u(x_0)$.

Node: 4.6.4-thm-remainder · Lean: `Polynomial.mod_X_sub_C_eq_C_eval`, from Mathlib (it states `p % (X - C a) = C (p.eval a)` over a field)

Because the divisor may be any monic polynomial that vanishes at $x_0$, a scheme for $u(x_0)$ is a choice of divisor. Degree 1 gives Horner's rule. A divisor of degree 2 with the roots $z_0$ and $\bar z_0$ gives the complex-point scheme below, and $x^2-x_0^2$ gives the second-order rule. Monic divisors suffice for all of them, and division by a monic polynomial in a general ring needs no division of coefficients (Section 4.6.1).

A synthetic division shows that the remainder is the value. Dividing $u=2x^4-5x^3+7x-3$ by $x-3$ leaves the quotient $2x^3+x^2+3x+16$ and the remainder $45$, and indeed $u(3)=162-135+21-3=45$.

*Proof.* Evaluation at $x_0$ is a ring homomorphism $R[x]\to R$, so it can be applied to $u=fq+r$ term by term, and $u(x_0)=f(x_0)q(x_0)+r(x_0)=0\cdot q(x_0)+r(x_0)$. For $f=x-x_0$ the remainder has degree below 1, so it is a constant, and it equals its own value.

The first use of a divisor of degree 2 is the value of a real polynomial at a complex point, where real arithmetic should be enough.

**Theorem C4.4.6.4.2 (real coefficients at a complex point, TAOCP eq. 4.6.4-(3)).** Let $u(x)=u_nx^n+\dots+u_0$ have real coefficients, $n\ge2$, and let $z=x+iy$ with real $x,y$. Put $r=2x$ and $s=x^2+y^2$. Define $a_1=u_n$, $b_1=u_{n-1}$ and, for $2\le j\le n$, $a_j=b_{j-1}+r\,a_{j-1}$ and $b_j=u_{n-j}-s\,a_{j-1}$. Then $u(z)=z\,a_n+b_n$. The scheme uses $2n+2$ real multiplications and $2n+1$ real additions.

Node: 4.6.4-(3) · Lean: not yet stated

Plain Horner's rule in complex arithmetic needs $4n-2$ real multiplications and $3n-2$ real additions: the first step multiplies a real number by $z$ (2 multiplications), and each of the other $n-1$ steps multiplies two complex numbers (4 multiplications, 2 additions) and adds one real coefficient (1 addition). The scheme above is cheaper when $n\ge3$. On the unit circle it does better still: for $z=e^{i\theta}$ one has $s=1$, the steps for $b_j$ need no multiplication, and only $n+1$ multiplications remain once $r$ is known.

A quartic at $z=1+2i$ shows the recurrence and its cost. Let $u=3x^4-2x^3+x^2+4x-6$. Then $r=2$ and $s=5$. The pairs $(a_j,b_j)$ for $j=1,\dots,4$ are $(3,-2)$, $(4,-14)$, $(-6,-16)$ and $(-28,24)$. For instance $a_2=-2+2\cdot3=4$ and $b_2=1-5\cdot3=-14$. So $u(z)=(1+2i)(-28)+24=-4-56i$. A direct complex Horner run gives the same number. The cost is $10$ multiplications and $9$ additions, against $14$ and $10$ for Horner's rule.

*Proof.* The scheme is Horner's rule carried out modulo the real quadratic $X^2-rX+s$ that vanishes at $z$, so every intermediate result is a real linear polynomial $aX+b$. Let $P_j=u_nx^j+\dots+u_{n-j}$ be the polynomial of the $j+1$ leading coefficients and $f=X^2-rX+s$. Then $f(z)=0$, because $z^2-2xz+x^2+y^2=(z-x)^2+y^2=0$ for $z=x+iy$. The claim is $P_j\equiv a_jX+b_j\pmod f$ for $1\le j\le n$. For $j=1$ it is the definition. For $j\ge2$, $P_j=XP_{j-1}+u_{n-j}$, and modulo $f$ one has $X(a_{j-1}X+b_{j-1})=a_{j-1}X^2+b_{j-1}X\equiv a_{j-1}(rX-s)+b_{j-1}X=(b_{j-1}+ra_{j-1})X-sa_{j-1}$. Adding $u_{n-j}$ gives $a_jX+b_j$. For $j=n$ the polynomial $P_n$ is $u$, and the remainder rule of Theorem C4.4.6.4.1 gives $u(z)=a_nz+b_n$. The count: forming $r$ takes 1 addition, and $s$ takes 2 multiplications and 1 addition. Each $j\ge2$ takes 2 multiplications and 2 additions. The last step $za_n$ takes 2 multiplications (real part $xa_n$, imaginary part $ya_n$) and the real part adds $b_n$: 1 addition. The total is $2+2(n-1)+2=2n+2$ multiplications and $1+1+2(n-1)+1=2n+1$ additions.

Dividing by $x^2-x_0^2$ instead splits the polynomial by the parity of its exponents.

**Theorem C4.4.6.4.3 (second-order rule, TAOCP eq. 4.6.4-(4)).** Write $u(x)=P(x^2)+x\,Q(x^2)$, where $P(t)=u_0+u_2t+u_4t^2+\cdots$ collects the even-index coefficients and $Q(t)=u_1+u_3t+u_5t^2+\cdots$ the odd-index ones. Then $u(x)$ is the value of $P$ and $Q$ computed by Horner's rule in the variable $t=x^2$, combined as $P(x^2)+xQ(x^2)$, and $u(-x)=P(x^2)-xQ(x^2)$.

Node: 4.6.4-(4) · Lean: not yet stated

This is the division by $x^2-x_0^2$ of the remainder principle. The chains for $P$ and for $Q$ do not depend on each other, so a machine with two arithmetic units runs them in parallel, and $u(-x)$ costs one more addition. Exercise 4.6.4-5 asks for the operation count of the rule.

At $x=2$ the two halves give $u(2)$ and $u(-2)$ at once. Let $u=2x^5-x^4+3x^3+x^2-4x+7$. Then $t=4$, $P(t)=-t^2+t+7=-5$ and $Q(t)=2t^2+3t-4=40$. So $u(2)=-5+2\cdot40=75$ and $u(-2)=-5-80=-85$. Direct evaluation gives the same two numbers.

*Proof.* Only the parity of the exponent matters. Splitting the sum $\sum u_kx^k$ by the parity of $k$ gives $u(x)=\sum_ju_{2j}x^{2j}+x\sum_ju_{2j+1}x^{2j}$, which is $P(x^2)+xQ(x^2)$. Replacing $x$ by $-x$ leaves $x^2$ unchanged and changes the sign of the factor $x$.

A third kind of saving avoids multiplication altogether, by tabulating a polynomial at equally spaced points with additions only.

**Theorem C4.4.6.4.4 (tabulation by additions, TAOCP eqs. 4.6.4-(5) and (6)).** Let $(\alpha_0,\dots,\alpha_n)$ be numbers and apply the step $\alpha_0\leftarrow\alpha_0+\alpha_1,\ \alpha_1\leftarrow\alpha_1+\alpha_2,\ \dots,\ \alpha_{n-1}\leftarrow\alpha_{n-1}+\alpha_n$ in this order, each assignment using the old value on the right. Let $\beta_j$ be the starting values and $\beta_j=0$ for $j>n$. After $k$ steps, $\alpha_j^{(k)}=\sum_{i\ge0}\binom ki\beta_{j+i}$. In particular $\alpha_0^{(k)}=\sum_{i=0}^n\binom ki\beta_i$ is a polynomial of degree at most $n$ in $k$.

Node: 4.6.4-(5) · Lean: not yet stated

Each step costs $n$ additions and no multiplication, and afterwards $\alpha_0$ holds the next value of a polynomial in $k$. A table $u(x_0+kh)$ has this form for suitable $\beta_j$, which Exercise 4.6.4-7 shows how to find. The entries $\alpha_j$ with $j>0$ hold differences of the tabulated values, so a rounding error in one of them spreads into every later value; after many steps the $\alpha_j$ should be recomputed.

For a cubic the pattern is easy to see. Let $(\beta_0,\beta_1,\beta_2,\beta_3)=(2,5,4,1)$. The states after steps $1,2,3$ are $(7,9,5,1)$, $(16,14,6,1)$ and $(30,20,7,1)$. The first components $2,7,16,30,50,77,112,156$ for $k=0,\dots,7$ agree with $2+5k+4\binom k2+\binom k3$; for $k=3$ the formula gives $2+15+12+1=30$.

*Proof.* Each step adds a neighbour, exactly as in Pascal's triangle, and the proof is an induction on $k$ built on Pascal's rule. The formula holds for $k=0$. Assume it for $k$. For $j<n$ the step gives $\alpha_j^{(k+1)}=\alpha_j^{(k)}+\alpha_{j+1}^{(k)}=\sum_i\big(\binom ki+\binom k{i-1}\big)\beta_{j+i}=\sum_i\binom{k+1}i\beta_{j+i}$ by Pascal's rule. For $j=n$ the value does not change, and $\sum_i\binom ki\beta_{n+i}=\beta_n$ because $\beta_{n+i}=0$ for $i>0$, so the formula holds with $\binom{k+1}0=1$.

Repeating the division on its own quotient gives more than one value: it gives all the coefficients of $u$ in powers of $x-x_0$.

**Theorem C4.4.6.4.5 (the shift of the argument by repeated synthetic division, TAOCP text after eq. 4.6.4-(7)).** Let $u$ have degree $n$ and let $x_0$ be a number. Start with $v_j=u_j$ for $0\le j\le n$. For $k=0,1,\dots,n-1$ in this order, set $v_j\leftarrow v_j+x_0v_{j+1}$ for $j=n-1,n-2,\dots,k$ in this order. Then $u(x+x_0)=v_nx^n+\dots+v_1x+v_0$. The loop uses $\frac12(n^2+n)$ multiplications and as many additions, and no multiplication if $x_0=1$.

Node: 4.6.4-thm-taylor-shift · Lean: `Polynomial.taylor`, `Polynomial.taylor_eval` (it states `(taylor r f).eval s = f.eval (s + r)`) and `Polynomial.taylor_coeff`, from Mathlib

By Taylor's theorem the coefficients of $u(x+x_0)$ are $u^{(k)}(x_0)/k!$, so the task is to compute $u$ and all its derivatives at $x_0$. Each pass of the loop is one synthetic division by $x-x_0$: pass 0 is Horner's rule, and each later pass runs Horner's rule on the quotient that the pass before left.

A cubic with $x_0=3$ shows the passes, each one shorter than the last. Let $u=2x^3-x^2+4x-5$. The array $v=(v_0,v_1,v_2,v_3)$ starts as $(-5,4,-1,2)$. Pass 0 gives $v_2=-1+3\cdot2=5$, $v_1=4+3\cdot5=19$, $v_0=-5+3\cdot19=52$, so $v=(52,19,5,2)$. Pass 1 gives $v_2=5+3\cdot2=11$ and $v_1=19+3\cdot11=52$. Pass 2 gives $v_2=11+3\cdot2=17$. The result is $u(x+3)=2x^3+17x^2+52x+52$. The check $u(4)=123=2+17+52+52$ holds. There are $3+2+1=6=\frac12(9+3)$ multiplications.

*Proof.* The array holds $u$ in a half-expanded form, and the proof tracks that form: for $0\le k\le n$, after $k$ passes, $u(x)=\sum_{j<k}v_j(x-x_0)^j+(x-x_0)^kW_k(x)$ with $W_k(x)=\sum_{j\ge k}v_jx^{j-k}$. For $k=0$ it says $u=W_0$. Assume it for $k$. The polynomial $W_k$ has coefficients $w_i=v_{k+i}$ for $0\le i\le n-k$. The assignments of pass $k$, in the order $j=n-1,\dots,k$, are the recurrence $b_i=w_i+x_0b_{i+1}$ for $i=n-k-1,\dots,0$ with $b_{n-k}=w_{n-k}$. This recurrence is synthetic division: $W_k=(x-x_0)W_{k+1}+b_0$, where $W_{k+1}$ has the coefficients $b_1,\dots,b_{n-k}$ in positions $k+1,\dots,n$ of $v$, and $b_0$ sits in position $k$. Substituting into the invariant gives it for $k+1$. For $k=n$ the invariant says $u(x)=\sum_{j<n}v_j(x-x_0)^j+v_n(x-x_0)^n$, so $u(x+x_0)=\sum_jv_jx^j$. Pass $k$ makes $n-k$ assignments, each with 1 multiplication and 1 addition, so the totals are $\sum_{k=0}^{n-1}(n-k)=\frac12(n^2+n)$.

**Theorem C4.4.6.4.6 (scaling to the case $x_0=1$, Shaw and Traub, TAOCP text after eq. 4.6.4-(8)).** Let $x_0\ne0$ in a field. Compute $x_0^2,\dots,x_0^n$. Set $v_j=u_jx_0^j$. Run the loop of Theorem C4.4.6.4.5 with $x_0=1$. Divide $v_j$ by $x_0^j$ for $0<j<n$. The result is the coefficient array of $u(x+x_0)$, with $v_n=u_n$. The cost is $2n-1$ multiplications, $n-1$ divisions and $\frac12(n^2+n)$ additions.

Node: 4.6.4-thm-shaw-traub · Lean: not yet stated

The loop of Theorem C4.4.6.4.5 does its work with additions alone when $x_0=1$, and the scaling pays for this with powers of $x_0$ and divisions. Exercise 4.6.4-6 asks how to compute only about half as many powers.

The cubic of the last example, shifted again by $3$, shows where the multiplications go. Take $u=2x^3-x^2+4x-5$ and $x_0=3$. The powers $9$ and $27$ cost 2 multiplications. The scaled coefficients $u_jx_0^j$ are $(-5,12,-9,54)$, with 3 more multiplications. The loop with $x_0=1$ gives $(52,156,153,54)$ with additions only. The divisions by $3$ and $9$ give $(52,52,17,2)$, the array of the shift in Theorem C4.4.6.4.5. The total is $5=2\cdot3-1$ multiplications and $2=3-1$ divisions.

*Proof.* Scaling turns the shift by $x_0$ into the shift by $1$. The polynomial $v(x)=\sum u_jx_0^jx^j$ equals $u(x_0x)$. The loop with $x_0=1$ changes it to $v(x+1)=u(x_0x+x_0)$. Replacing $x$ by $x/x_0$ in $u(x_0x+x_0)$ gives $u(x+x_0)$, whose coefficient of $x^j$ is the coefficient of $x^j$ in $u(x_0x+x_0)$ divided by $x_0^j$. The leading coefficient after the loop is $u_nx_0^n$, so its division returns $u_n$ and is not needed. The powers $x_0^2,\dots,x_0^n$ cost $n-1$ multiplications and the products $u_jx_0^j$ for $1\le j\le n$ cost $n$ more.

Preparing the coefficients is the next step. A polynomial of degree 4 can be rewritten so that its evaluation needs one multiplication fewer than Horner's rule.

**Theorem C4.4.6.4.7 (a fourth-degree scheme with 3 multiplications, TAOCP eqs. 4.6.4-(9) and (10)).** Let $u(x)=u_4x^4+\dots+u_0$ with $u_4\ne0$. Put $\alpha_0=\frac12(u_3/u_4-1)$, $\beta=u_2/u_4-\alpha_0(\alpha_0+1)$, $\alpha_1=u_1/u_4-\alpha_0\beta$, $\alpha_2=\beta-2\alpha_1$, $\alpha_3=u_0/u_4-\alpha_1(\alpha_1+\alpha_2)$ and $\alpha_4=u_4$. Then $y=(x+\alpha_0)x+\alpha_1$ and $u(x)=((y+x+\alpha_2)y+\alpha_3)\alpha_4$ for all $x$. The scheme uses 3 multiplications and 5 additions.

Node: 4.6.4-(9) · Lean: not yet stated

Horner's rule uses 4 multiplications and 4 additions, so the scheme trades a multiplication for an addition. It must keep $y$ while it runs, which matters on a machine with one accumulator. The division by $u_4$ can be unstable when $u_4$ is small, and the substitution $x\to|u_4|^{1/4}x$ is the usual remedy. Exercise 4.6.4-18 asks for the formulas of a variant.

A quartic with integer parameters, checked at $x=3$, shows the scheme at work. Let $u=2x^4+6x^3+2x^2-6x-2$. Then $\alpha_0=\frac12(3-1)=1$, $\beta=1-1\cdot2=-1$, $\alpha_1=-3-1\cdot(-1)=-2$, $\alpha_2=-1+4=3$, $\alpha_3=-1-(-2)(-2+3)=1$ and $\alpha_4=2$. At $x=3$: $y=(3+1)\cdot3-2=10$ and $u(3)=((10+3+3)\cdot10+1)\cdot2=322$. Horner's rule gives $322$ also, with 4 multiplications.

*Proof.* The parameters are found by matching coefficients from the top down, and each equation fixes one new parameter. Expand the right side with $\alpha_4=u_4$ divided out: $y^2=x^4+2\alpha_0x^3+(\alpha_0^2+2\alpha_1)x^2+2\alpha_0\alpha_1x+\alpha_1^2$ and $(x+\alpha_2)y=x^3+(\alpha_0+\alpha_2)x^2+(\alpha_1+\alpha_0\alpha_2)x+\alpha_1\alpha_2$. The sum $y^2+(x+\alpha_2)y+\alpha_3$ has the coefficient $2\alpha_0+1$ of $x^3$, $\alpha_0^2+\alpha_0+2\alpha_1+\alpha_2$ of $x^2$, $2\alpha_0\alpha_1+\alpha_1+\alpha_0\alpha_2$ of $x$ and $\alpha_1^2+\alpha_1\alpha_2+\alpha_3$ of $x^0$. Equating these to $u_3/u_4,\dots,u_0/u_4$ gives $\alpha_0=\frac12(u_3/u_4-1)$; then $2\alpha_1+\alpha_2=u_2/u_4-\alpha_0(\alpha_0+1)=\beta$; then the $x$ coefficient reads $\alpha_1+\alpha_0(2\alpha_1+\alpha_2)=\alpha_1+\alpha_0\beta$, which fixes $\alpha_1$, and $\alpha_2=\beta-2\alpha_1$; the last equation fixes $\alpha_3$. The cost: $y$ takes 1 multiplication and 2 additions; $y+x+\alpha_2$ takes 2 additions; the two products take 2 multiplications; $+\alpha_3$ takes 1 addition. In total 3 multiplications and 5 additions.

Degree 6 allows a larger saving, at the price of one root of a cubic equation.

**Theorem C4.4.6.4.8 (a sixth-degree scheme with 4 multiplications, TAOCP eqs. 4.6.4-(12) to (14)).** Let $u(x)=x^6+u_5x^5+\dots+u_0$ be monic. Put $\beta_1=(u_5-1)/2$, $\beta_2=u_4-\beta_1(\beta_1+1)$, $\beta_3=u_3-\beta_1\beta_2$, $\beta_4=\beta_1-\beta_2$, $\beta_5=u_2-\beta_1\beta_3$. Let $\beta_6$ be a real root of $2y^3+(2\beta_4-\beta_2+1)y^2+(2\beta_5-\beta_2\beta_4-\beta_3)y+(u_1-\beta_2\beta_5)=0$, and put $\beta_7=\beta_6^2+\beta_4\beta_6+\beta_5$ and $\beta_8=\beta_3-\beta_6-\beta_7$. Then $\alpha_0=\beta_2-2\beta_6$, $\alpha_2=\beta_1-\alpha_0$, $\alpha_1=\beta_6-\alpha_0\alpha_2$, $\alpha_3=\beta_7-\alpha_1\alpha_2$, $\alpha_4=\beta_8-\beta_7-\alpha_1$, $\alpha_5=u_0-\beta_7\beta_8$, and $z=(x+\alpha_0)x+\alpha_1$, $w=(x+\alpha_2)z+\alpha_3$, $u(x)=(w+z+\alpha_4)w+\alpha_5$. The scheme uses 3 multiplications and 7 additions. For a general leading coefficient $u_6\ne0$, divide $u$ by $u_6$ first and multiply the result by $u_6$ at the end, which makes 4 multiplications.

Node: 4.6.4-(12) · Lean: not yet stated

Horner's rule needs 6 multiplications for a general $u_6$ and 5 for a monic $u$, so the scheme saves two. The cubic always has a real root, since a real cubic polynomial changes sign, but the root need not be rational, and the preparation may then need a numerical root finder. Each real root gives a scheme, and the schemes can differ in accuracy.

Here the cubic factors, so the preparation can be done in integers. Let $u=x^6+9x^5+23x^4+3x^3-43x^2-15x+22$. Then $\beta_1=4$, $\beta_2=3$, $\beta_3=-9$, $\beta_4=1$, $\beta_5=-7$, and the cubic is $2y^3+0y^2-8y+6=0$, that is $2(y-1)(y^2+y-3)=0$. Take $\beta_6=1$. Then $\beta_7=1+1-7=-5$ and $\beta_8=-9-1+5=-5$. So $\alpha_0=1$, $\alpha_2=3$, $\alpha_1=1-3=-2$, $\alpha_3=-5+6=1$, $\alpha_4=-5+5+2=2$ and $\alpha_5=22-25=-3$. The scheme is $z=(x+1)x-2$, $w=(x+3)z+1$, $u=(w+z+2)w-3$. At $x=2$: $z=4$, $w=21$, $u=(21+4+2)\cdot21-3=564$, and direct evaluation of $u(2)$ gives $64+288+368+24-172-30+22=564$.

*Proof.* The parameters are fixed so that every coefficient of the product but one matches by construction, and the cubic is the condition on the one that remains. The formulas for $\alpha_2$, $\alpha_1$ and $\alpha_3$ say $\alpha_0+\alpha_2=\beta_1$, $\alpha_1+\alpha_0\alpha_2=\beta_6$ and $\alpha_1\alpha_2+\alpha_3=\beta_7$. Expanding $(x+\alpha_2)(x^2+\alpha_0x+\alpha_1)+\alpha_3$ therefore gives $w=x^3+\beta_1x^2+\beta_6x+\beta_7$. Adding $z$ and $\alpha_4=\beta_8-\beta_7-\alpha_1$ gives $v=w+z+\alpha_4=x^3+(\beta_1+1)x^2+(\beta_6+\alpha_0)x+\beta_8$, and $\beta_6+\alpha_0=\beta_2-\beta_6$. The scheme computes $vw+\alpha_5$, a monic polynomial of degree 6. Its coefficients, from the top, are these. For $x^5$: $2\beta_1+1=u_5$. For $x^4$: $\beta_1(\beta_1+1)+2\beta_6+\alpha_0=\beta_1(\beta_1+1)+\beta_2=u_4$. For $x^3$: $\beta_7+\beta_8+\beta_1(\beta_2-\beta_6)+(\beta_1+1)\beta_6=\beta_3+\beta_1\beta_2=u_3$, since $\beta_7+\beta_8=\beta_3-\beta_6$. For $x^2$: $\beta_1(\beta_7+\beta_8)+\beta_6(\beta_2-\beta_6)+\beta_7=\beta_1\beta_3+\beta_6(\beta_2-\beta_1+\beta_4)+\beta_5$ after inserting $\beta_7=\beta_6^2+\beta_4\beta_6+\beta_5$, and this is $\beta_1\beta_3+\beta_5=u_2$ because $\beta_4=\beta_1-\beta_2$. For $x^1$: $\beta_6\beta_8+\beta_7(\beta_2-\beta_6)=\beta_3\beta_6-\beta_6^2+(\beta_2-2\beta_6)\beta_7$, which expands to $-2\beta_6^3+(\beta_2-2\beta_4-1)\beta_6^2+(\beta_3+\beta_2\beta_4-2\beta_5)\beta_6+\beta_2\beta_5$. This equals $u_1$ exactly when $\beta_6$ is a root of the cubic. For $x^0$: $\beta_7\beta_8+\alpha_5=u_0$. So the scheme gives $u$. The multiplications are $(x+\alpha_0)x$, $(x+\alpha_2)z$ and $vw$. The additions are $x+\alpha_0$, $+\alpha_1$, $x+\alpha_2$, $+\alpha_3$, $w+z$, $+\alpha_4$ and $+\alpha_5$.

**Theorem C4.4.6.4.9 (Pan's sixth-degree scheme, TAOCP eqs. 4.6.4-(16) to (19)).** Let $u(x)=x^6+u_5x^5+\dots+u_0$ be monic. Put $\alpha_0=u_5/3$ and $\alpha_1=\dfrac{u_1-\alpha_0u_2+\alpha_0^2u_3-\alpha_0^3u_4+2\alpha_0^5}{u_3-2\alpha_0u_4+5\alpha_0^3}$, which needs the denominator to be nonzero. Then $\beta_1=2\alpha_0$, $\beta_2=u_4-\alpha_0\beta_1-\alpha_1$, $\beta_3=u_3-\alpha_0\beta_2-\alpha_1\beta_1$, $\beta_4=u_2-\alpha_0\beta_3-\alpha_1\beta_2$, $\alpha_3=\frac12\big(\beta_3-(\alpha_0-1)\beta_2+(\alpha_0-1)(\alpha_0^2-1)\big)-\alpha_1$, $\alpha_2=\beta_2-(\alpha_0^2-1)-\alpha_3-2\alpha_1$, $\alpha_4=\beta_4-(\alpha_2+\alpha_1)(\alpha_3+\alpha_1)$, $\alpha_5=u_0-\alpha_1\beta_4$, and $z=(x+\alpha_0)x+\alpha_1$, $w=z+x+\alpha_2$, $u(x)=((z-x+\alpha_3)w+\alpha_4)z+\alpha_5$. The scheme uses 3 multiplications and 8 additions, and 4 multiplications when a general $u_6\ne0$ is first divided out and multiplied back at the end. The denominator of $\alpha_1$ is nonzero exactly when $27u_3-18u_4u_5+5u_5^3\ne0$.

Node: 4.6.4-(16) · Lean: not yet stated

The scheme costs one addition more than the one before it and uses only rational operations, which suits arithmetic modulo a number, where there may be no real root. The denominator of $\alpha_1$ must also stay away from 0 for numerical reasons.

With $u_5=3$ every parameter of this polynomial turns out to be an integer. Let $u=x^6+3x^5+10x^4+20x^3+25x^2+23x+10$. Then $\alpha_0=1$, the denominator is $20-20+5=5$ and the numerator is $23-25+20-10+2=10$, so $\alpha_1=2$. Next $\beta_1=2$, $\beta_2=10-2-2=6$, $\beta_3=20-6-4=10$, $\beta_4=25-10-12=3$. Then $\alpha_3=\frac12(10-0+0)-2=3$, $\alpha_2=6-0-3-4=-1$, $\alpha_4=3-(1)(5)=-2$, $\alpha_5=10-6=4$. The scheme is $z=(x+1)x+2$, $w=z+x-1$, $u=((z-x+3)w-2)z+4$. At $x=2$: $z=8$, $w=9$, $u=(8-2+3)\cdot9-2=79$, then $79\cdot8+4=636$, and direct evaluation gives $64+96+160+160+100+46+10=636$. The quantity $27u_3-18u_4u_5+5u_5^3$ is $540-540+135=135\ne0$.

*Proof.* The idea is to divide $u$ by $z=x^2+\alpha_0x+\alpha_1$ and to show that the quotient has the form that the scheme builds, once $\alpha_1$ makes the remainder constant. The recurrences for $\beta_2,\beta_3,\beta_4$ are the steps of the division of $u$ by $z$. The quotient is $Q=x^4+\beta_1x^3+\beta_2x^2+\beta_3x+\beta_4$, because its $x^3$ coefficient is $u_5-\alpha_0=2\alpha_0=\beta_1$ when $\alpha_0=u_5/3$. The remainder is $(u_1-\alpha_0\beta_4-\alpha_1\beta_3)x+(u_0-\alpha_1\beta_4)$. In the coefficient of $x$, the parameter $\alpha_1$ enters $\beta_3$ with the factor $\alpha_0-\beta_1=-\alpha_0$ and $\beta_4$ with the term $+\alpha_1^2$, so the terms in $\alpha_1^2$ cancel. Expanding the rest gives the coefficient $N-\alpha_1D$, where $N$ and $D$ are the numerator and the denominator in the formula for $\alpha_1$. So that formula makes the remainder the constant $\alpha_5=u_0-\alpha_1\beta_4$, and $u=Qz+\alpha_5$. Also $27D=27u_3-18u_4u_5+5u_5^3$, which gives the condition on the denominator. The scheme computes $Q'z+\alpha_5$ with $Q'=(z-x+\alpha_3)(z+x+\alpha_2)+\alpha_4$. Expanding and replacing $x^2$ by $z-\alpha_0x-\alpha_1$ gives $Q'=z^2+(\alpha_2+\alpha_3-1)z+(\alpha_0+\alpha_3-\alpha_2)x+(\alpha_1+\alpha_2\alpha_3+\alpha_4)$. On the other side $Q-z^2=(\beta_2-\alpha_0^2-2\alpha_1)x^2+(\beta_3-2\alpha_0\alpha_1)x+(\beta_4-\alpha_1^2)$, with no $x^3$ term because $\beta_1=2\alpha_0$. Writing it in the same form $cz+dx+e$ gives $c=\beta_2-\alpha_0^2-2\alpha_1$, $d=\beta_3-\alpha_0\beta_2+\alpha_0^3$ and $e=\beta_4-\alpha_1^2-\alpha_1c$. So $Q'=Q$ when $\alpha_2+\alpha_3=\beta_2-(\alpha_0^2-1)-2\alpha_1$, $\alpha_0+\alpha_3-\alpha_2=\beta_3-\alpha_0\beta_2+\alpha_0^3$ and $\alpha_1+\alpha_2\alpha_3+\alpha_4=e$. Adding the first two equations and using $\alpha_0^3-\alpha_0^2-\alpha_0+1=(\alpha_0-1)(\alpha_0^2-1)$ gives the formula for $\alpha_3$. The first equation then gives $\alpha_2$. The third, with $c=\alpha_2+\alpha_3-1$, reads $\alpha_4=\beta_4-\alpha_1^2-\alpha_1(\alpha_2+\alpha_3)-\alpha_2\alpha_3=\beta_4-(\alpha_2+\alpha_1)(\alpha_3+\alpha_1)$. The multiplications are $(x+\alpha_0)x$, $(z-x+\alpha_3)w$ and the product by $z$. The additions are $x+\alpha_0$, $+\alpha_1$, $z+x$, $+\alpha_2$, $z-x$, $+\alpha_3$, $+\alpha_4$ and $+\alpha_5$.

These schemes are instances of one family, which halves the number of multiplications of Horner's rule for every degree.

**Theorem C4.4.6.4.10 (a scheme with $\lfloor n/2\rfloor+2$ multiplications for every degree, Theorem 4.6.4E).** Let $u$ be a real polynomial of degree $n\ge3$ and $m=\lceil n/2\rceil-1$. There are real numbers $c$, $\alpha_1,\dots,\alpha_m$ and $\beta_0,\dots,\beta_m$ (and $\alpha_0$ when $n$ is even) with $y=x+c$, $w=y^2$ and $$z=\begin{cases}(u_ny+\alpha_0)y+\beta_0,&n\text{ even},\\u_ny+\beta_0,&n\text{ odd},\end{cases}\qquad u(x)=\big(\cdots((z(w-\alpha_1)+\beta_1)(w-\alpha_2)+\beta_2)\cdots\big)(w-\alpha_m)+\beta_m.$$ For a fixed $c$, put $p(y)=u(y-c)=a_ny^n+\dots+a_0$ and $q(t)=a_{2m+1}t^m+a_{2m-1}t^{m-1}+\dots+a_1$. The parameters $\alpha_k,\beta_k$ exist for this $c$ if and only if $q(t)=a_{2m+1}(t-\alpha_1)\cdots(t-\alpha_m)$ with real $\alpha_k$.

Node: Theorem 4.6.4E · Lean: not yet stated

The lower bound proved below is $\lfloor n/2\rfloor+1$ multiplications, so the scheme is within one multiplication of the best possible. The proof shows when the parameters exist, which is the criterion, and then why a suitable shift $c$ always exists, which is a theorem of Eve that Exercise 4.6.4-23 leaves to the reader and that is cited here. The shift moves the roots of $u$ so that almost all of them have a nonnegative real part.

A polynomial with real roots lets the criterion be checked by hand. Let $u=(x+1)(x+2)(x+3)(x+4)(x+6)=x^5+16x^4+95x^3+260x^2+324x+144$ and $c=4$. Here $n=5$, $m=2$ and $p(y)=u(y-4)=y^5-4y^4-y^3+16y^2-12y$. All five roots of $p$ are $3,2,1,0,-2$, so four of them have a nonnegative real part. The odd coefficients $a_5,a_3,a_1=1,-1,-12$ give $q(t)=t^2-t-12=(t-4)(t+3)$. Take $\alpha_1=-3$ and $\alpha_2=4$. Divide $p$ by $y^2-4$: the remainder is $0$, so $\beta_2=0$. The quotient divided by $y^2+3$ leaves the remainder $12=\beta_1$ and the quotient $y-4$, which gives $\beta_0=-4$. The scheme is $y=x+4$, $w=y^2$, $z=y-4$ and $u=(z(w+3)+12)(w-4)$. At $x=2$: $y=6$, $w=36$, $z=2$, $(2\cdot39+12)\cdot32=2880$, and $u(2)=3\cdot4\cdot5\cdot6\cdot8=2880$. The scheme has 3 multiplications (the product $u_5y$ is trivial since $u_5=1$; in general there are 4) and 5 additions. The other order $\alpha_1=4$, $\alpha_2=-3$ gives $\beta_2=-84\ne0$, so the order of the roots matters if one wants $\beta_2=0$. Exercise 4.6.4-24 asks for such parameters for another polynomial.

*Proof.* The criterion comes from dividing $p$ by $y^2-\alpha$ again and again: the remainder is a constant exactly when the odd part of $p$ vanishes at $\alpha$. Take the division of $p(y)$ by $y^2-\alpha$. Since $y^{2j+1}\equiv\alpha^jy$ and $y^{2j}\equiv\alpha^j$ modulo $y^2-\alpha$, the remainder is $\sum_ja_{2j}\alpha^j+y\sum_ja_{2j+1}\alpha^j$. It is a constant exactly when $q(\alpha)=0$. In that case $p=p_1(y^2-\alpha)+\beta$ with a constant $\beta$. If $b_k$ are the coefficients of $p_1$, then $a_{2j+1}=b_{2j-1}-\alpha b_{2j+1}$, so $q(t)=(t-\alpha)q_1(t)$ where $q_1(t)=\sum_jb_{2j+1}t^j$ is the polynomial of $p_1$ in the same sense. So the division can be repeated with the next root of $q_1$. After $m$ divisions the quotient $p_m$ has degree $1$ for odd $n$, that is $a_ny+\beta_0$, and degree $2$ for even $n$, that is $a_ny^2+\alpha_0'y+\beta_0$. In the even case the middle coefficient is the parameter $\alpha_0$ of $z$. Reading the divisions backwards gives the scheme. Conversely a scheme gives $q=a_{2m+1}\prod(t-\alpha_k)$ by the same computation. This proves the criterion. If $q$ is identically zero, which can happen only for even $n$, the criterion holds with any real $\alpha_k$. The existence of a good shift $c$ rests on a theorem of Eve, which is Exercise 4.6.4-23 and is not proved here: if $p$ has at least $n-1$ roots whose real parts are all nonnegative (or all nonpositive), then $q$ is identically zero or has only real roots. The roots of $p$ are the roots of $u$ moved right by $c$. So every $c$ at least as large as minus the second smallest real part of a root of $u$ gives $p$ at least $n-1$ roots with a nonnegative real part. For odd $n$ the leading coefficient of $q$ is $a_n=u_n\ne0$, so $q$ has degree $m$ and all its roots are real, and the criterion holds. For even $n$ the leading coefficient of $q$ is $a_{n-1}=u_{n-1}-ncu_n$. It vanishes for exactly one value of $c$, so a large $c$ can avoid that value. Then $q$ has degree $m$ and only real roots, and the criterion holds again. The shift $c$ can also be chosen so that $\beta_m=0$, as in the example above.

To prove that no scheme does much better, schemes need a form that can be counted. A polynomial chain is a straight-line program in which the coefficients of the polynomial are not inputs but are produced from free parameters.

**Definition C4.4.6.4.11 (polynomial chain, result set, degrees of freedom, TAOCP eqs. 4.6.4-(24) to (26)).** A polynomial chain is a sequence $\lambda_0=x,\lambda_1,\dots,\lambda_r=u(x)$. Each step $i\ge1$ is either a chain step $\lambda_i=(\pm\lambda_j)\circ\lambda_k$ with $0\le j,k<i$, or a parameter step $\lambda_i=\alpha_j\circ\lambda_k$ with $0\le k<i$. The sign $\circ$ is one of $+$, $-$, $\times$. Each parameter step uses a new parameter, so $s$ parameter steps use $\alpha_1,\dots,\alpha_s$ in this order. By induction every $\lambda_i$ is a polynomial in $x$ whose coefficients are integer polynomials in the parameters, so $u(x)=q_nx^n+\dots+q_0$. The result set $R$ is the set of all vectors $(q_n,\dots,q_0)$ in $\mathbb R^{n+1}$ that arise when $\alpha_1,\dots,\alpha_s$ range over $\mathbb R$. The set $R$ has at most $t$ degrees of freedom if, for every choice of $t+1$ distinct indices $j_0,\dots,j_t$, there is a nonzero polynomial $f$ with integer coefficients in $t+1$ variables and $f(q_{j_0},\dots,q_{j_t})=0$ for all vectors in $R$. A chain has at most $t$ degrees of freedom if its result set has. A chain computes $u$ if the coefficient vector of $u$ is in $R$.

Node: 4.6.4-def-chain · Lean: not yet stated

A multiplication whose two factors both depend on earlier steps is a chain multiplication, and a multiplication $\alpha_j\times\lambda_k$ is a parameter multiplication. The number of degrees of freedom is a form of dimension that needs no topology: if every set of $t+1$ coordinates of $R$ satisfies a polynomial equation, then $R$ cannot fill a $(t+1)$-dimensional part of space. In particular a chain with at most $n$ degrees of freedom cannot compute all polynomials of degree $n$, as Exercise 4.6.4-27 shows.

A short chain for the quadratics shows how a result set is read off. The chain $\lambda_1=\alpha_1+x$, $\lambda_2=\lambda_1\times\lambda_1$, $\lambda_3=\alpha_2\times\lambda_2$, $\lambda_4=\alpha_3+\lambda_3$ has $s=3$ parameters and computes $u=\alpha_2(x+\alpha_1)^2+\alpha_3=\alpha_2x^2+2\alpha_1\alpha_2x+(\alpha_1^2\alpha_2+\alpha_3)$. So $q_2=\alpha_2$, $q_1=2\alpha_1\alpha_2$ and $q_0=\alpha_1^2\alpha_2+\alpha_3$. Every vector with $q_2\ne0$ is reached: take $\alpha_2=q_2$, $\alpha_1=q_1/(2q_2)$ and $\alpha_3=q_0-\alpha_1^2\alpha_2$. The vectors with $q_2=0$ that are reached are those with $q_1=0$. So $R$ has 3 degrees of freedom and the chain computes every quadratic polynomial. The chain behind Theorem E for odd $n$ shows what the counts look like in general: $\lambda_1=\alpha_1+x$, $\lambda_2=\lambda_1\times\lambda_1$, $\lambda_3=\alpha_2\times\lambda_1$, then for $1\le i<n/2$ the steps $\lambda_{1+3i}=\alpha_{1+2i}+\lambda_{3i}$, $\lambda_{2+3i}=\alpha_{2+2i}+\lambda_2$ and $\lambda_{3+3i}=\lambda_{1+3i}\times\lambda_{2+3i}$. It has $\lfloor n/2\rfloor+2$ multiplications (one of them, $\lambda_3$, is a parameter multiplication), $n$ additions and $n+1$ parameters. For $n=5$ the multiplications are $\lambda_2,\lambda_3,\lambda_6,\lambda_9$, which is $4=\lfloor5/2\rfloor+2$.

The lower bounds rest on one fact about polynomial maps: they cannot raise dimension.

**Lemma C4.4.6.4.12 (parameters bound the freedom, TAOCP text before Theorem M, proof in Exercise 4.6.4-28).** Let $f_0,\dots,f_s$ be polynomials with integer coefficients in $s$ variables $\alpha_1,\dots,\alpha_s$. Then there is a nonzero polynomial $g$ with integer coefficients in $s+1$ variables such that $g(f_0(\alpha),\dots,f_s(\alpha))=0$ for all real $\alpha$. So a chain with $s$ parameter steps has at most $s$ degrees of freedom.

Node: 4.6.4-lem-params · Lean: not yet stated

Polynomial maps cannot raise dimension: $s$ real numbers cannot give $s+1$ independent polynomial values. Without the polynomial condition the lemma is false, because there are continuous maps of a line onto a plane. The proof below counts monomials, and this is also what Exercise 4.6.4-28 asks for.

For $s=1$ the relation can be seen at once. Take $f_0=\alpha$ and $f_1=\alpha^2$. Then $g(y_0,y_1)=y_1-y_0^2$ is a nonzero polynomial with $g(f_0,f_1)=0$. For $s=2$ and $(f_0,f_1,f_2)=(\alpha_1,\alpha_2,\alpha_1\alpha_2)$ the polynomial $y_2-y_0y_1$ works.

*Proof.* The monomials in $y_0,\dots,y_s$ of degree at most $d$ number about $d^{s+1}$, but the polynomials in $\alpha_1,\dots,\alpha_s$ that they turn into live in a space of dimension about $d^s$, so for large $d$ a dependence must exist. Let $D\ge1$ bound the degrees of all $f_i$. For an integer $d\ge1$, consider the monomials $y_0^{e_0}\cdots y_s^{e_s}$ with $e_0+\dots+e_s\le d$. There are $\binom{d+s+1}{s+1}$ of them, a polynomial of degree $s+1$ in $d$. Substituting $y_i=f_i(\alpha)$ turns each of them into a polynomial in $\alpha_1,\dots,\alpha_s$ of degree at most $dD$. These lie in the rational vector space of polynomials of degree at most $dD$ in $s$ variables, whose dimension $\binom{dD+s}{s}$ is a polynomial of degree $s$ in $d$. For large $d$ the first number exceeds the second, so the substituted monomials are linearly dependent over $\mathbb Q$. A nontrivial dependence, multiplied by a common denominator, is a nonzero integer polynomial $g$ with $g(f_0,\dots,f_s)=0$ as a polynomial, and so for all real $\alpha$. For a chain with $s$ parameter steps, any $s+1$ of the coefficients $q_j$ are integer polynomials in $\alpha_1,\dots,\alpha_s$, which gives the second sentence.

Special parameter values, such as zeros, will have to be treated as separate cases, and the next lemma says that finitely many cases cost nothing.

**Lemma C4.4.6.4.13 (a finite union keeps the freedom, TAOCP Exercise 4.6.4-29).** If each of $R_1,\dots,R_m\subseteq\mathbb R^{n+1}$ has at most $t$ degrees of freedom, then $R_1\cup\dots\cup R_m$ has at most $t$ degrees of freedom.

Node: 4.6.4-lem-union · Lean: not yet stated

The proof of Theorem A below sets aside the parameter values that would make a division by zero, and this lemma lets it add the cases back at no cost in freedom.

Two coordinate lines of the plane are the simplest instance. The sets $R_1=\{(q_1,q_0):q_1=0\}$ and $R_2=\{(q_1,q_0):q_0=0\}$ of $\mathbb R^2$ have at most 1 degree of freedom (the polynomials $q_1$ and $q_0$ vanish on them). Their union has at most 1 as well: the product $q_1q_0$ is a nonzero polynomial that vanishes on it.

*Proof.* A polynomial that vanishes on each piece can be multiplied into one that vanishes on the union. Fix $t+1$ distinct indices. For each $i$ there is a nonzero integer polynomial $f_i$ in $t+1$ variables that vanishes on the chosen coordinates of every vector of $R_i$. The product $f_1\cdots f_m$ is nonzero, because a ring of polynomials over $\mathbb Z$ has no zero divisors, and it vanishes on the chosen coordinates of every vector of the union.

The first bound ties the freedom of a chain to its number of multiplications.

**Theorem C4.4.6.4.14 (Motzkin, multiplications bound the freedom, TAOCP Theorem M).** A polynomial chain with $m>0$ multiplications has at most $2m$ degrees of freedom.

Node: Theorem 4.6.4M · Lean: not yet stated

Both kinds of multiplication count. Between multiplications the chain is linear, so each multiplication takes two linear forms as input, and the chain has $2m+1$ linear forms in all, two for each multiplication and one for the output. A linear form in the parameters is one new real number, so $2m+1$ numbers control the output, and the proof below gives exactly the bound $2m+1$. The sharper bound $2m$ for $m>0$ is Exercise 4.6.4-30; it rests on the remark that the first chain multiplication and each parameter multiplication bring in only one new number. It is cited here and not proved.

The first chain of Definition C4.4.6.4.11 shows how loose the bound $2m+1$ can be. It has $m=2$ multiplications. Its linear forms are $S_1=S_2=\alpha_1+x$, $S_3=\alpha_2$, $S_4=\mu_1$ and $S_5=\alpha_3+\mu_2$, with $\mu_1=S_1S_2$ and $\mu_2=S_3S_4$. Here $T_1=T_2=x$, $\beta_1=\beta_2=\alpha_1$, $T_3=0$, $\beta_3=\alpha_2$, $T_4=\mu_1$, $\beta_4=0$, $T_5=\mu_2$, $\beta_5=\alpha_3$. The theorem gives at most 4 degrees of freedom, while the exact value is 3, as the example above shows. The sharper bound of Exercise 4.6.4-30 is $2m_c+m_p+\delta_{0,m_c}=2\cdot1+1+0=3$ with $m_c=1$ chain multiplication and $m_p=1$ parameter multiplication.

*Proof.* The proof gives the bound $2m+1$, by showing that the chain depends on its parameters only through the parameter parts of $2m+1$ linear forms. Let $\mu_1,\dots,\mu_m$ be the multiplication steps in order. A step that is not a multiplication adds or subtracts earlier values, or adds a parameter to an earlier value. So by induction every value of the chain is an integer combination of $x$, the $\mu_i$ with smaller index and the parameters. A multiplication step has two factors, and each factor is of this form. Write $\mu_i=S_{2i-1}\times S_{2i}$ and $u=S_{2m+1}$. Split each $S_j=T_j+\beta_j$, where $T_j$ is an integer combination of $x$ and of the $\mu$ and $\beta_j$ is an integer combination of the parameters. For a parameter multiplication $\alpha\times\lambda_k$ one factor is $\alpha$ and has $T=0$. By induction on $i$, $\mu_i$ is a polynomial with integer coefficients in $x$ and $\beta_1,\dots,\beta_{2i}$. So $u$ is a polynomial in $x$ and $\beta_1,\dots,\beta_{2m+1}$ with integer coefficients, and every coefficient $q_j$ is an integer polynomial in $\beta_1,\dots,\beta_{2m+1}$. The $\beta_j$ are linear in the parameters, so $R$ lies in the set of vectors obtained when the $\beta_j$ range freely over $\mathbb R$. By Lemma C4.4.6.4.12 this set has at most $2m+1$ degrees of freedom, and so has $R$.

Additions bound the freedom as well, by an argument that turns the chain inside out.

**Theorem C4.4.6.4.15 (Belaga, additions bound the freedom, TAOCP Theorem A).** A polynomial chain with $q$ additions and subtractions has at most $q+1$ degrees of freedom.

Node: Theorem 4.6.4A · Lean: not yet stated

The proof reverses the roles: the additions become the gates, and the products between them are monomials in the parameters, which can be collected and divided out. Each addition contributes one ratio of two parameter monomials, and the last monomial contributes one more number. A parameter that is zero would break a division, and the union lemma takes care of those cases.

A chain with two additions shows how the ratios arise. Take the chain $\lambda_1=\alpha_1\times x$, $\lambda_2=\lambda_1+x$, $\lambda_3=\alpha_2\times\lambda_2$, $\lambda_4=\lambda_3+x$. It has $q=2$ additions. It computes $u=(\alpha_1\alpha_2+\alpha_2+1)x$. The operands of the first addition are $T_1=\alpha_1x$ and $T_2=x$, so $A_1=\alpha_1$, $A_2=1$, $\beta_1=A_2/A_1=1/\alpha_1$, and $\lambda_2=\alpha_1(x+\beta_1x)$. Replace $\lambda_2$ by $\kappa_1=x+\beta_1x$. The operands of the second addition are $T_3=\alpha_2\alpha_1\kappa_1$ and $T_4=x$, so $A_3=\alpha_1\alpha_2$ and $\beta_2=1/(\alpha_1\alpha_2)$, and $\lambda_4=A_3(\kappa_1+\beta_2x)$. With $\beta_3=A_3=\alpha_1\alpha_2$ one gets $u=\beta_3(x+\beta_1x+\beta_2x)$. For $\alpha_1=2$, $\alpha_2=3$ the three values are $\beta_1=\frac12$, $\beta_2=\frac16$, $\beta_3=6$ and both formulas give $u=10x$.

*Proof.* The proof is by induction on $q$. Collecting monomials turns each addition into a ratio of two monomials, which is one free number, and the case of a vanishing coefficient is set aside with the union lemma. Call a monomial any product of $\pm1$, of $x$, of parameters and of the values of addition steps. Let $\kappa_1,\dots,\kappa_q$ be the addition and subtraction steps in order, counting the parameter steps $\alpha_j+\lambda_k$ and $\alpha_j-\lambda_k$ among them. Between two such steps the chain only multiplies, so every value of the chain is a monomial, and the sign of a step $(-\lambda_j)\circ\lambda_k$ goes into the factor $\pm1$. So $\kappa_i=T_{2i-1}\pm T_{2i}$ with monomials $T_j$, and the result is a monomial $u=T_{2q+1}$. Write $T_j=A_jB_j$, where $A_j$ collects the factor $\pm1$ and the parameters and $B_j$ collects the powers of $x$ and of the $\kappa$. For $q=0$ the result is $\pm$ a product of parameters times a fixed power $x^k$. Then $q_iq_j=0$ on $R$ for all $i\ne j$, so $R$ has at most 1 degree of freedom. Now let $q\ge1$ and split $R$ into the part $R'$ where every $A_{2i-1}$ is nonzero and the parts $R_i$ where $A_{2i-1}=0$. On $R'$, treat $i=1,\dots,q$ in this order. Put $\beta_i=A_{2i}/A_{2i-1}$ and $\kappa_i'=B_{2i-1}\pm\beta_iB_{2i}$, so $\kappa_i=A_{2i-1}\kappa_i'$. Replace $\kappa_i$ by $A_{2i-1}\kappa_i'$ in every later monomial. This moves powers of $A_{2i-1}$ into the later $A_j$, which stay nonzero, and leaves only $x$ and the $\kappa'$ in the later $B_j$. At the end $u=\beta_{q+1}B_{2q+1}$ with $\beta_{q+1}=A_{2q+1}$. By induction on $i$, each $\kappa_i'$ is a polynomial with integer coefficients in $x$ and $\beta_1,\dots,\beta_i$. So every coefficient of $u$ is an integer polynomial in the $q+1$ numbers $\beta_1,\dots,\beta_{q+1}$, and Lemma C4.4.6.4.12 gives at most $q+1$ degrees of freedom for $R'$. On $R_i$ one has $T_{2i-1}=0$, so $\kappa_i=\pm T_{2i}$ and the step $\kappa_i$ can be dropped: each later use of $\kappa_i$ uses the operand of $T_{2i}$ instead. A sign can be moved from one operand to the other of a product, $a+(-b)$ is $a-b$, and $(-a)-b$ is $-(a+b)$. So every later value becomes $\pm$ the value of a chain with $q-1$ additions, and $R_i$ lies in $R''\cup(-R'')$ for the result set $R''$ of that chain. By induction $R''$ has at most $q$ degrees of freedom, and so has $-R''$, since $f(y)$ can be replaced by $f(-y)$. By Lemma C4.4.6.4.13 the union $R'\cup R_1\cup\dots\cup R_q$ has at most $q+1$ degrees of freedom.

The two bounds together limit every scheme that works for all polynomials of one degree.

**Theorem C4.4.6.4.16 (lower bounds for general polynomials, TAOCP Theorem C).** If a polynomial chain computes all polynomials of degree $n\ge2$, then it has at least $\lfloor n/2\rfloor+1$ multiplications and at least $n$ additions and subtractions.

Node: Theorem 4.6.4C · Lean: not yet stated

The theorem concerns polynomials whose coefficients are independent parameters. Computers hold rational numbers, for which it does not apply: by Exercise 4.6.4-42, a polynomial of degree $n$ with integer coefficients can be evaluated with at most $2\lfloor\sqrt n\rfloor$ multiplications if the number of additions does not matter, and rational coefficients reduce to this case after clearing denominators. In practice the bounds describe all reasonable schemes.

The bounds can be compared with known schemes in degrees 4 and 3. For $n=4$ the theorem needs at least $3$ multiplications and $4$ additions. The scheme of the fourth-degree theorem uses 3 multiplications and 5 additions, so the multiplication bound is met. For $n=3$ the bounds are $2$ multiplications and $3$ additions, and Horner's rule uses $3$ and $3$, which leaves a gap of one multiplication.

*Proof.* The proof is a comparison of dimensions: the result set of such a chain is too large for few multiplications or few additions to reach it. A chain that computes all polynomials of degree $n$ has a result set $R$ that includes all vectors with $q_n\ne0$. Such a set does not have at most $n$ degrees of freedom (this is Exercise 4.6.4-27). Indeed, the only choice of $n+1$ distinct indices among $n+1$ is all of them. If an integer polynomial $f$ in $n+1$ variables vanished on $R$, then $q_nf$ would vanish on all of $\mathbb R^{n+1}$, so $q_nf$ and hence $f$ would be the zero polynomial. So $R$ needs more than $n$ degrees of freedom. Theorem 4.6.4M with the bound $2m$ of Exercise 4.6.4-30 gives $2m\ge n+1$, that is $m\ge\lceil(n+1)/2\rceil=\lfloor n/2\rfloor+1$. The bound $2m+1$ proved above gives only $m\ge\lceil n/2\rceil$, which is the same for odd $n$ and one less for even $n$. Theorem 4.6.4A gives $q+1\ge n+1$, that is $q\ge n$.

Horner's rule itself is optimal when the coefficients are inputs rather than prepared parameters.

**Theorem C4.4.6.4.17 (Horner's rule needs no fewer operations without adaptation, Pan 1962, TAOCP text after Theorem C and Exercise 4.6.4-38).** Treat $u_n,\dots,u_0,x$ as variables. A polynomial chain that computes $u_nx^n+\dots+u_1x+u_0$ from these variables and arbitrary constants has at least $n$ multiplications and at least $n$ additions.

Node: 4.6.4-thm-horner-optimal · Lean: not yet stated

Horner's rule uses exactly $n$ multiplications and $n$ additions, so it is optimal in both counts when no preparation of the coefficients is allowed. The adapted schemes escape the bound because their parameters are computed from the coefficients beforehand. Borodin proved later that Horner's rule is essentially the only scheme with $2n$ operations. The theorem and this result are cited here and not proved.

The contrast with the adapted scheme is concrete in degree 4. For the polynomial $2x^4-5x^3+7x-3$ Horner's rule uses 4 multiplications and 4 additions. By the theorem no scheme that works for every coefficient vector uses 3 multiplications. The adapted scheme of the fourth-degree theorem uses 3 only because its parameters were computed from the coefficients.

Division is not an operation of a polynomial chain, so the next identity lies outside the bounds above, and it shows that division can pay.

**Identity (a geometric sum with one division, TAOCP text after Exercise 4.6.4-37).** For $x\ne1$, $x^n+\dots+x+1=(x^{n+1}-1)/(x-1)$. The power $x^{n+1}$ takes $l(n+1)$ multiplications, where $l$ is the length function of addition chains of Section 4.6.3. The identity then needs 2 subtractions and one division.

Node: 4.6.4-ex-geometric · Lean: not yet stated

Without division the sum $x^n+\dots+1$ is a polynomial like any other. With one division, the power $x^{n+1}$ is the only expensive part, and addition chains make it cheap. Exercise 4.6.4-43 asks for a method without division that needs about three times as many operations.

For $n=6$ and $x=2$ the power is the whole cost: $x^7=128$ costs $l(7)=4$ multiplications, by the addition chain $1,2,3,6,7$ that gives $x^2,x^3,x^6,x^7$. Then $(128-1)/(2-1)=127=1+2+4+8+16+32+64$.

*Proof.* Multiply the sum by $x-1$: the products telescope to $x^{n+1}-1$.

The next families are sums with so many terms that term-by-term evaluation is hopeless. The first is the determinant.

**Theorem C4.4.6.4.18 (a determinant by elimination, TAOCP eqs. 4.6.4-(31) and (32)).** Let $X=(x_{ij})$ be an $n\times n$ matrix over a field, $n\ge3$. If $x_{11}\ne0$, then $\det X=x_{11}\det Y$, where $Y$ is the $(n-1)\times(n-1)$ matrix with entries $y_{ij}=x_{ij}-(x_{i1}/x_{11})x_{1j}$ for $2\le i,j\le n$. If $x_{11}=0$ and $x_{21}\ne0$, then $\det X=-x_{21}\det Y'$ with $y'_{ij}=x_{ij}-(x_{i1}/x_{21})x_{2j}$ for $i\ge3$ and $y'_{1j}=x_{1j}$, $j\ge2$ (the first row of $Y'$ is the first row of $X$ without its first entry, and row $i-1$ for $i\ge3$ comes from row $i$ of $X$). A matrix for which no division by zero occurs in the first case at every stage has a determinant that costs $\frac16(2n^3-3n^2+7n-6)$ multiplications, $\frac16(2n^3-3n^2+n)$ additions and subtractions, and $\frac12(n^2-n-2)$ divisions, with the $2\times2$ determinant $ad-bc$ as the last stage.

Node: 4.6.4-(31) · Lean: not yet stated

A determinant has $n!$ terms and still costs only about $\frac23n^3$ operations, because the method is Gaussian elimination in which only the determinant is kept. The second case brings up a row with a nonzero first entry. The exchange changes the sign, which gives the factor $-x_{21}$, and the row that moved needs no elimination and no multiplication. Over the integers division is not allowed, but the same method works modulo a prime $p$, where division exists. Computed for enough primes, the results give the exact value by the Chinese remainder method of Section 4.3.2, since Hadamard's bound limits the size.

For a $3\times3$ integer matrix the elimination and the count can both be done by hand. Let $X=\begin{pmatrix}2&1&3\\4&5&-1\\-2&3&6\end{pmatrix}$. The multipliers are $4/2=2$ and $-2/2=-1$. The reduced matrix has the rows $(5-2\cdot1,\,-1-2\cdot3)=(3,-7)$ and $(3+1\cdot1,\,6+1\cdot3)=(4,9)$. So $\det X=2\cdot(3\cdot9-(-7)\cdot4)=2\cdot55=110$. The expansion along the first row gives $2(30+3)-1(24-2)+3(12+10)=66-22+66=110$. The count for $n=3$ is: 2 divisions (the two multipliers); 4 multiplications for the four updates, 1 for the factor $2$ and 2 for the $2\times2$ determinant, so 7 multiplications; 4 subtractions for the updates and 1 for the $2\times2$ determinant, so 5 additions and subtractions. The formulas give $\frac16(54-27+21-6)=7$, $\frac16(54-27+3)=5$ and $\frac12(9-3-2)=2$.

*Proof.* The method is elimination, and its correctness rests on the fact that adding a multiple of one row to another leaves the determinant unchanged. Subtract $x_{i1}/x_{11}$ times row 1 from row $i$ for $i\ge2$. The first column becomes $(x_{11},0,\dots,0)^T$ and the determinant is $x_{11}$ times the determinant of the lower right block $Y$ (expansion along the first column). In the second case, exchange rows 1 and 2, which changes the sign. The new first row has the pivot $x_{21}$ and the new second row is the old first row, with first entry $0$. Eliminate the first column in rows $3,\dots,n$ with the new first row. The second row needs no elimination, so it costs nothing, and the expansion along the first column gives $-x_{21}\det Y'$. A stage with an $m\times m$ matrix costs $m-1$ divisions, $(m-1)^2$ multiplications and $(m-1)^2$ subtractions for $Y$, and one more multiplication for the factor $x_{11}$. With $M(2)=2$, $A(2)=1$, $D(2)=0$ for the $2\times2$ case the recurrences are $M(n)=M(n-1)+(n-1)^2+1$, $A(n)=A(n-1)+(n-1)^2$ and $D(n)=D(n-1)+(n-1)$. Summing with $\sum_{j=1}^{n-1}j^2=\frac16(n-1)n(2n-1)$ gives $M(n)=\frac16(n-1)n(2n-1)+n-1$, $A(n)=\frac16(n-1)n(2n-1)$ and $D(n)=\frac12n(n-1)-1$, which are the three formulas.

A determinant without signs looks no harder, and it is far harder.

**Definition C4.4.6.4.19 (permanent, TAOCP eq. 4.6.4-(33)).** The permanent of an $n\times n$ matrix $X$ is $\operatorname{per}X=\sum_{\sigma}x_{1\sigma(1)}x_{2\sigma(2)}\cdots x_{n\sigma(n)}$, summed over all permutations $\sigma$ of $\{1,\dots,n\}$.

Node: 4.6.4-(33) · Lean: `Matrix.permanent`, from Mathlib (its definition is `∑ σ, ∏ i, M (σ i) i`, which is the permanent of the transpose and equals the permanent of $X$)

The permanent has the same expansion as the determinant but without the signs, and that is why elimination fails: row operations change the permanent. No method of polynomial cost is known. Valiant showed that the permanent of a $0$-$1$ matrix is as hard as counting the accepting computations of a nondeterministic Turing machine, but it can be computed modulo $2^k$ in polynomial time for each $k\ge2$; both facts are cited here. Exercises 4.6.4-9 and 4.6.4-10 give methods that use fewer than $n!$ operations.

A $3\times3$ matrix with a zero entry shows how the permanent differs from the determinant. Let $X=\begin{pmatrix}1&2&0\\3&1&4\\2&0&5\end{pmatrix}$. The six products are: identity $x_{11}x_{22}x_{33}=5$; swap of 2 and 3, $x_{11}x_{23}x_{32}=1\cdot4\cdot0=0$; swap of 1 and 2, $x_{12}x_{21}x_{33}=2\cdot3\cdot5=30$; the cycle $1\to2\to3\to1$ with $x_{12}x_{23}x_{31}=2\cdot4\cdot2=16$; and the two permutations that use $x_{13}=0$, which give 0. So $\operatorname{per}X=5+30+16=51$. The determinant of the same matrix is $5-30+16=-9$.

Matrix products are made of inner products, and an inner product can give up half of its multiplications for additions.

**Theorem C4.4.6.4.20 (inner products with half the multiplications, Winograd, TAOCP eq. 4.6.4-(35)).** Let $X$ be $m\times n$ and $Y$ be $n\times s$ over a commutative ring, and $Z=XY$. Put $a_i=\sum_{1\le j\le n/2}x_{i,2j}x_{i,2j-1}$ and $b_k=\sum_{1\le j\le n/2}y_{2j-1,k}y_{2j,k}$. Then $z_{ik}=\sum_{1\le j\le n/2}(x_{i,2j}+y_{2j-1,k})(x_{i,2j-1}+y_{2j,k})-a_i-b_k+[n\text{ odd}]\,x_{in}y_{nk}$. The scheme uses $\lceil n/2\rceil ms+\lfloor n/2\rfloor(m+s)$ multiplications and $(n+2)ms+(\lfloor n/2\rfloor-1)(ms+m+s)$ additions and subtractions.

Node: 4.6.4-(35) · Lean: not yet stated

The scheme trades about half of the multiplications for additions, but it needs commutativity, because it adds an entry of $X$ to an entry of $Y$ before multiplying. It therefore does not work for block matrices, whose blocks do not commute. The terms $a_i$ and $b_k$ are shared: each is computed once per row of $X$ or per column of $Y$.

A $3\times4$ matrix times a $4\times3$ matrix shows the saving, and the product can be checked against the ordinary one. Let $X=\begin{pmatrix}2&-1&3&0\\1&4&-2&5\\0&3&1&-3\end{pmatrix}$ and $Y=\begin{pmatrix}1&2&0\\-1&3&4\\2&0&1\\3&-2&5\end{pmatrix}$, so $m=s=3$ and $n=4$. The sums are $a=(-2,-6,-3)$ and $b=(5,6,5)$. For the entry $(1,1)$: $(x_{12}+y_{11})(x_{11}+y_{21})+(x_{14}+y_{31})(x_{13}+y_{41})-a_1-b_1=(0)(1)+(2)(6)+2-5=9$. The full product is $\begin{pmatrix}9&1&-1\\8&4&39\\-10&15&-2\end{pmatrix}$, which agrees with the ordinary product. The scheme uses $2\cdot9+2\cdot6=30$ multiplications, against $mns=36$, and $6\cdot9+1\cdot15=69$ additions and subtractions.

*Proof.* Each product contains the two wanted cross terms together with one term of $a_i$ and one of $b_k$, so subtracting $a_i$ and $b_k$ leaves the wanted sum. Expand $(x_{i,2j}+y_{2j-1,k})(x_{i,2j-1}+y_{2j,k})=x_{i,2j}x_{i,2j-1}+x_{i,2j}y_{2j,k}+y_{2j-1,k}x_{i,2j-1}+y_{2j-1,k}y_{2j,k}$. Summed over $j$, the first and last terms give $a_i$ and $b_k$, and the middle terms give $\sum_j(x_{i,2j-1}y_{2j-1,k}+x_{i,2j}y_{2j,k})$ since the ring is commutative. Subtracting $a_i$ and $b_k$ leaves the inner product over the first $2\lfloor n/2\rfloor$ terms, and the last term is added if $n$ is odd. The count of multiplications: $\lceil n/2\rceil ms$ in the sums of products ($\lfloor n/2\rfloor$ per entry, plus one if $n$ is odd), and $\lfloor n/2\rfloor$ for each of the $m$ values $a_i$ and $s$ values $b_k$.

Commutativity can be dropped at the price of a smaller saving, and then the scheme works for blocks, which is where it matters.

**Theorem C4.4.6.4.21 (matrix product of order 2 with 7 multiplications, TAOCP eq. 4.6.4-(36)).** In any ring, not necessarily commutative, let $\begin{pmatrix}a&b\\c&d\end{pmatrix}\begin{pmatrix}A&C\\B&D\end{pmatrix}=\begin{pmatrix}aA+bB&aC+bD\\cA+dB&cC+dD\end{pmatrix}$. With $u=(c-a)(C-D)$, $v=(c+d)(C-A)$ and $w=aA+(c+d-a)(A+D-C)$ the four entries are $aA+bB$, $w+v+(a+b-c-d)D$, $w+u+d(B+C-A-D)$ and $w+u+v$. The scheme has 7 multiplications and 15 additions and subtractions. Applied to blocks recursively, the product of two $2^k\times2^k$ matrices needs $7^k$ multiplications and $5(7^k-4^k)$ additions.

Node: 4.6.4-(36) · Lean: not yet stated

The factors keep their order, so the identity holds for blocks: a matrix of order $2^k$ is a $2\times2$ matrix of blocks of order $2^{k-1}$. The recursion gives about $n^{\lg7}\approx n^{2.807}$ operations for $n\times n$ matrices. Because of the 15 additions the scheme pays off only for large $n$.

A numerical $2\times2$ product, checked against the ordinary product, shows the identities at work. Let $(a,b,c,d)=(2,1,3,-1)$ and $(A,B,C,D)=(4,0,-2,5)$. Then $u=(3-2)(-2-5)=-7$, $v=(3-1)(-2-4)=-12$ and $w=8+(3-1-2)(4+5+2)=8$. The entries are $aA+bB=8$, $w+v+(a+b-c-d)D=8-12+(2+1-3+1)\cdot5=1$, $w+u+d(B+C-A-D)=8-7+(-1)(0-2-4-5)=12$ and $w+u+v=-11$. The ordinary product $\begin{pmatrix}2&1\\3&-1\end{pmatrix}\begin{pmatrix}4&-2\\0&5\end{pmatrix}=\begin{pmatrix}8&1\\12&-11\end{pmatrix}$ agrees.

*Proof.* The expansion below keeps every left factor on the left, so it does not use commutativity. Put $\sigma=c+d-a$ and $\tau=A+D-C$, so $w=aA+\sigma\tau$. Since $c+d=\sigma+a$, one has $v=\sigma(C-A)+a(C-A)$, and $w+v=aC+\sigma(\tau+C-A)=aC+(c+d-a)D$. Adding $(a+b-c-d)D$ gives $aC+bD$. Since $c-a=\sigma-d$, one has $u=\sigma(C-D)-d(C-D)$, and $w+u=aA+\sigma(\tau+C-D)-d(C-D)=(a+\sigma)A-d(C-D)=cA+d(A+D-C)$. Adding $d(B+C-A-D)$ gives $cA+dB$. Adding $v=(c+d)(C-A)$ to $w+u$ instead gives $cA+dA+dD-dC+cC-cA+dC-dA=cC+dD$. For the count, form $s_1=c+d$, $s_2=s_1-a$, $s_3=a-c$, $s_4=b-s_2$, $t_1=C-A$, $t_2=D-t_1$, $t_3=D-C$, $t_4=t_2-B$ (8 additions). The 7 products are $P_1=aA$, $P_2=bB$, $P_3=s_4D$, $P_4=dt_4$, $P_5=s_1t_1$, $P_6=s_2t_2$, $P_7=s_3t_3$. Then $U_2=P_1+P_6$, $U_3=U_2+P_7$, $U_4=U_2+P_5$ and the four entries are $P_1+P_2$, $U_4+P_3$, $U_3-P_4$ and $U_3+P_5$ (7 additions). The check: $P_5=v$, $P_7=u$, $P_1+P_6=w$, $s_4=a+b-c-d$ and $P_4=-d(B+C-A-D)$. For the recursion, let $M(k)$ and $S(k)$ be the multiplications and additions for order $2^k$. Then $M(k)=7M(k-1)$, $M(0)=1$, and $S(k)=7S(k-1)+15\cdot4^{k-1}$, $S(0)=0$, because the 15 additions act on blocks with $4^{k-1}$ entries. The formula $S(k)=5(7^k-4^k)$ satisfies the recurrence: $7\cdot5(7^{k-1}-4^{k-1})+15\cdot4^{k-1}=5\cdot7^k-20\cdot4^{k-1}=5(7^k-4^k)$.

**Definition C4.4.6.4.22 (discrete Fourier transform and the Hadamard transform, TAOCP eqs. 4.6.4-(37) and (38)).** For positive integers $m_1,\dots,m_n$ and a function $F$ on $\{0,\dots,m_1-1\}\times\cdots\times\{0,\dots,m_n-1\}$ the transform is $f(s_1,\dots,s_n)=\sum_{t}\exp\!\big(2\pi i(\tfrac{s_1t_1}{m_1}+\cdots+\tfrac{s_nt_n}{m_n})\big)F(t_1,\dots,t_n)$. For all $m_j=2$ it is $f(s)=\sum_{t\in\{0,1\}^n}(-1)^{s_1t_1+\cdots+s_nt_n}F(t)$, the Hadamard (or Walsh) transform.

Node: 4.6.4-(37) · Lean: not yet stated

The transform is $N=m_1\cdots m_n$ linear forms in $N$ variables, and direct evaluation takes $N(N-1)$ additions in the Hadamard case. The data can be recovered from $f$, as Exercise 4.6.4-13 shows.

The smallest cases show the signs. For $n=1$, $m_1=2$ the transform of $F=(F(0),F(1))$ is $f(0)=F(0)+F(1)$ and $f(1)=F(0)-F(1)$. For $n=2$ and $F=(1,2,3,4)$ in the order $F(00),F(01),F(10),F(11)$ the transform is $f(00)=10$, $f(01)=1+2\cdot(-1)+3-4=-2$, $f(10)=1+2-3-4=-4$ and $f(11)=1-2-3+4=0$.

Yates's layers use the sharing of partial sums to cut the cost of the transform from order $N^2$ to order $N\log N$.

**Theorem C4.4.6.4.23 (Yates's layered scheme, TAOCP eqs. 4.6.4-(39) and (40)).** Let $F$ be an array of $2^n$ numbers with bit indices $(t_1,\dots,t_n)$, $t_1$ the most significant bit. One layer maps an array $X$ to the array $X'$ with $X'(\sigma,t_1,\dots,t_{n-1})=X(t_1,\dots,t_{n-1},0)+(-1)^{\sigma}X(t_1,\dots,t_{n-1},1)$, for $\sigma\in\{0,1\}$ placed as the new most significant bit. After $n$ layers the array holds $f(s_1,\dots,s_n)$ at the index $(s_1,\dots,s_n)$. The cost is $n2^n$ additions and subtractions. The general case: if $f(s_1,\dots,s_n)=\sum_tg_1(s_1,\dots,s_n,t_1)\,g_2(s_2,\dots,s_n,t_2)\cdots g_n(s_n,t_n)\,F(t_1,\dots,t_n)$, then the $n$ layers $f_k$ with $f_0=F$ and $f_k=\sum_{t_{n-k+1}}g_{n-k+1}(s_{n-k+1},\dots,s_n,t_{n-k+1})\,f_{k-1}$ (as in the book's scheme (40)) give $f=f_n$ with at most $N(m_1+\cdots+m_n)$ multiplications and $N\big((m_1-1)+\cdots+(m_n-1)\big)$ additions, in place of about $N^2$ of each, where $N=m_1\cdots m_n$.

Node: 4.6.4-thm-yates · Lean: not yet stated

The saving is large when the $m_j$ are small. All $2^{n-1}$ pairs of a layer are independent, so a parallel machine does a layer in one step. The one-dimensional Fourier transform with $m=2^n$ is Exercise 4.6.4-14.

Three layers on eight numbers show the scheme and one output checked against its definition. Let $n=3$ and $F=(3,-1,4,1,-5,9,2,-6)$. Layer 1 pairs the entries at distance 1 (index with last bit 0 and 1) and gives the sums of the pairs first, then the differences: $(2,5,4,-4,4,3,-14,8)$. Layer 2 gives $(7,0,7,-6,-3,8,1,-22)$. Layer 3 gives $(7,1,5,-21,7,13,-11,23)$. The entry at index $s=(0,0,1)$ is $f(001)=F(000)-F(001)+F(010)-F(011)+F(100)-F(101)+F(110)-F(111)=3+1+4-1-5-9+2+6=1$, as in the output. The cost is $3\cdot8=24$ additions and subtractions, against $8\cdot7=56$ for the direct sums.

*Proof.* Each layer sums out one data bit and creates one frequency bit, and the proof says exactly which. After $k$ layers the array has the indices $(s_{n-k+1},\dots,s_n,t_1,\dots,t_{n-k})$ and holds the sum $\sum_{t_{n-k+1},\dots,t_n}(-1)^{\sum_{j>n-k}s_jt_j}F(t_1,\dots,t_n)$. For $k=0$ this is $F$. A layer sums over the last remaining bit $t_{n-k}$ of the old index with the sign $(-1)^{s_{n-k}t_{n-k}}$ and writes $s_{n-k}$ as the new leading bit. This is the claim for $k+1$. For $k=n$ it is the transform (38). Each layer has $2^n$ entries and each is one addition or subtraction. The general scheme has the same proof with $g$ in place of the sign: layer $k$ has $N$ entries, and each is a sum of $m_{n-k+1}$ products, which costs $m_{n-k+1}$ multiplications and $m_{n-k+1}-1$ additions.

Interpolation turns the question around: given values at points, find the polynomial, or evaluate it at one new point. Lagrange's form is the direct answer.

**Theorem C4.4.6.4.24 (Lagrange's interpolation formula, TAOCP eq. 4.6.4-(41)).** Let $x_0,\dots,x_n$ be distinct points of a field and $y_0,\dots,y_n$ values. Then there is exactly one polynomial $u^{[n]}$ of degree at most $n$ with $u^{[n]}(x_k)=y_k$ for all $k$, and $u^{[n]}(x)=\sum_{k=0}^ny_k\prod_{j\ne k}\frac{x-x_j}{x_k-x_j}$. The direct evaluation of this sum, with each numerator and each denominator formed by a product of $n$ differences, takes $n$ additions, $2n^2+2n$ subtractions, $2n^2+n-1$ multiplications and $n+1$ divisions.

Node: 4.6.4-(41) · Lean: `Lagrange.interpolate`, `Lagrange.eq_interpolate` and `Lagrange.eval_interpolate_at_node`, from Mathlib

The Lagrange polynomial of node $k$ is $1$ at $x_k$ and $0$ at the other nodes, so $u^{[n]}$ has the right values. The method is simple and costs order $n^2$ for one evaluation. The count assumes the products are formed as stated: for each node, $n$ subtractions for the numerator, $n$ for the denominator, $2(n-1)$ multiplications for the two products, one division and one multiplication by $y_k$; the $n+1$ terms give $n$ additions.

Three points on a parabola give a check. Take $n=2$ and the points $0,1,2$ with values $1,3,7$. The three terms at $x=3$ are $1\cdot\frac{(3-1)(3-2)}{(0-1)(0-2)}=1$, $3\cdot\frac{(3-0)(3-2)}{(1-0)(1-2)}=-9$ and $7\cdot\frac{(3-0)(3-1)}{(2-0)(2-1)}=21$, so $u^{[2]}(3)=13$. The polynomial is $x^2+x+1$ and $u(3)=13$. The count for $n=2$ is $2$ additions, $12$ subtractions, $9$ multiplications and $3$ divisions.

*Proof.* Existence comes from the form of the terms, and uniqueness from counting roots. The value at $x_k$ of the $k$-th term is $y_k$ and the value of every other term is $0$. For uniqueness, two such polynomials $f,g$ differ by a polynomial $f-g$ of degree at most $n$ with $n+1$ distinct roots. By the remainder principle $f-g$ is divisible by $\prod(x-x_k)$, which has degree $n+1$, so $f-g=0$. The counts follow from the stated order.

Lagrange's form must be started again when a point is added, and Newton's form removes that defect.

**Theorem C4.4.6.4.25 (Newton's form and the coefficient table, TAOCP eqs. 4.6.4-(42) to (44)).** With the notation of Lagrange's formula let $u^{[k]}$ be the interpolation polynomial through the first $k+1$ points. Then $u^{[n]}(x)=\alpha_n(x-x_0)\cdots(x-x_{n-1})+\dots+\alpha_2(x-x_0)(x-x_1)+\alpha_1(x-x_0)+\alpha_0$ with constants $\alpha_k$ that depend only on $x_0,\dots,x_k$ and $y_0,\dots,y_k$. The value at $x$ is $(\dots(\alpha_n(x-x_{n-1})+\alpha_{n-1})(x-x_{n-2})+\cdots)(x-x_0)+\alpha_0$, with $n$ multiplications and $2n$ additions and subtractions. The $\alpha_k$ are computed by starting with $(\alpha_0,\dots,\alpha_n)=(y_0,\dots,y_n)$ and, for $k=1,\dots,n$ in this order, setting $\alpha_j\leftarrow(\alpha_j-\alpha_{j-1})/(x_j-x_{j-k})$ for $j=n,n-1,\dots,k$ in this order. This needs $\frac12(n^2+n)$ divisions and $n^2+n$ subtractions.

Node: 4.6.4-(42) · Lean: not yet stated

The form grows by one term when a point is added, because $u^{[k]}-u^{[k-1]}$ vanishes at the first $k$ points and is therefore a multiple of $(x-x_0)\cdots(x-x_{k-1})$. The table of the numbers $\alpha_j$ in the order of the passes is the table of divided differences, the subject of Exercise 4.6.4-15. The method saves about three quarters of the work of Lagrange's formula, and when the data come from a smooth function the size of the last terms shows whether the points are enough.

Four points show the passes of the table and the nested evaluation. Take the points $(0,1,3,4)$ and the values $(2,-1,5,11)$. The array of the $\alpha_j$ starts as $(2,-1,5,11)$. After $k=1$ it is $(2,-3,3,6)$, after $k=2$ it is $(2,-3,2,1)$ and after $k=3$ it is $(2,-3,2,-\tfrac14)$. Check the first division of the second pass: $\alpha_3=(6-3)/(4-1)=1$. So $u^{[3]}(x)=2-3x+2x(x-1)-\tfrac14x(x-1)(x-3)$. At $x=2$ the nested form runs as follows: $r=-\tfrac14$; $r\leftarrow r(2-3)+2=\tfrac94$; $r\leftarrow r(2-1)-3=-\tfrac34$; $r\leftarrow r(2-0)+2=\tfrac12$. The value $\tfrac12$ equals the value of the Lagrange formula. The table used $6$ divisions and $12$ subtractions.

*Proof.* The idea is to read $\alpha_k$ as the leading coefficient of an interpolation polynomial and to find a recurrence for such leading coefficients. Let $c(a..b)$ be the coefficient of $x^{b-a}$ in the polynomial of degree at most $b-a$ through the points $x_a,\dots,x_b$ with their values. Then $\alpha_k=c(0..k)$, since $u^{[k]}-u^{[k-1]}$ has degree $k$ and equals $\alpha_k\prod_{j<k}(x-x_j)$ and $u^{[k-1]}$ has degree below $k$. Let $p=p_{a..b-1}$, $q=p_{a+1..b}$ be the interpolation polynomials through the points without $x_b$ and without $x_a$. The polynomial $r=\big((x-x_a)q-(x-x_b)p\big)/(x_b-x_a)$ has degree at most $b-a$. At $x_a$ it equals $p(x_a)=y_a$. At $x_b$ it equals $q(x_b)=y_b$. At any $x_i$ with $a<i<b$ it equals $\big((x_i-x_a)-(x_i-x_b)\big)y_i/(x_b-x_a)=y_i$. By uniqueness $r=p_{a..b}$. Comparing the coefficients of $x^{b-a}$ gives $c(a..b)=\big(c(a+1..b)-c(a..b-1)\big)/(x_b-x_a)$. By induction on $k$, after pass $k$ the entry $\alpha_j$ holds $c(j-k..j)$ for $j\ge k$: pass $k$ replaces $c(j-k+1..j)$ and $c(j-k..j-1)$, held in $\alpha_j$ and $\alpha_{j-1}$, by the formula; the order $j=n,\dots,k$ keeps the old value of $\alpha_{j-1}$ available. After pass $k$ the entry $\alpha_k$ equals $c(0..k)$ and no later pass changes it. The counts: pass $k$ has $n-k+1$ updates, each with one subtraction in the numerator, one in the denominator and one division, which gives $\sum_{k=1}^n(n-k+1)=\frac12(n^2+n)$ divisions and twice that many subtractions. The nested form needs $n$ multiplications, $n$ subtractions $x-x_j$ and $n$ additions.

When many values of the same interpolation polynomial are wanted, a form with order $n$ cost per value is better still.

**Theorem C4.4.6.4.26 (the barycentric form, TAOCP eqs. 4.6.4-(45) and (46)).** Let $w_k=1/\prod_{j\ne k}(x_k-x_j)$. For $x\notin\{x_0,\dots,x_n\}$, $u^{[n]}(x)=\Big(\sum_k\dfrac{y_kw_k}{x-x_k}\Big)\Big/\Big(\sum_k\dfrac{w_k}{x-x_k}\Big)$.

Node: 4.6.4-(45) · Lean: not yet stated

The weights $w_k$ depend only on the points, so polynomials with the same points and different values $y$ share them, and each evaluation costs order $n$ operations once the weights are known. The form is also recommended for its numerical stability. Its denominator is the partial fraction expansion of $1/\prod(x-x_j)$.

The points of the last example give the weights and the same value again. For the points $(0,1,3,4)$ the weights are $w=(-\tfrac1{12},\tfrac16,-\tfrac16,\tfrac1{12})$. With $y=(2,-1,5,11)$ and $x=2$, the numerator is $-\tfrac1{12}-\tfrac16+\tfrac56-\tfrac{11}{24}=\tfrac18$ and the denominator is $-\tfrac1{24}+\tfrac16+\tfrac16-\tfrac1{24}=\tfrac14$. The quotient is $\tfrac12$, as for the formulas above.

*Proof.* The same formula, written for constant data, can be divided into the formula for the given data, and this removes the common factor $\ell(x)$. Put $\ell(x)=\prod_j(x-x_j)$. The Lagrange basis polynomial for node $k$ is $\ell(x)w_k/(x-x_k)$, so $u^{[n]}(x)=\ell(x)\sum_ky_kw_k/(x-x_k)$. For the constant data $y_k=1$ the interpolation polynomial is the constant $1$, so $1=\ell(x)\sum_kw_k/(x-x_k)$. Divide the first equation by the second.

Interpolation over a finite field has an unexpected use: a secret can be shared among several holders so that enough of them together recover it and fewer learn nothing.

**Theorem C4.4.6.4.27 (sharing a secret, Shamir, TAOCP text after eq. 4.6.4-(46)).** Let $p$ be a prime, $0\le n<p$, and let $u(x)=u_nx^n+\dots+u_0$ over $\mathbb F_p$ with $u_0=N$ the secret. A share is a pair $(x_i,u(x_i))$ with $x_i\ne0$ and distinct $x_i$. Any $n+1$ shares determine $u$ and so $N$. For any $n$ shares and any value $N'\in\mathbb F_p$ there is exactly one polynomial of degree at most $n$ with constant term $N'$ that fits the shares. So $n$ shares give no information about $N$ if $u_1,\dots,u_n$ are chosen at random.

Node: 4.6.4-thm-shamir · Lean: not yet stated

The theorem rests on the uniqueness of interpolation over a field. With $n+1$ shares the polynomial is determined, and with $n$ shares every candidate secret still fits exactly one polynomial, so no candidate is favoured.

A small prime shows both halves of the claim. Let $p=23$, $n=2$ and $u=7+3x+11x^2$. The shares at $x=2,5,9,14$ are $(2,11)$, $(5,21)$, $(9,5)$ and $(14,20)$. Interpolation through any three of them gives the polynomial $u$ and the secret $7$. The two shares $(2,11)$ and $(5,21)$ together with each of the $23$ possible secrets $N'$ give $23$ different polynomials through $(0,N')$, $(2,11)$ and $(5,21)$, so every secret is equally possible.

*Proof.* The $n+1$ points $x_i$ are distinct, so Lagrange's theorem gives uniqueness for $n+1$ shares. For $n$ shares add the point $(0,N')$: the $n+1$ points $0,x_1,\dots,x_n$ are distinct because $x_i\ne0$, so there is exactly one polynomial of degree at most $n$ through them.

The last part of the section changes the point of view. Instead of one polynomial, a set of bilinear forms, such as the coefficients of a product, is computed together.

**Definition C4.4.6.4.28 (bilinear forms, normal schemes, tensors and rank, TAOCP eqs. 4.6.4-(47) to (51)).** A set of $s$ bilinear forms in $x_1,\dots,x_m$ and $y_1,\dots,y_n$ over a field is $z_k=\sum_{i,j}t_{ijk}x_iy_j$ for $1\le k\le s$. The array $(t_{ijk})$ is an $m\times n\times s$ tensor; it is displayed as $s$ matrices of size $m\times n$. A normal scheme with $r$ products forms $w_l=(a_{1l}x_1+\dots+a_{ml}x_m)(b_{1l}y_1+\dots+b_{nl}y_n)$ for $1\le l\le r$ and then $z_k=c_{k1}w_1+\dots+c_{kr}w_r$. It is correct for the tensor if and only if $t_{ijk}=\sum_{l=1}^ra_{il}b_{jl}c_{kl}$ for all $i,j,k$. A tensor $(a_ib_jc_k)$ with nonzero vectors $a,b,c$ has rank one. The rank of a tensor is the least $r$ such that it is a sum of $r$ tensors of rank one. The matrices $A=(a_{il})$, $B=(b_{jl})$, $C=(c_{kl})$ of sizes $m\times r$, $n\times r$, $s\times r$ form a realization of the tensor.

Node: 4.6.4-(47) · Lean: not yet stated

In a normal scheme every multiplication takes a linear form in the $x$ and a linear form in the $y$, so the rank is the least number of chain multiplications of a normal scheme. The condition is symmetric in $i,j,k$, so permuting the three indices of a tensor does not change its rank. For example, a scheme for the product of an $(m\times n)$ by an $(n\times s)$ matrix gives a scheme with the same number of products for the product of an $(n\times s)$ by an $(s\times m)$ matrix. Winograd's scheme for inner products is not normal, because it adds an $x$ to a $y$ before it multiplies. For $s=1$ the tensor is a matrix, and the rank is the rank of linear algebra (Exercise 4.6.4-49). The rank depends on the field.

The complex product is the smallest example with two forms. The product $z_1+iz_2=(x_1+ix_2)(y_1+iy_2)$ has $z_1=x_1y_1-x_2y_2$ and $z_2=x_1y_2+x_2y_1$. Its tensor is the pair of matrices $\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ and $\begin{pmatrix}0&1\\1&0\end{pmatrix}$. The four products $w_1=x_1y_1$, $w_2=x_2y_2$, $w_3=x_1y_2$, $w_4=x_2y_1$ with $z_1=w_1-w_2$ and $z_2=w_3+w_4$ give the realization $A=\begin{pmatrix}1&0&1&0\\0&1&0&1\end{pmatrix}$, $B=\begin{pmatrix}1&0&0&1\\0&1&1&0\end{pmatrix}$ and $C=\begin{pmatrix}1&-1&0&0\\0&0&1&1\end{pmatrix}$, so the rank is at most 4. For $x=(2,-1)$ and $y=(3,4)$ the products are $6,-4,8,-3$ and the forms are $z_1=10$ and $z_2=5$, which is $(2-i)(3+4i)=10+5i$.

**Theorem C4.4.6.4.29 (matrix product of order 2 as a rank-7 realization, TAOCP eqs. 4.6.4-(52) and (53)).** The tensor of the $2\times2$ matrix product, with $x=(a,b,c,d)$, $y=(A,B,C,D)$ and $z=(aA+bB,\ aC+bD,\ cA+dB,\ cC+dD)$, has rank at most 7. A realization is given by the matrices below, whose columns belong to $P_1,\dots,P_7$ of the scheme of Theorem C4.4.6.4.21: $$A=\begin{pmatrix}1&0&1&0&0&-1&-1\\0&1&1&0&0&0&0\\0&0&-1&0&1&1&1\\0&0&-1&1&1&1&0\end{pmatrix},\ B=\begin{pmatrix}1&0&0&1&-1&1&0\\0&1&0&-1&0&0&0\\0&0&0&-1&1&-1&1\\0&0&1&1&0&1&-1\end{pmatrix},\ C=\begin{pmatrix}1&1&0&0&0&0&0\\1&0&1&0&1&1&0\\1&0&0&-1&0&1&1\\1&0&0&0&1&1&1\end{pmatrix}.$$

Node: 4.6.4-(52) · Lean: not yet stated

The rows of $A$ are indexed by $a,b,c,d$, the rows of $B$ by $A,B,C,D$, and the rows of $C$ by the four entries of the product in the order $z_{11},z_{12},z_{21},z_{22}$. Column 3 of $A$ is the form $a+b-c-d$ and column 3 of $B$ is the form $D$, so column 3 gives the product $(a+b-c-d)D$.

Two entries of the tensor can be read off the matrices. The entry at $(a,A,z_{11})$ is $1$. The matrices give $\sum_la_{1l}b_{1l}c_{1l}$ with the first rows $(1,0,1,0,0,-1,-1)$, $(1,0,0,1,-1,1,0)$ and $(1,1,0,0,0,0,0)$ of $A$, $B$ and $C$: only $l=1$ contributes, so the sum is $1$. The entry at $(a,C,z_{12})$ is also $1$. The first row of $A$, the third row of $B$, $(0,0,0,-1,1,-1,1)$, and the second row of $C$, $(1,0,1,0,1,1,0)$, give a nonzero term only for $l=6$, namely $(-1)(-1)(1)=1$.

*Proof.* The scheme of Theorem C4.4.6.4.21 is a normal scheme: each of $P_1,\dots,P_7$ is a linear form in $a,b,c,d$ times a linear form in $A,B,C,D$, and each entry of the product is a sum of the $P_l$. Column $l$ of $A$ and of $B$ holds the coefficients of the two forms of $P_l$: $P_1=a\cdot A$, $P_2=b\cdot B$, $P_3=(a+b-c-d)\cdot D$, $P_4=d\cdot(A-B-C+D)$, $P_5=(c+d)\cdot(C-A)$, $P_6=(c+d-a)\cdot(A-C+D)$ and $P_7=(c-a)\cdot(C-D)$, the same product as $s_3t_3$. Row $k$ of $C$ holds the coefficients of entry $k$ in the $P_l$: $z_{11}=P_1+P_2$, $z_{12}=P_1+P_3+P_5+P_6$, $z_{21}=P_1-P_4+P_6+P_7$ and $z_{22}=P_1+P_5+P_6+P_7$, as in the proof of Theorem C4.4.6.4.21. So the normal scheme computes the four forms, which is the correctness condition $t_{ijk}=\sum_la_{il}b_{jl}c_{kl}$ of Definition C4.4.6.4.28. A direct check of $t_{ijk}=\sum_la_{il}b_{jl}c_{kl}$ over all $4\cdot4\cdot4=64$ triples agrees.

**Lemma C4.4.6.4.30 (a lower bound from three flattenings, TAOCP Lemma T).** Let $(A,B,C)$ be a realization of an $m\times n\times s$ tensor $(t_{ijk})$ with $r$ products. Write $(t_{i(jk)})$ for the $m\times ns$ matrix with entries $t_{ijk}$ in row $i$ and column $\langle j,k\rangle$, and similarly $(t_{j(ik)})$ and $(t_{k(ij)})$. Then $\operatorname{rank}A\ge\operatorname{rank}(t_{i(jk)})$, $\operatorname{rank}B\ge\operatorname{rank}(t_{j(ik)})$ and $\operatorname{rank}C\ge\operatorname{rank}(t_{k(ij)})$. So $r\ge\max\big(\operatorname{rank}(t_{i(jk)}),\operatorname{rank}(t_{j(ik)}),\operatorname{rank}(t_{k(ij)})\big)$.

Node: Lemma 4.6.4T · Lean: not yet stated

The three ranks are ordinary matrix ranks, so they are easy to compute. The lemma bounds the number of chain multiplications, and it also bounds the rank of each of the three matrices of every realization, which is its use in the proof of Theorem W.

The product of a linear and a quadratic polynomial meets the bound exactly. Take $x(u)=x_0+x_1u$ and $y(u)=y_0+y_1u+y_2u^2$ with coefficients $z_0,\dots,z_3$. The tensor has size $2\times3\times4$ with $t_{ijk}=1$ if $i+j=k$ and $0$ otherwise. The matrix $(t_{i(jk)})$ has 2 rows with nonzero entries in different columns, so its rank is 2. The matrix $(t_{j(ik)})$ has rank 3 and $(t_{k(ij)})$ has rank 4. Hence the rank of the tensor is at least 4. The matrices $A=\begin{pmatrix}1&1&1&0\\0&1&-1&1\end{pmatrix}$, $B=\begin{pmatrix}1&1&1&0\\0&1&-1&0\\0&1&1&1\end{pmatrix}$ and $C=\begin{pmatrix}1&0&0&0\\0&\frac12&-\frac12&-1\\-1&\frac12&\frac12&0\\0&0&0&1\end{pmatrix}$ satisfy $t_{ijk}=\sum_{l=1}^4a_{il}b_{jl}c_{kl}$ for all 24 triples. The columns are the products of the values at $0$, at $1$, at $-1$ and the product of the leading coefficients: $x(0)y(0)$, $x(1)y(1)$, $x(-1)y(-1)$ and $x_1y_2$. So the rank is 4.

*Proof.* Each flattening factors through the realization, and a product of matrices has rank at most the rank of each factor. By symmetry it is enough to show $r\ge\operatorname{rank}A\ge\operatorname{rank}(t_{i(jk)})$. A matrix with $r$ columns has rank at most $r$. By the correctness condition $(t_{i(jk)})=AQ$ where $Q$ is the $r\times ns$ matrix with $Q_{l,\langle j,k\rangle}=b_{jl}c_{kl}$. Each column of $AQ$ is $A$ times a column of $Q$, so it lies in the column space of $A$. The column space of $AQ$ is therefore contained in that of $A$, and $\operatorname{rank}(AQ)\le\operatorname{rank}A\le r$.

To bring the lower bounds to bear on products of polynomials, three rules reduce one product to products of smaller size.

**Theorem C4.4.6.4.31 (three rules for products of polynomials, TAOCP eqs. 4.6.4-(58), (59) and (60)).** Let $x(u)$ have degree $m$ and $y(u)$ degree $n$, and let $p$ be monic of degree $m+n$. (i) $x(u)y(u)=\big(x(u)y(u)\bmod p(u)\big)+x_my_np(u)$. (ii) If $p=qr$ with $\gcd(q,r)=1$, and $a(u)r(u)+b(u)q(u)=1$, then $x(u)y(u)\bmod qr=\big(a\,r\,(xy\bmod q)+b\,q\,(xy\bmod r)\big)\bmod qr$. (iii) $x(u)y(u)\bmod p(u)=\big((x\bmod p)(y\bmod p)\big)\bmod p(u)$.

Node: 4.6.4-(58) · Lean: not yet stated

Rule (i) removes the leading term and so reduces the problem to a remainder. Rule (ii) is the Chinese remainder theorem. Rule (iii) lets one reduce the factors first. A good choice of $p$ makes the remainders easy; for example $p(0)=0$ gives $xy\bmod u=x_0y_0$.

A linear polynomial times a quadratic, with $p=u^3-u$, illustrates all three rules. Let $x=2+5u$ and $y=3-u+4u^2$, so $m=1$, $n=2$ and take $p=u^3-u=u(u-1)(u+1)$. The residues of $xy$ at the three roots are $x(0)y(0)=6$, $x(1)y(1)=7\cdot6=42$ and $x(-1)y(-1)=(-3)\cdot8=-24$. The product is $z=6+13u+3u^2+20u^3$. Rule (i) with $x_1y_2=5\cdot4=20$ gives $z=(z\bmod p)+20p$, and $z\bmod p=6+33u+3u^2$ because $u^3\equiv u$. For rule (ii) with $q=u$ and $r=u^2-1$ one has $a=-1$ and $b=u$, since $-(u^2-1)+u\cdot u=1$. The residues are $z\bmod u=6$ and $z\bmod(u^2-1)=9+33u$. Then $-(u^2-1)\cdot6+u\cdot u\cdot(9+33u)=-6u^2+6+9u^2+33u^3\equiv6+33u+3u^2\pmod{u^3-u}$, which is correct.

*Proof.* (i) The polynomial $xy$ has degree $m+n$ and leading coefficient $x_my_n$. So $xy-x_my_np$ has degree below $m+n$ and is congruent to $xy$ modulo $p$. It equals $xy\bmod p$. (ii) Modulo $q$ the second term of the right side vanishes, since it has the factor $q$, and $ar=1-bq\equiv1\pmod q$. So the right side is congruent to $xy$ modulo $q$. In the same way the first term vanishes modulo $r$ and $bq=1-ar\equiv1\pmod r$, so the right side is congruent to $xy$ modulo $r$. By the Chinese remainder theorem for the coprime moduli $q$ and $r$ it is congruent to $xy$ modulo $qr$. The final reduction modulo $qr$ gives the unique remainder of degree below $\deg(qr)$. (iii) Reducing a factor modulo $p$ changes the product by a multiple of $p$.

**Theorem C4.4.6.4.32 (a product through a cyclic convolution, TAOCP eqs. 4.6.4-(61) and (62)).** Let $x$ have degree at most $2$ and $y$ degree at most $3$, and let $w_0,\dots,w_3$ be the coefficients of $xy\bmod(u^4-1)$ (with $x_3=0$). Then the coefficients of the product are $z_0=x_0y_0$, $z_1=w_1-x_2y_3$, $z_2=w_2$, $z_3=w_3$, $z_4=w_0-x_0y_0$ and $z_5=x_2y_3$.

Node: 4.6.4-(62) · Lean: not yet stated

The remainder modulo $u^5-u=u(u^4-1)$ is built from the residues modulo $u$ and modulo $u^4-1$. The first is $x_0y_0$. The second is a cyclic convolution, taken up next.

With small integer coefficients the formulas can be checked against the product. Let $x=(1,2,-1)$ and $y=(3,0,2,-2)$. The product has the coefficients $(3,6,-1,2,-6,2)$. The cyclic convolution of $(1,2,-1,0)$ and $y$ is $w=(-3,8,-1,2)$. The formulas give $z_0=3$, $z_1=8-(-1)(-2)=6$, $z_2=-1$, $z_3=2$, $z_4=-3-3=-6$ and $z_5=2$.

*Proof.* Write $xy=\sum_{k=0}^5z_ku^k$. Modulo $u^4-1$ one has $u^4\equiv1$ and $u^5\equiv u$, so $w_0=z_0+z_4$, $w_1=z_1+z_5$, $w_2=z_2$ and $w_3=z_3$. The constant term is $z_0=x_0y_0$ and the top term is $z_5=x_2y_3$. So $z_4=w_0-x_0y_0$ and $z_1=w_1-x_2y_3$. This is the claim. The same formula follows from the rules of Theorem C4.4.6.4.31 with $p=u^5-u=u(u^4-1)$; the direct proof is shorter.

**Definition C4.4.6.4.33 (cyclic convolution, TAOCP eqs. 4.6.4-(63) and (67)).** The cyclic convolution of $(x_0,\dots,x_{n-1})$ and $(y_0,\dots,y_{n-1})$ is the vector $w$ with $w_k=\sum_{i+j\equiv k\ (\mathrm{mod}\ n)}x_iy_j$, which is the coefficient vector of $x(u)y(u)\bmod(u^n-1)$. Its tensor has $t_{ijk}=1$ if $i+j\equiv k\pmod n$ and $0$ otherwise. It satisfies $t_{i,j,k}=t_{k,-j,i}$ with indices modulo $n$. So if $(A,B,C)$ is a realization, $(C,B',A)$ is one, where $B'$ has the rows of $B$ in the order $j\mapsto-j$.

Node: 4.6.4-(63) · Lean: not yet stated

The symmetry lets one move the complicated constants to the matrix that belongs to the fixed argument. When one operand is fixed and the other varies, the arithmetic on the fixed operand is done once and does not count.

For $n=4$ the four layers are permutation matrices, and a single form checks the rule. The tensor has the four layers (the matrices of the forms $w_0,\dots,w_3$) $\begin{pmatrix}1&0&0&0\\0&0&0&1\\0&0&1&0\\0&1&0&0\end{pmatrix}$, $\begin{pmatrix}0&1&0&0\\1&0&0&0\\0&0&0&1\\0&0&1&0\end{pmatrix}$, $\begin{pmatrix}0&0&1&0\\0&1&0&0\\1&0&0&0\\0&0&0&1\end{pmatrix}$ and $\begin{pmatrix}0&0&0&1\\0&0&1&0\\0&1&0&0\\1&0&0&0\end{pmatrix}$. Row $i$ and column $j$ of layer $k$ is $1$ exactly when $i+j\equiv k\pmod 4$. For $x=(2,-1,3,5)$ and $y=(4,0,-2,1)$ the first form is $w_0=x_0y_0+x_1y_3+x_2y_2+x_3y_1=8-1-6+0=1$.

Multiplication modulo a general monic polynomial contains truncated products and the cyclic convolution as special cases, and its tensor is described by the companion matrix.

**Definition C4.4.6.4.34 (multiplication modulo a polynomial and its companion matrix, TAOCP eqs. 4.6.4-(71) to (74)).** Let $p(u)=u^n-p_{n-1}u^{n-1}-\dots-p_0$ be monic of degree $n$. The tensor of $z=xy\bmod p$ is the $n\times n\times n$ tensor with $t_{ijk}$ equal to the coefficient of $u^k$ in $u^{i+j}\bmod p$. The companion matrix is the $n\times n$ matrix $P$ with ones on the superdiagonal and last row $(p_0,\dots,p_{n-1})$. The matrix $P^j$ maps the coefficient row vector $w$ of a polynomial to the coefficient row vector $wP^j$ of $u^jw(u)\bmod p$, so row $i$ of $P^j$ holds the coefficients of $u^{i+j}\bmod p$, so the layers of the tensor, in the arrangement $T_{ijk}=t_{ikj}$, are $I,P,P^2,\dots,P^{n-1}$. A combination $\sum_kv_kP^k$ is singular if and only if the polynomial $v(u)=\sum v_ku^k$ shares a factor with $p(u)$.

Node: 4.6.4-(73) · Lean: not yet stated

The tensor generalizes the truncated product ($p=u^n$) and the cyclic convolution ($p=u^n-1$). A combination of the layers with the coefficients of $v$ is the matrix of multiplication by $v(u)$. It is invertible if and only if $v$ is a unit modulo $p$, that is $\gcd(v,p)=1$.

A cubic shows the companion matrix and its powers. For $p=u^3-2u+5$ one has $p_2=0$, $p_1=2$ and $p_0=-5$, and $P=\begin{pmatrix}0&1&0\\0&0&1\\-5&2&0\end{pmatrix}$. The matrix of multiplication by $u^3$ is $P^3$, whose first row is the coefficient vector $(-5,2,0)$ of $u^3\bmod p=2u-5$. Check: the first row of $P^2$ is $(0,0,1)$ and the first row of $P^3$ is $(0,0,1)P=(-5,2,0)$.

How many multiplications does this tensor need? Winograd's theorem answers exactly, and the answer depends only on how many distinct irreducible factors $p$ has.

**Theorem C4.4.6.4.35 (rank of multiplication modulo a polynomial, Winograd 1975, TAOCP Theorem W).** Let $F$ be an infinite field and $p\in F[u]$ monic of degree $n$ with the factorization $p=p_1^{e_1}\cdots p_q^{e_q}$ into distinct monic irreducible polynomials over $F$. Then the tensor of multiplication modulo $p$ has rank $2n-q$ over $F$.

Node: Theorem 4.6.4W · Lean: not yet stated

The theorem gives the exact number of chain multiplications of a normal scheme for the product modulo $p$. The rank depends on the field: it drops when the field gets larger and $p$ splits into more factors. For the cyclic convolution take $p=u^n-1$; over $\mathbb Q$ the number of irreducible factors is the number of divisors of $n$, so the rank is $2n$ minus that number.

The ranks for several $n$ show how the rank follows the factorization. For $n=4$ the factors over $\mathbb Q$ are $u-1$, $u+1$, $u^2+1$, so $q=3$ and the rank is $8-3=5$. This agrees with the scheme of the cyclic convolution of degree 4, which has 5 products. For $n=5$ the factors over $\mathbb Q$ are $u-1$ and $u^4+u^3+u^2+u+1$, so the rank is $10-2=8$. Over $\mathbb R$ the second factor splits into two quadratics, $q=3$ and the rank is 7. Over $\mathbb C$ there are 5 linear factors and the rank is 5. For $n=6$ the divisors are $1,2,3,6$ and the rank is $12-4=8$. For $n=8$ there are 4 divisors and the rank is $16-4=12$. For $n=12$ there are 6 divisors and the rank is $24-6=18$.

*Proof.* The upper bound combines the Chinese remainder theorem with interpolation, and the lower bound shows that a scheme with too few products cannot make multiplication by a coprime element invertible. Upper bound. By the Chinese remainder theorem a product $xy\bmod p$ is determined by the residues $xy\bmod p_\lambda^{e_\lambda}$, and the reconstruction is linear. Put $d_\lambda=e_\lambda\deg p_\lambda$. The product of the two residues of $x$ and $y$ modulo $p_\lambda^{e_\lambda}$, which are polynomials of degree below $d_\lambda$, is a polynomial of degree at most $2d_\lambda-2$. It is determined by its values at $2d_\lambda-1$ distinct points of $F$, and an infinite field has enough points. Each value is a product of a linear form in $x$ and a linear form in $y$. All other steps are linear. So the total number of products is $\sum_\lambda(2d_\lambda-1)=2n-q$. Lower bound. Let $(A,B,C)$ be a realization with $r$ products, so that $x(u)y(u)\bmod p=\sum_l(a_l\cdot x)(b_l\cdot y)\,c_l$ where $a_l,b_l\in F^n$ are the columns of $A$ and $B$ and $c_l\in F^n$ the columns of $C$. (a) The functionals $b_l$ span the dual space of $F^n$. Otherwise some nonzero $y$ has $b_l\cdot y=0$ for all $l$, and then $xy\equiv0$ for all $x$, which is false for $x=1$ and a nonzero $y$ of degree below $n$. After renumbering, $b_1,\dots,b_n$ is a basis of the dual space. Let $y^{(1)},\dots,y^{(n)}$ be the dual basis of $F^n$, that is $b_l\cdot y^{(m)}=\delta_{lm}$ for $l,m\le n$. These $n$ polynomials span all polynomials of degree below $n$. (b) For each $\lambda$ at least one $y^{(m)}$ is not divisible by $p_\lambda$, because the polynomial $1$ is a combination of them and $p_\lambda\nmid1$. For a polynomial $v$ let $\operatorname{cov}(v)$ be the set of $\lambda$ with $p_\lambda\nmid v$. Claim: for vectors $v,w$ there is $\alpha\in F$ with $\operatorname{cov}(v+\alpha w)=\operatorname{cov}(v)\cup\operatorname{cov}(w)$. Fix $\lambda$. If $\lambda\in\operatorname{cov}(v)\setminus\operatorname{cov}(w)$, then $\lambda\in\operatorname{cov}(v+\alpha w)$ for every $\alpha$. If $\lambda\in\operatorname{cov}(w)\setminus\operatorname{cov}(v)$, then $\lambda\in\operatorname{cov}(v+\alpha w)$ for every $\alpha\ne0$. If $\lambda$ is in both sets, then $\lambda\notin\operatorname{cov}(v+\alpha w)$ for at most one value of $\alpha$: two values $\alpha\ne\beta$ would give $p_\lambda\mid(\alpha-\beta)w$. So at most $q$ values of $\alpha$ are bad, and an infinite field has a good one. By repeating this, for any vectors $v_1,\dots,v_t$ a linear combination covers $\operatorname{cov}(v_1)\cup\dots\cup\operatorname{cov}(v_t)$. (c) Choose for each $\lambda$ one $y^{(m_\lambda)}$ that is not divisible by $p_\lambda$. Let $T=\{m_1,\dots,m_q\}$, a set of at most $q$ indices. By (b) there is a combination $y=\sum_{m\in T}\alpha_my^{(m)}$ not divisible by any $p_\lambda$, so $\gcd(y,p)=1$. (d) The multiplication $x\mapsto xy\bmod p$ is invertible, so its matrix has rank $n$. This matrix is $\sum_l(b_l\cdot y)\,c_l\,a_l^{\mathsf T}$. For $l\le n$ with $l\notin T$, $b_l\cdot y=\sum_{m\in T}\alpha_m\delta_{lm}=0$. So at most $r-(n-|T|)\le r-n+q$ terms are nonzero, each of rank at most 1. Hence $n\le r-n+q$, that is $r\ge2n-q$.

**Corollary C4.4.6.4.36 (the rank may depend on the field).** The tensor of the cyclic convolution of degree 5 has rank 8 over $\mathbb Q$, 7 over $\mathbb R$ and 5 over $\mathbb C$. By contrast the rank of a matrix, a tensor with $s=1$, does not change when the field is enlarged.

Node: 4.6.4-cor-field · Lean: not yet stated

The ranks 8, 7 and 5 come from Theorem W and the factorizations of $u^5-1$ over the three fields. The factorization over $\mathbb R$ uses $\varphi=\frac12(1+\sqrt5)$: $u^5-1=(u-1)(u^2+\varphi u+1)(u^2-\varphi^{-1}u+1)$.

The real factorization can be checked by multiplying the two quadratics. The coefficient of $u^3$ is $\varphi-\varphi^{-1}=1$, since $\varphi^{-1}=\varphi-1$. The coefficient of $u^2$ is $1+1-\varphi\varphi^{-1}=1$. The coefficient of $u$ is $\varphi-\varphi^{-1}=1$. So the product is $u^4+u^3+u^2+u+1$, and times $u-1$ it gives $u^5-1$.

### Algorithms and programs

**Algorithm C4.4.6.4.37 (Horner's rule).** The input is coefficients $u_n,\dots,u_0$ and a number $x$. The output is $u(x)=u_nx^n+\dots+u_0$.

Node: 4.6.4-alg-horner · Lean: `Polynomial.eval_eq_sum_range` states the sum form of the value; the scheme itself is not yet stated

Horner's rule is the nesting of the sum. Write $u(x)=(\dots((u_nx+u_{n-1})x+u_{n-2})\dots)x+u_0$. Each coefficient enters by one multiplication and one addition. No power of $x$ is stored.

In pseudocode the rule is one loop with one multiplication and one addition per coefficient.

```text
HORNER(u[n..0], x):
  a := u[n]
  for j := n-1 down to 0:
      a := a*x + u[j]
  return a
```

The loop keeps one fact true: after the step for index $j$, the variable $a$ equals $u_nx^{n-j}+u_{n-1}x^{n-j-1}+\dots+u_j$, the quotient of $u$ by $x^j$ with the lower terms dropped, evaluated at $x$.

A quartic with a zero coefficient shows the loop. Let $u=2x^4-5x^3+0x^2+7x-3$ and $x=3$. The values of $a$ are $2$, then $2\cdot3-5=1$, then $1\cdot3+0=3$, then $3\cdot3+7=16$, then $16\cdot3-3=45$. Direct check: $2\cdot81-5\cdot27+21-3=162-135+18=45$.

Correctness follows from the invariant: before the loop $a=u_n$, which is the invariant for $j=n$. One pass turns $a_{j+1}$ into $a_{j+1}x+u_j$, which is the invariant for $j$. At $j=0$ the invariant is $u(x)$. The values of $a$ are also the coefficients of the quotient of $u$ by $x-x_0$ (this is the remainder theorem above).

The cost is $n$ multiplications and $n$ additions. Theorem C4.4.6.4.17 on the optimality of Horner's rule (cited, not proved here) says that no scheme with fewer multiplications or fewer additions exists for a general $u$ of degree $n$ when the scheme uses only the field operations and takes the coefficients as inputs.

Dividing again and again by $x-x_0$ is Horner's rule repeated, and it gives the shift of the argument.

**Algorithm C4.4.6.4.38 (the Taylor shift by synthetic division).** The input is $u_0,\dots,u_n$ and a number $x_0$. The output is $v_0,\dots,v_n$ with $u(x+x_0)=\sum v_kx^k$.

Node: 4.6.4-alg-newton-shift · Lean: `Polynomial.taylor`, `Polynomial.taylor_coeff` and `Polynomial.taylor_eval` from Mathlib state the object; the pass scheme is not yet stated

Dividing $u$ by $x-x_0$ with the remainder $r_0$ gives $u=(x-x_0)q+r_0$. Repeating on $q$ gives $r_1$, and so on. The remainders $r_k$ are the coefficients of $u$ in powers of $x-x_0$, that is the numbers $v_k$. Each division is one Horner run that stores its partial values in place.

The passes are two nested loops on one array.

```text
SHIFT(c[0..n], x0):
  for k := 0 to n-1:
      for j := n-1 down to k:
          c[j] := c[j] + x0*c[j+1]
  return c
```

What each pass leaves behind is this: after pass $k$ the entries $c_0,\dots,c_k$ are final, and $c_k,\dots,c_n$ are the coefficients of the quotient of $u$ after $k+1$ divisions.

A cubic shifted by $2$ shows the passes. Let $u=x^3+2x^2-3x+4$, so $c=(4,-3,2,1)$, and $x_0=2$. Pass 0 gives $c_2=2+2\cdot1=4$, $c_1=-3+2\cdot4=5$, $c_0=4+2\cdot5=14$, so $c=(14,5,4,1)$. Pass 1 gives $c_2=4+2=6$ and $c_1=5+2\cdot6=17$, so $c=(14,17,6,1)$. Pass 2 gives $c_2=6+2=8$, so $c=(14,17,8,1)$. Hence $u(x+2)=x^3+8x^2+17x+14$. Check at $x=1$: $u(3)=27+18-9+4=40$ and $1+8+17+14=40$.

Correctness is an induction on the passes. Pass $k$ is the Horner run for the polynomial $q_k$ with the coefficients $c_k,\dots,c_n$. It leaves in $c_k$ the remainder $q_k(x_0)=r_k$ and in $c_{k+1},\dots,c_n$ the coefficients of $q_{k+1}$. Since $u=\sum_kr_k(x-x_0)^k$ by induction on the passes, the final $c_k$ equal $r_k=v_k$.

The cost is $\binom{n+1}2$ multiplications and as many additions. For $n=3$ this is 6 and 6, as in the run.

The scaling of Theorem C4.4.6.4.6 replaces the multiplications of the passes by additions. It needs the powers of $x_0$ and one division per entry.

The adapted scheme of degree 4 splits into a preparation, which is paid once, and an evaluation, which is paid at every point.

**Algorithm C4.4.6.4.39 (the coefficient adaptation of a quartic).** The input is $u_0,\dots,u_4$ with $u_4\ne0$. The output is $\alpha_0,\dots,\alpha_4$ for the scheme with 3 multiplications of Theorem C4.4.6.4.7.

Node: 4.6.4-alg-preconditioning · Lean: not yet stated

The computation of the $\alpha_j$ is paid once for the polynomial. Each later value $u(x)$ saves one multiplication relative to Horner's rule.

Preparation and evaluation are separate routines, so that the first is paid once.

```text
ADAPT(u[0..4]):
  a0 := (u[3]/u[4] - 1) / 2
  b  := u[2]/u[4] - a0*(a0 + 1)
  a1 := u[1]/u[4] - a0*b
  a2 := b - 2*a1
  a3 := u[0]/u[4] - a1*(a1 + a2)
  return (a0, a1, a2, a3, u[4])

EVAL(alpha, x):
  y := (x + a0)*x + a1
  return ((y + x + a2)*y + a3) * a4
```

The point of ADAPT is that afterwards the identity $u(x)=((y+x+\alpha_2)y+\alpha_3)\alpha_4$ with $y=(x+\alpha_0)x+\alpha_1$ holds as polynomials in $x$. The proof is in Theorem C4.4.6.4.7.

A quartic with $u_4=3$ shows the preparation and two evaluations. Let $u=3x^4-3x^3+15x^2-9x+9$. Then $u_3/u_4=-1$, so $\alpha_0=\frac12(-1-1)=-1$. Next $b=5-(-1)\cdot0=5$, $\alpha_1=-3-(-1)\cdot5=2$, $\alpha_2=5-4=1$ and $\alpha_3=3-2\cdot3=-3$. So $\alpha=(-1,2,1,-3,3)$. At $x=2$: $y=(2-1)\cdot2+2=4$ and $u(2)=((4+2+1)\cdot4-3)\cdot3=75$. At $x=-3$: $y=(-4)(-3)+2=14$ and $u(-3)=((14-3+1)\cdot14-3)\cdot3=495$. Direct values: $u(2)=48-24+60-18+9=75$ and $u(-3)=243+81+135+27+9=495$.

Correctness is the identity of Theorem C4.4.6.4.7, and the run above shows it at two points.

ADAPT costs 4 divisions, one halving, one doubling and 3 multiplications, and each call of EVAL costs 3 multiplications and 5 additions. Horner's rule needs 4 multiplications, so after $m$ values the adapted scheme has saved $m$ multiplications and paid the cost of ADAPT once. The division by $u_4$ makes the scheme unsuitable when $|u_4|$ is tiny.

**Algorithm C4.4.6.4.40 (interpolation in Newton's form).** The input is distinct points $x_0,\dots,x_n$ and values $y_0,\dots,y_n$. The output is the coefficients $\alpha_0,\dots,\alpha_n$ of the Newton form and a routine that gives the value at any $x$.

Node: 4.6.4-alg-interpolation · Lean: not yet stated

The table of divided differences is stored in one array. Pass $k$ turns the entries $j\ge k$ into the divided differences of order $k$. The entry $k$ is then final.

The table is built in place, and the nested evaluation is Horner's rule with shifted nodes.

```text
NEWTON_COEFFS(x[0..n], y[0..n]):
  a := copy of y
  for k := 1 to n:
      for j := n down to k:
          a[j] := (a[j] - a[j-1]) / (x[j] - x[j-k])
  return a

NEWTON_VALUE(a, x[0..n], t):
  v := a[n]
  for k := n-1 down to 0:
      v := v*(t - x[k]) + a[k]
  return v
```

The table is correct pass by pass: after pass $k$ the polynomial $\alpha_k(x-x_0)\cdots(x-x_{k-1})+\dots+\alpha_0$ built from the entries $a_0,\dots,a_k$ takes the values $y_0,\dots,y_k$ at $x_0,\dots,x_k$. The proof is in Theorem C4.4.6.4.25.

The points and values of Theorem C4.4.6.4.25 show the passes. Let the points be $0,1,3,4$ and the values $2,-1,5,11$. The array starts as $(2,-1,5,11)$. Pass 1 divides by $x_j-x_{j-1}$, namely $1,2,1$ for $j=1,2,3$ taken in the order $3,2,1$: entry 3 becomes $(11-5)/1=6$, entry 2 becomes $(5-(-1))/2=3$, entry 1 becomes $(-1-2)/1=-3$, giving $(2,-3,3,6)$. Pass 2 divides by $x_j-x_{j-2}$, namely $3-0=3$ and $4-1=3$: entry 3 becomes $(6-3)/3=1$, entry 2 becomes $(3-(-3))/3=2$, giving $(2,-3,2,1)$. Pass 3 divides by $x_3-x_0=4$: entry 3 becomes $(1-2)/4=-\frac14$. So $\alpha=(2,-3,2,-\frac14)$. Value at $t=2$: $v=-\frac14$, then $-\frac14(2-3)+2=\frac94$, then $\frac94(2-1)-3=-\frac34$, then $-\frac34\cdot2+2=\frac12$. The polynomial is $2-3x+2x(x-1)-\frac14x(x-1)(x-3)$. At the four points it gives $2$, $-1$, $5$ and $11$. At $t=2$ Lagrange's formula also gives $\frac12$.

The update is the recurrence of Theorem C4.4.6.4.25. The routine NEWTON_VALUE is Horner's rule with the shifted nodes.

The coefficients cost $\frac12(n^2+n)$ divisions and $n^2+n$ subtractions; $n$ multiplications and $2n$ additions per value. For $n=3$ this is 6 divisions and 12 subtractions, then 3 multiplications and 6 additions.

Evaluating one polynomial at many points raises the question whether the shared structure of the remainders can be used.

**Algorithm C4.4.6.4.41 (multipoint evaluation by a remainder tree).** The input is a polynomial $f$ and points $p_1,\dots,p_m$. The output is $f(p_1),\dots,f(p_m)$.

Node: 4.6.4-alg-fast-multipoint · Lean: not yet stated

The method is standard. The section mentions fast multipoint evaluation only as a goal, and the time bound below is cited without proof. By the remainder theorem $f(p)=f\bmod(x-p)$. If $g$ divides $h$, then $f\bmod g=(f\bmod h)\bmod g$. So $f$ is first reduced modulo the product of all $x-p_i$, and then the remainder is reduced modulo the products of two halves, and so on down to the factors $x-p_i$.

A remainder tree is built from the bottom and then descended, reducing the remainder at each node.

```text
BUILD(points):                 # a binary tree; leaf i holds x - p_i
  node.poly := product of the polynomials of its two children

DOWN(node, r):                 # r is the remainder passed from above
  r := r mod node.poly
  if node is a leaf: output r (a constant)
  else: DOWN(left, r); DOWN(right, r)

MULTIPOINT(f, points):
  T := BUILD(points)
  DOWN(T.root, f)
```

The descent keeps two facts true: at each node, $r$ equals $f\bmod(\text{node.poly})$, and the node polynomial is $\prod(x-p_i)$ over the points below the node.

Four points and a quintic show the descent. Let $f=-4x^5+x^4+5x^3-2x+3$ and the points $1,2,-1,3$. The left node is $(x-1)(x-2)=x^2-3x+2$ and the right node is $(x+1)(x-3)=x^2-2x-3$. The root is their product $x^4-5x^3+5x^2+5x-6$. The remainder of $f$ modulo the root is $r_0=-70x^3+115x^2+69x-111$. Modulo the left node, $r_0$ has the remainder $-76x+79$. Modulo the right node, $r_0$ has the remainder $-191x-186$. The leaves give $-76+79=3$ at $1$, $-152+79=-73$ at $2$, $191-186=5$ at $-1$ and $-573-186=-759$ at $3$. Direct evaluation of $f$ gives $3$, $-73$, $5$ and $-759$.

Correctness is an induction on the depth with the rule $g\mid h\Rightarrow f\bmod g=(f\bmod h)\bmod g$, and the remainder theorem at the leaves.

For the cost, let $n=\deg f$. The tree has $\lceil\log_2m\rceil+1$ levels. With the schoolbook product and division, the first reduction of $f$ costs $O(nm)$, and a level whose nodes have degree about $m/2^d$ costs $O(m^2/2^d)$ for the products and the remainders. The levels sum to $O(m^2+nm)$, the same order as $m$ runs of Horner's rule, so this form gains nothing. With a fast product of $M(m)$ operations the total is $O(M(m)\log m)$; this bound is cited and not proved here.

The factorization of $u^4-1$ turns the Chinese remainder theorem into a concrete scheme for the cyclic convolution, the case $n=4$ of Winograd's theorem.

**Algorithm C4.4.6.4.42 (a cyclic convolution of length 4 with 5 multiplications).** The input is $x=(x_0,\dots,x_3)$ fixed and known in advance, and $y=(y_0,\dots,y_3)$. The output is $w_k=\sum_{i+j\equiv k\ (4)}x_iy_j$ for $k=0,\dots,3$.

Node: 4.6.4-(69) · Lean: not yet stated

The cyclic convolution of length 4 is the product in $\mathbb Q[u]/(u^4-1)$, and $u^4-1=(u-1)(u+1)(u^2+1)$. The residue of the product modulo $u-1$ is $x(1)y(1)$, one multiplication. The residue modulo $u+1$ is $x(-1)y(-1)$, one more. Modulo $u^2+1$ the residues are $a+bu$ and $c+du$ with $a=x_0-x_2$, $b=x_1-x_3$, $c=y_0-y_2$, $d=y_1-y_3$, and their product is $(ac-bd)+(ad+bc)u$. The identities $ac-bd=(a-b)c+b(c-d)$ and $ad+bc=(a+b)d+b(c-d)$ give it with the three products $(a-b)c$, $(a+b)d$ and $b(c-d)$. The Chinese remainder theorem joins the three residues. Its constants $\frac14$ and $\frac12$ are put into the factors that depend on $x$ alone, which are formed once.

The only multiplications are the five by factors that depend on $x$, which are formed once.

```text
CONV4(x, y):            # f1..f5 depend on x only and are prepared once
  f1 := (x0 + x1 + x2 + x3)/4
  f2 := (x0 - x1 + x2 - x3)/4
  a := x0 - x2;  b := x1 - x3
  f3 := (a - b)/2;  f4 := (a + b)/2;  f5 := b/2
  e := y0 + y2;  o := y1 + y3
  c := y0 - y2;  d := y1 - y3
  g := c - d
  p1 := f1*(e + o);  p2 := f2*(e - o)
  p3 := f3*c;  p4 := f4*d;  p5 := f5*g
  h0 := p3 + p5;  h1 := p4 + p5
  s := p1 + p2;  t := p1 - p2
  w0 := s + h0;  w2 := s - h0
  w1 := t + h1;  w3 := t - h1
  return (w0, w1, w2, w3)
```

The products carry the residues of the three factors: after the products, $4p_1=x(1)y(1)$ and $4p_2=x(-1)y(-1)$, and $2h_0+2h_1u$ is the residue $xy\bmod(u^2+1)$. Each later line only recombines these residues.

The numbers of Definition C4.4.6.4.33 serve again. Let $x=(2,-1,3,5)$ and $y=(4,0,-2,1)$. The prepared factors are $f_1=\frac94$, $f_2=\frac14$, $f_3=\frac52$, $f_4=-\frac72$ and $f_5=-3$, from $a=-1$ and $b=-6$. On $y$: $e=2$, $o=1$, $c=6$, $d=-1$ and $g=7$. The products are $p_1=\frac{27}4$, $p_2=\frac14$, $p_3=15$, $p_4=\frac72$ and $p_5=-21$. Then $h_0=-6$, $h_1=-\frac{35}2$, $s=7$, $t=\frac{13}2$, and $w=(1,-11,13,24)$. Direct check: $w_0=x_0y_0+x_1y_3+x_2y_2+x_3y_1=8-1-6+0=1$, $w_1=x_0y_1+x_1y_0+x_2y_3+x_3y_2=0-4+3-10=-11$, $w_2=x_0y_2+x_1y_1+x_2y_0+x_3y_3=-4+0+12+5=13$, $w_3=x_0y_3+x_1y_2+x_2y_1+x_3y_0=2+2+0+20=24$.

Correctness comes from the Chinese remainder theorem. The polynomials $\varepsilon_1=\frac14(1+u+u^2+u^3)$, $\varepsilon_{-1}=\frac14(1-u+u^2-u^3)$ and $\varepsilon_i=\frac12(1-u^2)$ are $1$ modulo one of the factors $u-1$, $u+1$, $u^2+1$ and $0$ modulo the other two. So every $v$ of degree below 4 satisfies $v\equiv v(1)\varepsilon_1+v(-1)\varepsilon_{-1}+(v\bmod(u^2+1))\varepsilon_i\pmod{u^4-1}$, by the Chinese remainder theorem. For $v=xy\bmod(u^4-1)$ the three residues are $4p_1$, $4p_2$ and $2h_0+2h_1u$, by the identities of the idea. So $w\equiv p_1(1+u+u^2+u^3)+p_2(1-u+u^2-u^3)+(h_0+h_1u)(1-u^2)$. The coefficients of $u^0,u^1,u^2,u^3$ are $s+h_0$, $t+h_1$, $s-h_0$ and $t-h_1$, which are the outputs.

The scheme uses 5 multiplications by quantities that depend on $x$ only, and 15 additions and subtractions: 7 on $y$ ($e$, $o$, $c$, $d$, $g$, $e+o$, $e-o$) and 8 after the products. The direct sums use 16 multiplications and 12 additions. The rank of this tensor over $\mathbb Q$ is 5 by Theorem C4.4.6.4.35 and the factorization of $u^4-1$ into 3 irreducible factors of degrees $1$, $1$ and $2$, as $2\cdot4-3=5$. So no normal scheme over $\mathbb Q$ uses fewer products.

A side-by-side run on one quartic shows what the adapted scheme saves.

**Example C4.4.6.4.43 (Horner's rule and the scheme of Motzkin on one quartic).** The polynomial $u=2x^4+10x^3+14x^2+6x+8$ at $x=3$, once by Algorithm C4.4.6.4.37 and once by the adapted scheme of Theorem C4.4.6.4.7.

Node: 4.6.4-ex-horner-run · Lean: not yet stated

Horner's rule gives the values of $a$ in turn, namely $2$, $2\cdot3+10=16$, $16\cdot3+14=62$, $62\cdot3+6=192$ and $192\cdot3+8=584$. That is 4 multiplications and 4 additions.

For the adapted scheme, ADAPT of Algorithm C4.4.6.4.39 gives $\alpha_0=\frac12(5-1)=2$, $\beta=7-2\cdot3=1$, $\alpha_1=3-2\cdot1=1$, $\alpha_2=1-2=-1$, $\alpha_3=4-1\cdot0=4$ and $\alpha_4=2$. So $u(x)=((y+x-1)y+4)\cdot2$ with $y=(x+2)x+1$.

At $x=3$ the adapted scheme runs as follows: $y=(3+2)\cdot3+1=16$, then $(16+3-1)\cdot16=288$, then $288+4=292$, then $292\cdot2=584$. That is 3 multiplications and 5 additions, one multiplication fewer than Horner's rule and one addition more.

Direct evaluation confirms the value: $u(3)=162+270+126+18+8=584$. The two schemes also agree at $x=-3,\dots,4$, with the values $8,4,8,8,40,188,584,1408$.

### The exercises

The exercises fall into groups, and the first group is the place to begin. Exercises 1 to 8 are hand work on the evaluation schemes, the shift of the argument and tabulation: Exercise 5 counts the operations of the second-order rule, Exercise 6 halves the powers needed for the shift, and Exercise 7 finds the starting values for tabulation. Exercises 9 to 12 concern the permanent and matrix products, and 11 and 12 are research questions. Exercises 13 to 17 concern transforms and interpolation; Exercises 14 and 15, the Fourier transform in layers and divided differences, are among the most instructive. Exercises 18 to 24 work with adapted coefficients: Exercise 18 gives a variant of the quartic scheme, Exercise 23 is the theorem of Eve that Theorem C4.4.6.4.10 cites, and Exercise 24 asks for the parameters of a scheme of that theorem. The proofs of the lower bounds are tested by Exercises 25 to 40: Exercise 27 is the dimension count for all polynomials of degree $n$, Exercise 28 the lemma on parameters, Exercise 29 the union lemma, Exercise 30 the sharpening of Theorem M to $2m$, and Exercise 38 the optimality of Horner's rule. Exercise 42 shows that integer coefficients escape the bounds, and Exercise 43 does the geometric sum without division. Exercises 45 to 67 concern bilinear forms, tensor rank, convolution and matrix multiplication, and Exercise 49, on the rank of a matrix, is a good place to start. Exercises 68 to 74 lead further, to chains with division, to the decision of tensor rank and to a lower bound for the discrete Fourier transform.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.6.4-1 | 15 |  | K5 | not yet stated | X2, Exercise 4.6.4-1 |
| 4.6.4-2 | 20 | ▶ M | K5 | not yet stated | X2, Exercise 4.6.4-2 |
| 4.6.4-3 | 20 |  | K5 | not yet stated | X2, Exercise 4.6.4-3 |
| 4.6.4-4 | 20 | M | K3 | not yet stated | X2, Exercise 4.6.4-4 |
| 4.6.4-5 | 15 | M | K3 | not yet stated | X2, Exercise 4.6.4-5 |
| 4.6.4-6 | 22 |  | K5 | not yet stated | X2, Exercise 4.6.4-6 |
| 4.6.4-7 | 25 | M | K3 | not yet stated | X2, Exercise 4.6.4-7 |
| 4.6.4-8 | 20 | M | K5 | not yet stated | X2, Exercise 4.6.4-8 |
| 4.6.4-9 | 25 | M | K1 | not yet stated | X2, Exercise 4.6.4-9 |
| 4.6.4-10 | 21 | M | K3 | not yet stated | X2, Exercise 4.6.4-10 |
| 4.6.4-11 | 46 | M | K9 | not yet stated | X2, Exercise 4.6.4-11 |
| 4.6.4-12 | 50 | M | K9 | not yet stated | X2, Exercise 4.6.4-12 |
| 4.6.4-13 | 23 | M | K3 | not yet stated | X2, Exercise 4.6.4-13 |
| 4.6.4-14 | 28 | ▶ HM | K1 | not yet stated | X2, Exercise 4.6.4-14 |
| 4.6.4-15 | 28 | ▶ HM | K1 | not yet stated | X2, Exercise 4.6.4-15 |
| 4.6.4-16 | 22 | M | K5 | not yet stated | X2, Exercise 4.6.4-16 |
| 4.6.4-17 | 20 | M | K1 | not yet stated | X2, Exercise 4.6.4-17 |
| 4.6.4-18 | 20 | M | K3 | not yet stated | X2, Exercise 4.6.4-18 |
| 4.6.4-19 | 24 | ▶ M | K3 | not yet stated | X2, Exercise 4.6.4-19 |
| 4.6.4-20 | 21 | ▶ | K6 | not yet stated | X2, Exercise 4.6.4-20 |
| 4.6.4-21 | 20 |  | K3 | not yet stated | X2, Exercise 4.6.4-21 |
| 4.6.4-22 | 18 |  | K3 | not yet stated | X2, Exercise 4.6.4-22 |
| 4.6.4-23 | 30 | HM | K1 | not yet stated | X2, Exercise 4.6.4-23 |
| 4.6.4-24 | 24 | ▶ M | K3 | not yet stated | X2, Exercise 4.6.4-24 |
| 4.6.4-25 | 20 | M | K3 | not yet stated | X2, Exercise 4.6.4-25 |
| 4.6.4-26 | 21 | ▶ M | K3 | not yet stated | X2, Exercise 4.6.4-26 |
| 4.6.4-27 | 22 | M | K1 | not yet stated | X2, Exercise 4.6.4-27 |
| 4.6.4-28 | 20 | HM | K1 | not yet stated | X2, Exercise 4.6.4-28 |
| 4.6.4-29 | 20 | ▶ M | K1 | not yet stated | X2, Exercise 4.6.4-29 |
| 4.6.4-30 | 28 | ▶ M | K1 | not yet stated | X2, Exercise 4.6.4-30 |
| 4.6.4-31 | 23 | M | K1 | not yet stated | X2, Exercise 4.6.4-31 |
| 4.6.4-32 | 24 | M | K5 | not yet stated | X2, Exercise 4.6.4-32 |
| 4.6.4-33 | 25 | ▶ M | K1 | not yet stated | X2, Exercise 4.6.4-33 |
| 4.6.4-34 | 26 | M | K1 | not yet stated | X2, Exercise 4.6.4-34 |
| 4.6.4-35 | 25 | ▶ M | K1 | not yet stated | X2, Exercise 4.6.4-35 |
| 4.6.4-36 | 27 | M | K1 | not yet stated | X2, Exercise 4.6.4-36 |
| 4.6.4-37 | 21 | M | K1 | not yet stated | X2, Exercise 4.6.4-37 |
| 4.6.4-38 | 32 | ▶ HM | K1 | not yet stated | X2, Exercise 4.6.4-38 |
| 4.6.4-39 | 29 | M | K1 | not yet stated | X2, Exercise 4.6.4-39 |
| 4.6.4-40 | 41 | M | K2 | not yet stated | X2, Exercise 4.6.4-40 |
| 4.6.4-41 | 22 |  | K5 | not yet stated | X2, Exercise 4.6.4-41 |
| 4.6.4-42 | 36 |  | K1 | not yet stated | X2, Exercise 4.6.4-42 |
| 4.6.4-43 | 22 |  | K5 | not yet stated | X2, Exercise 4.6.4-43 |
| 4.6.4-44 | 25 | ▶ M | K1 | not yet stated | X2, Exercise 4.6.4-44 |
| 4.6.4-45 | 22 | ▶ HM | K1 | not yet stated | X2, Exercise 4.6.4-45 |
| 4.6.4-46 | 28 | M | K1 | not yet stated | X2, Exercise 4.6.4-46 |
| 4.6.4-47 | 25 | M | K1 | not yet stated | X2, Exercise 4.6.4-47 |
| 4.6.4-48 | 21 | M | K1 | not yet stated | X2, Exercise 4.6.4-48 |
| 4.6.4-49 | 25 | ▶ HM | K1 | not yet stated | X2, Exercise 4.6.4-49 |
| 4.6.4-50 | 20 | HM | K1 | not yet stated | X2, Exercise 4.6.4-50 |
| 4.6.4-51 | 24 | ▶ M | K5 | not yet stated | X2, Exercise 4.6.4-51 |
| 4.6.4-52 | 25 | M | K1 | not yet stated | X2, Exercise 4.6.4-52 |
| 4.6.4-53 | 40 | HM | K5 | not yet stated | X2, Exercise 4.6.4-53 |
| 4.6.4-54 | 23 | M | K3 | not yet stated | X2, Exercise 4.6.4-54 |
| 4.6.4-55 | 22 | HM | K3 | not yet stated | X2, Exercise 4.6.4-55 |
| 4.6.4-56 | 32 | M | K1 | not yet stated | X2, Exercise 4.6.4-56 |
| 4.6.4-57 | 20 | M | K5 | not yet stated | X2, Exercise 4.6.4-57 |
| 4.6.4-58 | 28 | HM | K1 | not yet stated | X2, Exercise 4.6.4-58 |
| 4.6.4-59 | 40 | ▶ M | K5 | not yet stated | X2, Exercise 4.6.4-59 |
| 4.6.4-60 | 27 | M | K1 | not yet stated | X2, Exercise 4.6.4-60 |
| 4.6.4-61 | 26 | M | K1 | not yet stated | X2, Exercise 4.6.4-61 |
| 4.6.4-62 | 24 | M | K1 | not yet stated | X2, Exercise 4.6.4-62 |
| 4.6.4-63 | 30 | HM | K1 | not yet stated | X2, Exercise 4.6.4-63 |
| 4.6.4-64 | 30 | M | K1 | not yet stated | X2, Exercise 4.6.4-64 |
| 4.6.4-65 | 27 | ▶ M | K1 | not yet stated | X2, Exercise 4.6.4-65 |
| 4.6.4-66 | 33 | HM | K1 | not yet stated | X2, Exercise 4.6.4-66 |
| 4.6.4-67 | 40 | HM | K1 | not yet stated | X2, Exercise 4.6.4-67 |
| 4.6.4-68 | 45 | M | K9 | not yet stated | X2, Exercise 4.6.4-68 |
| 4.6.4-69 | 27 | ▶ HM | K1 | not yet stated | X2, Exercise 4.6.4-69 |
| 4.6.4-70 | 25 | ▶ HM | K1 | not yet stated | X2, Exercise 4.6.4-70 |
| 4.6.4-71 | 30 | ▶ HM | K1 | not yet stated | X2, Exercise 4.6.4-71 |
| 4.6.4-72 | 48 | M | K9 | not yet stated | X2, Exercise 4.6.4-72 |
| 4.6.4-73 | 25 | HM | K1 | not yet stated | X2, Exercise 4.6.4-73 |
| 4.6.4-74 | 35 | HM | K1 | not yet stated | X2, Exercise 4.6.4-74 |

### Lean

The Lean files of the project say nothing yet about Section 4.6.4, so what can be stated formally rests on Mathlib. Mathlib has the remainder on division by $X-a$ as the value at $a$, the Taylor shift with its coefficients and value, the value of a polynomial as a sum over its coefficients, Lagrange interpolation with its characterizing properties, the Vandermonde determinant, the permanent and the product rule for determinants. These cover the remainder theorem, the shift, Lagrange's formula and the permanent, but they count nothing, since Mathlib does not measure the cost of evaluating a polynomial. Polynomial chains, the bounds on their freedom, tensor rank, the scheme of Strassen and Winograd and Horner's scheme as a program are not formalized, so every cost claim in this chapter rests on the proofs given in it.

### Notes and history

Most of the results above are proved in full: the remainder rule, the schemes of Theorems C4.4.6.4.2 to C4.4.6.4.4 and the Taylor shift, the quartic, sextic and Pan schemes, the criterion of Theorem E, Lemmas C4.4.6.4.12 and C4.4.6.4.13, the bound $2m+1$ of Theorem M, Theorem A, the scheme of Strassen and Winograd for $2\times2$ matrices, Yates's layers, Lagrange's and Newton's forms, Shamir's sharing, Lemma T, the three rules for products of polynomials, the scheme for the cyclic convolution of length 4, and Theorem W with its corollary over an infinite field. The following are cited without proof: the sharpening of Theorem M to $2m$ (Exercise 4.6.4-30), on which the multiplication bound of Theorem C rests for even $n$; the theorem of Eve behind the shift in Theorem E (Exercise 4.6.4-23); the optimality of Horner's rule (Exercise 4.6.4-38) with Borodin's uniqueness result; and the fast form of the remainder tree.

The degree-of-freedom bound is due to Motzkin (1954) and the bound on additions to Belaga (1958). Pan proved the optimality of Horner's rule (1962), Eve the theorem used for the shift in Theorem E (1964), Winograd the inner-product scheme (1967) and the rank theorem (1975), and Strassen the scheme for $2\times2$ matrices (1968). The layered sums go back to Yates (1937) and the sharing of a secret to Shamir (1979).
