---
title: Solutions to Chapter 8
sources: [Knu97, FlSe09, dBr81, GrKn90]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 8: Cauchy's formula, residues and coefficients

### Section 8.1: Cauchy's formula and its consequences

**Exercise 8.1-1.** The integrand is $\cos z$ divided by a power of $z-1$, so Cauchy's formula for the second derivative applies on any circle that contains $1$. The function $\cos z$ is entire and $1$ lies inside $C(0,3)$, so
$$\oint_{C(0,3)}\frac{\cos z}{(z-1)^3}\,dz=\frac{2\pi i}{2!}\,\frac{d^2}{dz^2}\cos z\Big|_{z=1}=\pi i\cdot(-\cos1)=-1.6974098\,i.$$
On $C(0,\frac12)$ the point $1$ is outside. The function $\cos z/(z-1)^3$ is analytic on the disc $|z|<1$, which contains the circle, so its integral is $0$ by Cauchy's theorem for a disc, Theorem P5.7.85.

**Exercise 8.1-2.** The Taylor series of a rational function about $c$ converges exactly on the largest disc about $c$ that contains no pole, so the radius is the distance from $c$ to the nearest pole. The Taylor theorem gives convergence on that disc, because the function is analytic there. It gives nothing larger: the sum of a series converging on a larger disc would be analytic there and equal to the function near $c$, hence on the disc minus the poles by the identity theorem, and it would be bounded near the pole, where the function is not. This is the argument of the example on $1/(1+z^2)$ in Section 8.1. Here $z^2-2z+5=(z-1)^2+4$ vanishes at $z=1\pm2i$, and the numerator $1$ does not vanish there, so these are poles. About $c=0$ the distance is $|1\pm2i|=\sqrt5=2.2361$. About $c=3$ it is $|2\mp2i|=\sqrt8=2.8284$.

**Exercise 8.1-3.** Write $\binom{2n}n$ as a coefficient, express the coefficient as an integral over the unit circle, and recognise the integrand as a power of a cosine. By the binomial theorem $\binom{2n}n=[z^n](1+z)^{2n}$, and the coefficient formula on $C(0,1)$ gives
$$\binom{2n}n=\frac1{2\pi i}\oint_{C(0,1)}\frac{(1+z)^{2n}}{z^{n+1}}\,dz=\frac1{2\pi}\int_0^{2\pi}(1+e^{i\theta})^{2n}e^{-in\theta}\,d\theta.$$
Since $1+e^{i\theta}=e^{i\theta/2}(e^{-i\theta/2}+e^{i\theta/2})=2\cos\frac\theta2\,e^{i\theta/2}$, the power is $(1+e^{i\theta})^{2n}=4^n\cos^{2n}\frac\theta2\,e^{in\theta}$, and the factor $e^{in\theta}$ cancels $e^{-in\theta}$. So $\binom{2n}n=4^n\cdot\frac1{2\pi}\int_0^{2\pi}\cos^{2n}\frac\theta2\,d\theta$. Substitute $\varphi=\theta/2$: the integral becomes $2\int_0^\pi\cos^{2n}\varphi\,d\varphi$, and since $\cos^{2n}$ has period $\pi$ this is $\int_0^{2\pi}\cos^{2n}\varphi\,d\varphi$. Dividing by $4^n$ gives the claim. For $n=1$ both sides are $\frac12$, the mean of $\cos^2$.

**Exercise 8.1-4.** Bound the Taylor coefficients by Cauchy's estimates on a circle of radius $R$ and let $R\to\infty$; the coefficients of order above $k$ are then forced to vanish. Since $f$ is entire, the Taylor theorem gives $f(z)=\sum_ja_jz^j$ for all $z$, with $a_j=f^{(j)}(0)/j!$. On $|z|=R$ the maximum of $|f|$ is at most $A+BR^k$, so Cauchy's estimate gives
$$|a_j|\le\frac{A+BR^k}{R^j}=AR^{-j}+BR^{k-j}\qquad(R>0).$$
For $j>k$ both exponents are negative, and the right side tends to $0$ as $R\to\infty$. Hence $a_j=0$ for every $j>k$, and $f(z)=\sum_{j\le k}a_jz^j$ is a polynomial of degree at most $k$. For $k=0$ this is Liouville's theorem.

**Exercise 8.1-5.** Cauchy's formula at the centre says that $f(c)$ is the mean of $f$ over the circle, and a mean is at most the maximum; the second claim is the first applied to $1/f$. Put $w=c$ in Cauchy's formula. On the circle $z=c+Re^{i\theta}$ one has $dz/(z-c)=i\,d\theta$, so
$$f(c)=\frac1{2\pi i}\oint_{C(c,R)}\frac{f(z)}{z-c}\,dz=\frac1{2\pi}\int_0^{2\pi}f(c+Re^{i\theta})\,d\theta.$$
The modulus of an integral is at most the integral of the modulus, so $|f(c)|\le\frac1{2\pi}\int_0^{2\pi}|f(c+Re^{i\theta})|\,d\theta\le\max_{|z-c|=R}|f|$. For the second claim, $f$ is analytic and has no zero on a neighbourhood of the closed disc: the closed disc is compact and contains no zero, and the zeros near it form a closed set, so they keep a positive distance from the disc, and a slightly larger open disc is free of them. Then $g=1/f$ is analytic on that larger disc, and the first part gives $1/|f(c)|=|g(c)|\le\max|g|=1/\min_{|z-c|=R}|f|$, which is $|f(c)|\ge\min|f|$. The hypothesis cannot be dropped: $f(z)=z$ on $C(0,1)$ has $|f(0)|=0<1=\min|f|$.

**Exercise 8.1-6.** An entire function with values in a half plane can be composed with a map that sends the half plane into a disc, and Liouville's theorem then applies. Let $f$ be entire with $\operatorname{Re}f\ge0$. The function $g=e^{-f}$ is entire, by the chain rule, and
$$|g(z)|=e^{-\operatorname{Re}f(z)}\le e^0=1.$$
So $g$ is a bounded entire function, and by Liouville's theorem it is constant. Then $0=g'=-f'e^{-f}$, and $e^{-f}$ never vanishes, so $f'=0$ everywhere, and $f$ is constant by Theorem P5.7.40.

**Exercise 8.1-7.** The points $1/n$ tend to $0$, which lies inside the disc, so by the identity theorem a function analytic on $|z|<1$ is determined by its values at these points: guess a candidate from the values and test it on every subsequence.

(a) The value $n/(n^2+1)=\frac{1/n}{1+(1/n)^2}$ is $g(1/n)$ for $g(z)=z/(1+z^2)$, which is analytic on $|z|<1$ because its poles $\pm i$ are on the circle $|z|=1$. So $f=g$ works, and it is the only such function.

(b) Along even $n$ the values are $1/n$, so $f(z)=z$ at the points $1/n$ with $n$ even, which still tend to $0$. By the identity theorem $f(z)=z$ on the whole disc. But then $f(\frac13)=\frac13$, while the required value at $n=3$ is $-\frac13$. No such $f$ exists.

(c) Along even $n$ the values are $1/n^2=(1/n)^2$, so as in (b) the only candidate is $f(z)=z^2$. Then $f(1/n)=1/n^2$ for odd $n$ as well, but the required value is $1/(n^2+n)$, which is smaller. No such $f$ exists.

**Exercise 8.1-8.** The limit $f$ has a Cauchy integral on the circle, because uniform convergence lets the formula for $f_j$ pass to the limit, and a function given by a Cauchy integral is analytic. The function $f$ is continuous on the closed disc, as a uniform limit of continuous functions. For $|w-c|<R$ put
$$F(w)=\frac1{2\pi i}\oint_{C(c,R)}\frac{f(z)}{z-w}\,dz.$$
The proof of the Taylor theorem used of the integrand only that it is continuous on the circle: expanding $1/(z-w)$ in powers of $w-w_0$ shows that $F$ equals a power series near every point $w_0$ of the open disc. So $F$ is analytic on $|w-c|<R$. Now fix $w$ in the open disc. By Cauchy's formula $f_j(w)=\frac1{2\pi i}\oint_{C(c,R)}f_j(z)/(z-w)\,dz$, and on the circle $|z-w|\ge R-|w-c|>0$, so
$$|f_j(w)-F(w)|\le\frac1{2\pi}\cdot2\pi R\cdot\frac{\max_{|z-c|=R}|f_j-f|}{R-|w-c|}\to0.$$
Since also $f_j(w)\to f(w)$, $f=F$ on the open disc, and $f$ is analytic there.

For the derivatives, let $\rho<R$ and choose $R'$ with $\rho<R'<R$. The functions $f_j$ and $f$ are analytic on a neighbourhood of $|z-c|\le R'$, so Cauchy's formula for derivatives on $C(c,R')$ gives, for $|w-c|\le\rho$,
$$|f_j^{(k)}(w)-f^{(k)}(w)|=\Bigl|\frac{k!}{2\pi i}\oint_{C(c,R')}\frac{f_j(z)-f(z)}{(z-w)^{k+1}}\,dz\Bigr|\le\frac{k!\,R'\,\varepsilon_j}{(R'-\rho)^{k+1}},$$
with $\varepsilon_j=\max_{|z-c|\le R}|f_j-f|\to0$. The bound does not depend on $w$, so $f_j^{(k)}\to f^{(k)}$ uniformly on $|w-c|\le\rho$.

**Exercise 8.1-9.** Multiply the series for $f$ by the series for $\bar f$ and integrate termwise: the exponentials $e^{i(j-k)\theta}$ are orthogonal, and only the diagonal terms survive. On $|z|=r$ the series $\sum a_kr^ke^{ik\theta}$ converges absolutely and uniformly, because $r$ is less than the radius, and so does the double series
$$|f(re^{i\theta})|^2=f\,\bar f=\sum_{j,k}a_j\bar a_kr^{j+k}e^{i(j-k)\theta}.$$
Since $\frac1{2\pi}\int_0^{2\pi}e^{i(j-k)\theta}\,d\theta$ is $1$ for $j=k$ and $0$ otherwise, termwise integration gives $\frac1{2\pi}\int_0^{2\pi}|f(re^{i\theta})|^2\,d\theta=\sum_k|a_k|^2r^{2k}$. All terms are nonnegative, so a single term is at most the sum: $|a_k|^2r^{2k}\le\frac1{2\pi}\int_0^{2\pi}|f|^2\,d\theta$, which is the stated bound after taking square roots. For $f=1/(1-z)$ and $0<r<1$ all $a_k=1$, the mean square is $\sum_kr^{2k}=1/(1-r^2)$, and the bound is $|a_k|\le r^{-k}/\sqrt{1-r^2}$. Cauchy's estimate with $M(r)=\max_{|z|=r}1/|1-z|=1/(1-r)$ gives $|a_k|\le r^{-k}/(1-r)$. Since $1-r^2=(1-r)(1+r)>(1-r)^2$, the mean-square bound is the smaller of the two. With $r=1-1/k$ it is about $e\sqrt{k/2}$ while Cauchy's estimate is about $ek$; the true coefficient is $1$.

### Section 8.2: Laurent series and residues

**Exercise 8.2-1.** Expand each function in a Laurent series about $0$ from known Taylor series and read off the negative powers. The coefficient of $z^{-1}$ is the residue.

1. $\sin z/z=1-z^2/6+z^4/120-\cdots$ has no negative powers, so the singularity is removable and the residue is $0$.
2. $1/(z^2(1-z))=z^{-2}(1+z+z^2+\cdots)=z^{-2}+z^{-1}+1+\cdots$ has lowest power $z^{-2}$: a pole of order $2$, with residue $1$.
3. $e^{1/z}=\sum_{k\ge0}z^{-k}/k!$ has infinitely many negative powers, so the singularity is essential; the coefficient of $z^{-1}$ is $1/1!=1$.
4. $1-\cos z=z^2/2-z^4/24+z^6/720-\cdots$, so $(1-\cos z)/z^4=\frac12z^{-2}-\frac1{24}+\frac{z^2}{720}-\cdots$: a pole of order $2$, and there is no $z^{-1}$ term, so the residue is $0$.

**Exercise 8.2-2.** Both poles are double, so the residue is the first derivative of the other factor, by the proposition on computing residues with $m=2$. Write $1/(z^2+1)^2=(z-i)^{-2}(z+i)^{-2}$. At $i$ take $h(z)=(z+i)^{-2}$: $h'(i)=-2(2i)^{-3}=-2/(-8i)=\frac1{4i}=-\frac i4$. At $-i$ take $h(z)=(z-i)^{-2}$: $h'(-i)=-2(-2i)^{-3}=-2/(8i)=\frac i4$. The circle $C(0,2)$ contains both poles, so by the residue theorem its integral is $2\pi i(-\frac i4+\frac i4)=0$. A second argument confirms it: by the lemma on circles about one centre the integral over $C(0,R)$ is the same for every $R>1$, and it is at most $2\pi R/(R^2-1)^2\to0$, so it is $0$.

**Exercise 8.2-3.** Divide $z^{-3}$ by the series of $\sin z/z$, which starts with $1$, and keep terms up to $z^2$. Since $\sin z=z\bigl(1-\frac{z^2}6+\frac{z^4}{120}-\cdots\bigr)$,
$$\frac1{z^2\sin z}=\frac1{z^3}\cdot\frac1{1-\frac{z^2}6+O(z^4)}=\frac1{z^3}\Bigl(1+\frac{z^2}6+O(z^4)\Bigr)=\frac1{z^3}+\frac1{6z}+O(z),$$
using $1/(1-u)=1+u+O(u^2)$ with $u=z^2/6+O(z^4)$. The coefficient of $z^{-1}$ is $\frac16$, so the residue is $\frac16$. The pole has order $3$, and the proposition with $m=3$ would need the second derivative of $z^3/(z^2\sin z)=z/\sin z$, which is longer than the expansion.

**Exercise 8.2-4.** Replace $\cos2\theta$ by $e^{2i\theta}$, which has it as real part, and apply the theorem on trigonometric integrals with $z=e^{i\theta}$. The imaginary part, $\int_0^{2\pi}\sin2\theta/(5-4\cos\theta)\,d\theta$, is $0$, because the substitution $\theta\mapsto2\pi-\theta$ changes the sign of the integrand. With $z=e^{i\theta}$, $5-4\cos\theta=5-2(z+z^{-1})=-(2z^2-5z+2)/z=-(2z-1)(z-2)/z$ and $d\theta=dz/(iz)$, so
$$\int_0^{2\pi}\frac{e^{2i\theta}\,d\theta}{5-4\cos\theta}=\oint_{C(0,1)}\frac{z^2\cdot z}{-(2z-1)(z-2)}\cdot\frac{dz}{iz}=\oint_{C(0,1)}\frac{-z^2\,dz}{i(2z-1)(z-2)}.$$
The poles are $\frac12$, inside, and $2$, outside. Writing $2z-1=2(z-\frac12)$, the residue at $\frac12$ is $\dfrac{-\frac14}{i\cdot2\cdot(\frac12-2)}=\dfrac{-\frac14}{-3i}=\dfrac1{12i}$. So the integral is $2\pi i\cdot\frac1{12i}=\frac\pi6=0.5235988$, which a numerical quadrature confirms.

**Exercise 8.2-5.** As in Exercise 4, replace $\cos n\theta$ by $e^{in\theta}$; the answer turns out to be real, so it is also the integral with $\cos n\theta$. With $z=e^{i\theta}$,
$$1-2p\cos\theta+p^2=(1-pz)(1-p/z)=\frac{(1-pz)(z-p)}z,$$
so the integral of $e^{in\theta}/(1-2p\cos\theta+p^2)$ is $\oint z^n\cdot\frac z{(1-pz)(z-p)}\cdot\frac{dz}{iz}=\frac1i\oint_{C(0,1)}\frac{z^n\,dz}{(1-pz)(z-p)}$. For $n\ge0$ there is no pole at $0$. The pole $1/p$ is outside the unit circle (or absent when $p=0$), and $p$ is inside, with residue $p^n/(1-p^2)$. Hence
$$\int_0^{2\pi}\frac{\cos n\theta\,d\theta}{1-2p\cos\theta+p^2}=\frac1i\cdot2\pi i\cdot\frac{p^n}{1-p^2}=\frac{2\pi p^n}{1-p^2}.$$
For $p=0$ it reads $2\pi$ for $n=0$ and $0$ for $n>0$, as it should. For $p=\frac12$ and $n=3$ the value is $2\pi\cdot\frac18\big/\frac34=\frac\pi3=1.0471976$, which quadrature confirms. The case $n=0$ is the Poisson kernel example of the section.

**Exercise 8.2-6.** The integrand is the real part of $e^{e^{i\theta}}e^{-in\theta}$, and the integral of that function is the coefficient formula for $[z^n]e^z$. Indeed $e^{e^{i\theta}}=e^{\cos\theta}e^{i\sin\theta}$, so
$$e^{e^{i\theta}}e^{-in\theta}=e^{\cos\theta}\bigl(\cos(\sin\theta-n\theta)+i\sin(\sin\theta-n\theta)\bigr).$$
With $z=e^{i\theta}$ and $d\theta=dz/(iz)$,
$$\frac1{2\pi}\int_0^{2\pi}e^{e^{i\theta}}e^{-in\theta}\,d\theta=\frac1{2\pi i}\oint_{C(0,1)}\frac{e^z}{z^{n+1}}\,dz=[z^n]e^z=\frac1{n!}.$$
The right side is real, so the real part of the left side, which is the integral in the exercise, equals $1/n!$, and the imaginary part is $0$.

**Exercise 8.2-7.** Follow the proof of the theorem on the sum, with $\pi/\sin\pi z$ in place of $\pi\cot\pi z$: its residues at the integers are $(-1)^n$, which puts the signs into the sum. Let $g(z)=\dfrac\pi{\sin\pi z}\cdot\dfrac1{z^2+a^2}$.

Residues. At an integer $n$, $\sin\pi z$ has a simple zero with derivative $\pi\cos\pi n=\pi(-1)^n$, so by the rule $p/q'$ the residue of $g$ is $(-1)^n/(n^2+a^2)$. At $z=ia$, $\sin(i\pi a)=i\sinh\pi a$ and the residue is $\pi/\bigl(i\sinh\pi a\cdot2ia\bigr)=-\pi/(2a\sinh\pi a)$. At $z=-ia$, $\sin(-i\pi a)=-i\sinh\pi a$ and the residue is $\pi/\bigl((-i\sinh\pi a)(-2ia)\bigr)=-\pi/(2a\sinh\pi a)$, the same.

Bound on the circle $|z|=N+\frac12$. With $z=x+iy$, $|\sin\pi z|^2=\sin^2\pi x+\sinh^2\pi y$. If $|y|\ge\frac12$ this is at least $\sinh^2(\pi/2)>5$. If $|y|<\frac12$ then, as in the proof of the sum, $|x|$ is within $\frac18$ of $N+\frac12$, so $|\sin\pi x|\ge\cos\frac\pi8$ and $\sin^2\pi x\ge0.85$. Hence $|\pi/\sin\pi z|\le\pi/\sqrt{0.85}<3.5$ on every such circle.

Limit. For $N>a$ the residue theorem gives $\frac1{2\pi i}\oint_{C(0,N+1/2)}g\,dz=\sum_{|n|\le N}\frac{(-1)^n}{n^2+a^2}-\frac\pi{a\sinh\pi a}$, and the left side is at most $\frac1{2\pi}\cdot2\pi(N+\frac12)\cdot\frac{3.5}{(N+\frac12)^2-a^2}\to0$. So $\sum_n(-1)^n/(n^2+a^2)=\pi/(a\sinh\pi a)$. For $a=1$ the right side is $\pi/\sinh\pi=0.2720291$, and $1+2\sum_{n\ge1}(-1)^n/(n^2+1)$ evaluates numerically to the same $0.2720291$.

**Exercise 8.2-8.** Use the proof of the theorem on the sum with $1/z^4$ in place of $1/(z^2+a^2)$: the integers $n\ne0$ give $1/n^4$, and the pole at $0$, now of order $5$, gives a residue that comes from the Taylor series of $z\cot z$. Let $g(z)=\pi\cot(\pi z)/z^4$. At $n\ne0$ the residue of $\pi\cot\pi z$ is $1$, so $g$ has residue $1/n^4$, and the integers $\pm1,\dots,\pm N$ give $2\sum_{n=1}^N1/n^4$.

At $0$, write $x\cot x=\cos x\big/\bigl(\sin x/x\bigr)=1+c_2x^2+c_4x^4+\cdots$ (an even function). Multiplying out $(1+c_2x^2+c_4x^4)(1-\frac{x^2}6+\frac{x^4}{120})=1-\frac{x^2}2+\frac{x^4}{24}+O(x^6)$ and comparing coefficients, $c_2-\frac16=-\frac12$ gives $c_2=-\frac13$, and $c_4-\frac{c_2}6+\frac1{120}=\frac1{24}$ gives $c_4=\frac1{24}-\frac1{120}-\frac1{18}=-\frac1{45}$. With $x=\pi z$,
$$\pi\cot\pi z=\frac1z\bigl(1-\tfrac{\pi^2z^2}3-\tfrac{\pi^4z^4}{45}-\cdots\bigr),\qquad g(z)=z^{-5}-\tfrac{\pi^2}3z^{-3}-\tfrac{\pi^4}{45}z^{-1}-\cdots,$$
so the residue of $g$ at $0$ is $-\pi^4/45$.

On $|z|=N+\frac12$ the bound $|\cot\pi z|\le1.1$ from the proof of the sum gives $|g|\le1.1\pi/(N+\frac12)^4$, so $\bigl|\frac1{2\pi i}\oint g\,dz\bigr|\le1.1\pi/(N+\frac12)^3\to0$. The residue theorem gives $2\sum_{n=1}^N1/n^4-\pi^4/45\to0$, so $\zeta(4)=\pi^4/90=1.0823232$.

**Exercise 8.2-9.** Each zero of order $m$ is a simple pole of $f'/f$ with residue $m$, and $f'/f$ is analytic everywhere else near the disc, so the residue theorem adds up the orders. Let $c$ be a zero of order $m$. By the theorem on zeros, $f(z)=(z-c)^mg(z)$ with $g$ analytic near $c$ and $g(c)\ne0$, and the product rule gives
$$\frac{f'}f=\frac{m(z-c)^{m-1}g+(z-c)^mg'}{(z-c)^mg}=\frac m{z-c}+\frac{g'}g,$$
where $g'/g$ is analytic near $c$. So $f'/f$ has a simple pole at $c$ with residue $m$. The function $f$ is not identically $0$, since it has no zero on the circle, so by the identity theorem its zeros in the compact closed disc are isolated and hence finite in number. Away from them $f'/f$ is analytic. The residue theorem for a circle gives $\frac1{2\pi i}\oint_{C(c,R)}f'/f\,dz=\sum m$ over the zeros inside.

For $\cos z$ on $C(0,10)$: with $z=x+iy$, $|\cos z|^2=\cos^2x+\sinh^2y$, which vanishes only for $y=0$ and $\cos x=0$. So the zeros are the real points $(k+\frac12)\pi$, all simple since $\cos'=-\sin=\mp1$ there, and none is on the circle, because $10/\pi=3.18$ is not of the form $k+\frac12$. The zeros with $|(k+\frac12)\pi|<10$ are $\pm\frac\pi2=\pm1.57$, $\pm\frac{3\pi}2=\pm4.71$ and $\pm\frac{5\pi}2=\pm7.85$, while $\frac{7\pi}2=11.0$ is outside. So the integral is $6$, and $\cos z$ has $6$ zeros in $|z|<10$.

**Exercise 8.2-10.** A bound on $f$ makes every negative Laurent coefficient small on small circles, hence zero; for the second part, $1/f$ is bounded near $c$, so the first part applies to it. Let $|f|\le B$ on $0<|z-c|<\rho$. For $k\ge1$ and $0<s<\rho$, the Laurent theorem gives
$$a_{-k}=\frac1{2\pi i}\oint_{C(c,s)}f(z)(z-c)^{k-1}\,dz,\qquad|a_{-k}|\le\frac1{2\pi}\cdot2\pi s\cdot Bs^{k-1}=Bs^k.$$
Letting $s\to0$ gives $a_{-k}=0$. So the Laurent series has no negative powers, and the singularity is removable.

Now let $|f(z)|\to\infty$ as $z\to c$. Then $|f|>1$ on some punctured disc $0<|z-c|<\rho'$, so $f$ has no zero there, $1/f$ is analytic there and bounded by $1$, and $1/f\to0$ as $z\to c$. By the first part $1/f$ extends to a function $k$ analytic on $|z-c|<\rho'$ with $k(c)=0$. It is not identically $0$, so by the theorem on zeros $k(z)=(z-c)^mg(z)$ with $m\ge1$, $g$ analytic and $g(c)\ne0$, and $g\ne0$ near $c$. Then $f=(z-c)^{-m}\cdot(1/g)$ with $1/g$ analytic near $c$ and nonzero at $c$, so the Laurent series of $f$ starts at $(z-c)^{-m}$ with a nonzero coefficient: $c$ is a pole of order $m$.

**Exercise 8.2-11.** On a large circle the integral of $f(w)/(w-z)$ tends to $0$, and the residue theorem says that it equals $f(z)$ plus the contributions of the poles of $f$; so $f(z)$ is minus the sum of those contributions. Fix $z$ that is not a root of $q$, and let $R>|z|$ and $R>|\rho_j|$ for all $j$. The function $f(w)/(w-z)$ has simple poles at $w=z$, with residue $f(z)$, and at each $\rho_j$, with residue $p(\rho_j)/\bigl(q'(\rho_j)(\rho_j-z)\bigr)$ by the rule $p/q'$ applied with $p(w)/(w-z)$ as numerator. Since $\deg p<\deg q$, the quotient $|f(w)|$ is at most $C/R$ on $|w|=R$ for all large $R$ and a constant $C$, and $|w-z|\ge R-|z|$, so
$$\Bigl|\frac1{2\pi i}\oint_{C(0,R)}\frac{f(w)}{w-z}\,dw\Bigr|\le\frac1{2\pi}\cdot2\pi R\cdot\frac CR\cdot\frac1{R-|z|}\to0.$$
The residue theorem gives $f(z)+\sum_jp(\rho_j)/\bigl(q'(\rho_j)(\rho_j-z)\bigr)=0$ for every large $R$, which is $f(z)=\sum_j\frac{p(\rho_j)}{q'(\rho_j)}\cdot\frac1{z-\rho_j}$. For example, $f=1/(z^2-1)$ has $q'=2z$, and the formula gives $\frac12\bigl(\frac1{z-1}-\frac1{z+1}\bigr)$, which is correct.

**Exercise 8.2-12.** Choose an integrand whose real part on the real axis is $\cos x/(1+x^2)$ and which is small on the upper half circle; $e^{iz}$ has modulus $e^{-\operatorname{Im}z}\le1$ in the upper half plane, while $\cos z$ grows there. Let $f(z)=e^{iz}/(1+z^2)$ and, for $R>1$, let $\gamma$ be the segment $[-R,R]$ followed by the half circle $Re^{it}$, $0\le t\le\pi$. The function $f$ is analytic on $\mathbb C$ except for simple poles at $\pm i$. By the lemma on reading a winding number, $n(\gamma,i)=1$ and $n(\gamma,-i)=0$, so the residue theorem for a convex set, with $U=\mathbb C$, gives
$$\oint_\gamma f\,dz=2\pi i\operatorname{Res}_{z=i}f=2\pi i\cdot\frac{e^{i\cdot i}}{2i}=\frac\pi e.$$
On the half circle $|e^{iz}|=e^{-R\sin t}\le1$ and $|1+z^2|\ge R^2-1$, so its contribution is at most $\pi R/(R^2-1)\to0$. The segment contributes $\int_{-R}^R\frac{\cos x}{1+x^2}\,dx+i\int_{-R}^R\frac{\sin x}{1+x^2}\,dx$, and the second integral is $0$ because its integrand is odd. Letting $R\to\infty$,
$$\int_{-\infty}^\infty\frac{\cos x}{1+x^2}\,dx=\frac\pi e=1.1557273,$$
which a numerical quadrature confirms. With $\cos z=\frac12(e^{iz}+e^{-iz})$ instead, the term $e^{-iz}$ has modulus $e^{R\sin t}$ on the half circle, as large as $e^R$ at $t=\frac\pi2$, so the half circle cannot be neglected. Indeed the integral of $\cos z/(1+z^2)$ around $\gamma$ is $2\pi i\cos(i)/(2i)=\pi\cosh1=4.8477$, not $\pi/e$; the half circle carries the difference $\pi\sinh1$ in the limit.

### Section 8.3: Coefficients of generating functions

**Exercise 8.3-1.** Both poles are simple, so each residue of $f(z)z^{-n-1}$ is the value of the other factors at the pole, and the corollary on rational functions adds them up with a minus sign. Let $f=1/((1-z)(1-3z))$. At $z=1$ write $1/(1-z)=-1/(z-1)$; the residue of $fz^{-n-1}$ is $-\dfrac1{(1-3)\cdot1^{n+1}}=\frac12$. At $z=\frac13$ write $1/(1-3z)=-\frac13\big/(z-\frac13)$; the residue is $-\frac13\cdot\dfrac1{1-\frac13}\cdot3^{n+1}=-\dfrac{3^{n+1}}2$. The corollary gives
$$[z^n]f=-\Bigl(\frac12-\frac{3^{n+1}}2\Bigr)=\frac{3^{n+1}-1}2.$$
For $n=0,\dots,5$ this is $1,4,13,40,121,364$. The product $(1+z+z^2+\cdots)(1+3z+9z^2+\cdots)$ has $n$th coefficient $1+3+\cdots+3^n$, which is the same geometric sum.

**Exercise 8.3-2.** The lemma on nonnegative coefficients applied to the exponential generating function gives a bound for every $r$, and calculus finds the best $r$. Since $\sum B_nz^n/n!=\exp(e^z-1)$ has nonnegative coefficients and converges for every $r>0$, the lemma gives $B_n/n!\le\exp(e^r-1)/r^n$, that is $B_n\le n!\exp(e^r-1-n\ln r)$. The exponent $\psi(r)=e^r-1-n\ln r$ has $\psi'(r)=e^r-n/r$, which is negative for small $r$, increasing, and positive for large $r$, so $\psi$ is least where $e^r=n/r$, that is $re^r=n$. At that point $e^r=n/r$, and the bound is $n!\exp(n/r-1-n\ln r)$.

For $n=10$ the root of $re^r=10$ is $r=1.745528$. Then $10/r=5.728926$ and $10\ln r=5.570571$, so the bound is $B_{10}/10!\le\exp(5.728926-1-5.570571)=0.4310$, that is $B_{10}\le1.564\times10^6$. The true value is $B_{10}/10!=115975/3628800=0.03196$. The bound holds and is too large by a factor of about $13.5$; it has the right exponential order but misses a factor that grows like a power of $n$.

**Exercise 8.3-3.** The function has one pole, at $1$, whose residue gives the main term $e$, and the theorem on coefficients from poles bounds the rest. Let $f=e^z/(1-z)$; its coefficients are $a_n=\sum_{k\le n}1/k!$, the product of the series of $e^z$ and $1/(1-z)$. Near $z=1$, $f(z)z^{-n-1}=-e^zz^{-n-1}/(z-1)$, so the residue is $-e$. The theorem on coefficients from poles with $R_1=R>1$ gives $a_n=-(-e)+E_n=e+E_n$ with $|E_n|\le MR^{-n}$, where on $|z|=R$
$$|f(z)|=\frac{|e^z|}{|1-z|}\le\frac{e^{\operatorname{Re}z}}{|z|-1}\le\frac{e^R}{R-1}.$$
So $|E_n|\le e^R/\bigl((R-1)R^n\bigr)$. For $n=5$ and $R=5$ this is $e^5/(4\cdot5^5)=0.011873$, while $e-a_5=e-\frac{163}{60}=0.001615$. The bound holds and loses a factor of about $7$.

**Exercise 8.3-4.** Use the corollary on rational functions: the simple pole at $1$ gives a constant and the double pole at $\frac12$ gives $2^n$ times a linear polynomial. Let $f=1/((1-2z)^2(1-z))$. At $z=1$, $fz^{-n-1}=-\dfrac1{(1-2z)^2z^{n+1}}\cdot\dfrac1{z-1}$, with residue $-\dfrac1{(1-2)^2}=-1$. At $z=\frac12$, $(1-2z)^2=4(z-\frac12)^2$, so by the proposition with $m=2$ the residue is
$$\frac14\frac d{dz}\Bigl[\frac{z^{-n-1}}{1-z}\Bigr]_{z=1/2}=\frac14\Bigl[\frac{-(n+1)z^{-n-2}}{1-z}+\frac{z^{-n-1}}{(1-z)^2}\Bigr]_{z=1/2}=\frac14\bigl[-(n+1)2^{n+3}+2^{n+3}\bigr]=-n2^{n+1}.$$
The corollary gives $[z^n]f=-(-1-n2^{n+1})=1+n2^{n+1}$. For $n=0,\dots,3$ this is $1,5,17,49$, and multiplying $1+4z+12z^2+32z^3+\cdots$ (the series of $(1-2z)^{-2}$, with coefficients $(n+1)2^n$) by $1/(1-z)$ gives the partial sums $1,5,17,49$, as it should.

**Exercise 8.3-5.** The denominator is that of the Fibonacci example, so the same two simple poles appear, and only the numerator changes the residues. The roots of $Q=1-z-z^2$ are $\rho_1=1/\varphi$ and $\rho_2=-\varphi$, with $Q'=-1-2z$ equal to $-\sqrt5$ and $\sqrt5$ there. For $P=2-z$, $P(\rho_1)=2-1/\varphi=3-\varphi=\sqrt5/\varphi$ and $P(\rho_2)=2+\varphi=\sqrt5\,\varphi$ (both from $\varphi^2=\varphi+1$ and $\sqrt5=2\varphi-1$). The corollary for simple roots, $[z^n]f=-\sum_jP(\rho_j)/\bigl(Q'(\rho_j)\rho_j^{n+1}\bigr)$, gives
$$-\frac{\sqrt5/\varphi}{-\sqrt5}\,\varphi^{n+1}=\varphi^n\quad\text{from }\rho_1,\qquad-\frac{\sqrt5\,\varphi}{\sqrt5}(-\varphi)^{-n-1}=(-\varphi)^{-n}=\Bigl(-\frac1\varphi\Bigr)^n\quad\text{from }\rho_2.$$
So $L_n=\varphi^n+\psi^n$ with $\psi=-1/\varphi$. The Fibonacci example gives $F_n=(\varphi^n-\psi^n)/\sqrt5$, hence
$$L_n^2-5F_n^2=(\varphi^n+\psi^n)^2-(\varphi^n-\psi^n)^2=4(\varphi\psi)^n=4(-1)^n.$$
The first values $L_n=2,1,3,4,7,11$ satisfy this, for instance $11^2-5\cdot5^2=-4$ at $n=5$.

**Exercise 8.3-6.** The tangent example already gives the main term and an absolute error; dividing the error by the main term gives the relative error. For odd $n$ the example gives $[z^n]\tan z=2(2/\pi)^{n+1}+E_n$ with $|E_n|\le1.6\cdot4^{-n}$. So
$$\frac{|E_n|}{2(2/\pi)^{n+1}}\le\frac{1.6\cdot4^{-n}}{2(2/\pi)^{n+1}}=0.8\cdot\frac\pi2\cdot\Bigl(\frac\pi8\Bigr)^n<1.3\Bigl(\frac\pi8\Bigr)^n,$$
and multiplying by $n!$ gives $T_n=2\,n!\,(2/\pi)^{n+1}\bigl(1+O((\pi/8)^n)\bigr)$. For $n=9$ the main term is $9!\cdot2(2/\pi)^{10}=7935.865$, and rounding gives the true $T_9=7936$. The guaranteed relative error is $1.3(\pi/8)^9<3\times10^{-4}$, an absolute error below $2.5$, and the actual error, $0.135$, is much smaller than the guarantee.

**Exercise 8.3-7.** Lagrange inversion with $\varphi=1+w^2$ reduces the question to a coefficient of $(1+w^2)^n$, which is a binomial coefficient or $0$ by parity. The equation is $w=z(1+w^2)$, so $\varphi(w)=1+w^2$, with $\varphi(0)=1\ne0$, and the theorem gives $[z^n]w=\frac1n[w^{n-1}](1+w^2)^n$. The power $(1+w^2)^n=\sum_j\binom njw^{2j}$ has only even powers of $w$. For even $n$ the exponent $n-1$ is odd, so $[z^n]w=0$. For odd $n=2k+1$ take $j=k$: $[z^n]w=\frac1n\binom nk=\frac1n\binom n{(n-1)/2}$. Also $\frac1{2k+1}\binom{2k+1}k=\frac{(2k)!}{k!\,(k+1)!}=\frac1{k+1}\binom{2k}k$, the Catalan number, so $w(z)=zC(z^2)$. This can be checked directly: with $x=z^2$, $C=1+xC^2$ gives $zC(z^2)=z+z\bigl(zC(z^2)\bigr)^2$, and $zC(z^2)$ vanishes at $0$, so it is the unique solution of $w=z+zw^2$ with $w(0)=0$ given by Theorem P3.9.11.

**Exercise 8.3-8.** Lagrange inversion with $H=(1+w)^s$ gives the coefficients of $B^s$, and the identity is the coefficient of $z^n$ in $B^sB^u=B^{s+u}$. Put $w=B-1$, so $w=z(1+w)^t$ and $\varphi=(1+w)^t$. With $H(w)=(1+w)^s$, $H'(w)=s(1+w)^{s-1}$ and the theorem gives
$$[z^n]B^s=\frac1n[w^{n-1}]\,s(1+w)^{s-1}(1+w)^{tn}=\frac sn\binom{tn+s-1}{n-1}.$$
With $N=tn+s$ the identity $\binom Nn=\frac Nn\binom{N-1}{n-1}$ turns this into $\frac s{tn+s}\binom{tn+s}n$. Now $B^sB^u=B^{s+u}$ as power series, and the coefficient of $z^n$ in the product is $\sum_{k+j=n}[z^k]B^s\cdot[z^j]B^u$. Using the formula on both sides gives the identity; the terms with $k=0$ or $j=0$ equal $1$, the constant term of $B^s$ or $B^u$, which the formula also gives at $n=0$. For $t=2$, $s=u=1$, $n=2$ the numbers $\frac1{2k+1}\binom{2k+1}k$ are $1,1,2$ for $k=0,1,2$; the sum is $1\cdot2+1\cdot1+2\cdot1=5$, and the right side is $\frac26\binom62=5$.

**Exercise 8.3-9.** Compare the coefficients of $z^n$ in $e^{aT}e^{bT}=e^{(a+b)T}$, using the formula for $[z^n]e^{aT}$ that Lagrange inversion gives. With $\varphi=e^w$ and $H=e^{aw}$, $H'=ae^{aw}$ and
$$[z^n]e^{aT}=\frac1n[w^{n-1}]\,ae^{(a+n)w}=\frac an\cdot\frac{(a+n)^{n-1}}{(n-1)!}=\frac{a(a+n)^{n-1}}{n!}\qquad(n\ge1),$$
and $[z^0]e^{aT}=1$, which is what the formula gives at $n=0$ under the convention $a(a+0)^{-1}=1$. The coefficient of $z^n$ in $e^{aT}e^{bT}$ is $\sum_k\frac{a(a+k)^{k-1}}{k!}\cdot\frac{b(b+n-k)^{n-k-1}}{(n-k)!}$, and in $e^{(a+b)T}$ it is $\frac{(a+b)(a+b+n)^{n-1}}{n!}$. Multiplying by $n!$ gives the identity. For $a=b=1$ and $n=3$ the terms $k=0,1,2,3$ are $1\cdot4^2=16$, $3\cdot1\cdot3=9$, $3\cdot3\cdot1=9$ and $16$, adding to $50$, and the right side is $2\cdot5^2=50$.

**Exercise 8.3-10.** On $[0,1/e)$ the function $T$ is increasing and continuous, and the equation $T=ze^T$ shows that the value $1$ is reached only at $z=1/e$; a monotone limit then gives $T(1/e)=1$. The coefficients $n^{n-1}/n!$ have ratio $(n+1)^n/(n+1)!\big/\bigl(n^{n-1}/n!\bigr)=(1+1/n)^{n-1}\to e$, so the radius of convergence is $1/e$, as in the tree function example, and by the analytic form of Lagrange inversion the sum satisfies $T(z)=ze^{T(z)}$ for $|z|<1/e$. The coefficients are nonnegative, so $T$ is continuous and increasing on $[0,1/e)$ with $T(0)=0$.

Suppose $T(z_0)\ge1$ for some $0<z_0<1/e$. By the intermediate value theorem there is $z_1\in(0,z_0]$ with $T(z_1)=1$, and the equation gives $1=z_1e$, so $z_1=1/e>z_0$, a contradiction. Hence $T(z)<1$ for $0<z<1/e$. Each partial sum $S_N(z)=\sum_{n\le N}n^{n-1}z^n/n!$ is at most $T(z)<1$ on this interval, and $S_N$ is a polynomial, so $S_N(1/e)=\lim_{z\to1/e}S_N(z)\le1$. The terms are nonnegative, so $\sum n^{n-1}e^{-n}/n!$ converges to a sum $t\le1$. For $z<1/e$ each term at $z$ is at most the term at $1/e$, so $T(z)\le t$; and for each $N$, $S_N(1/e)=\lim_{z\to1/e}S_N(z)\le\lim_{z\to1/e}T(z)$, the limit of the increasing function $T$. Letting $N\to\infty$ gives $t\le\lim T(z)\le t$, so $T(z)\to t$. The equation in the limit reads $t=e^{-1}e^t=e^{t-1}$. For $t<1$ the strict inequality $e^x>1+x$ for $x\ne0$ gives $e^{t-1}>t$, so the only solution with $t\le1$ is $t=1$. Hence $T(1/e)=\sum_{n\ge1}n^{n-1}e^{-n}/n!=1$.
