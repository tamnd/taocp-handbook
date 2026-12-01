# Potency

Section 3.2.1.3 of TAOCP shows why the cheap multipliers $a=z^k+1$ fail. They are fast, since a shift and an add replace the multiplication, and they satisfy the full-period conditions. But the sequence then depends on $n$ through only a few terms of a binomial expansion, and the number of those terms is the potency. A low potency puts the points $(X_n,X_{n+1},X_{n+2})$ on few planes. This chapter proves the expansion, the plane statement, and the formula for the potency in terms of the prime factorization of $m$, and it gives a shift-and-add program of its own.
