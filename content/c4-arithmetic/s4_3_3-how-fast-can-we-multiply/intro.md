# How fast can we multiply?

The schoolbook product of two $n$-bit numbers costs order $n^2$ bit operations, and the surprise of Section 4.3.3 of TAOCP is how far below that one can go. A product can be split into three products of half the size. A product can be read as the values of a polynomial, computed at a few points and interpolated back. A product can be assembled from residues modulo numbers of the form $2^e-1$, as in Section 4.3.2. And a product can be turned into a convolution that the discrete Fourier transform computes in about $n\log n$ steps, with a carry pass to turn the result back into a number.

Fast multiplication pays for itself elsewhere. Newton's iteration reduces division to multiplication, so a quotient costs a constant times a product. At the other extreme, a line of identical automata produces the product bit by bit as the input arrives, in real time.
