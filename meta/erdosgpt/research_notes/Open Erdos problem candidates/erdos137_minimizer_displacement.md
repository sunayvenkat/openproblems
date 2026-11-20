# How far can the minimizing block start?

For an integer \(L\ge3\), let \(C_L(s)\) count the primes dividing \((s+1)\cdots(s+L)\) to exponent one. Write \(M(L)=\min_{s\ge0}C_L(s)\), and let \(s_*(L)\) be the first nonnegative integer attaining this minimum. The following lower bounds on \(s_*(L)\) are unconditional. Write \(\log_j\) for the \(j\)-fold iterated natural logarithm.

## A superlogarithmic lower bound

For infinitely many \(L\),

\[
s_*(L)\gg
\frac{\log L\,\log_2 L\,\log_4 L}{\log_3 L}.
\tag{1}
\]

Put \(B(t)=\pi(t)-\pi(t/2)\). For \(0\le s\le L/2\) we have \(C_L(s)=B(L+s)\). Each prime at most \(L/2\) has at least two multiples in the block. A prime \(L/2<p\le(L+s)/2\) contributes both \(p\) and \(2p\). The primes above \((L+s)/2\) up to \(L+s\) each contribute once. In particular, \(B\) increases by one at a prime and decreases by one at twice a prime.

Let \(P(y)\) be the product of the primes at most \(y\), with odd part \(Q=P(y)/2\). Ford, Green, Konyagin, Maynard and Tao prove that some interval of consecutive integers of length \(\gg y\log y\,\log_3 y/\log_2 y\) contains only numbers sharing a prime factor with \(P(y)\). Choose an even integer \(h\asymp y\log y\,\log_3 y/\log_2 y\) small enough that the interval has at least \(2h\) integers. Its odd entries share factors with \(Q\). Multiplying these entries by \(2^{-1}\bmod Q\) gives at least \(h\) consecutive residues, each sharing a factor with \(Q\). Continue to the next reduced residue \(e\bmod Q\). Then \(\gcd(e,Q)=1\) and \(\gcd(e-i,Q)>1\) for every \(1\le i\le h\). [Ford et al., equation (1.1) and Definition 1](https://www.ford126.web.illinois.edu/wwwpapers/primegaps2.pdf#page=3)

Choose a prime \(8h<r<16h\). Linnik's least-prime theorem supplies a prime \(p\ll(Qr)^A\), for an absolute \(A\), with \(2p\equiv e\bmod Q\) and \(p\equiv4h+1\bmod r\). These classes are reduced, and \(p\ge4h+1\). Each of \(2p-1,\ldots,2p-h\) has a prime factor at most \(y\) from \(Q\), so is composite. The same holds for \(p-i\), \(1\le i\le h/2\), since \(Q\) is odd and \(2(p-i)\) shares a factor with \(Q\). [Heath-Brown, least-prime bound](https://doi.org/10.1112/plms/s3-64.2.265)

Take \(L=2p-h\). The count \(B(L+s)\) is constant for \(0\le s<h\), then drops by one at \(s=h\) as its lower endpoint reaches \(p\). Since \(h\le L/2\), every global minimizer has \(s\ge h\). Also \(L\to\infty\) and \(\log L\ll \log Q+\log r\ll y\). The function \(u\log u\,\log_3 u/\log_2 u\) is eventually increasing, and multiplying \(u\) by a fixed constant changes it by a bounded factor. Substituting \(u=\log L\) proves (1).

## An arbitrarily large deficit at the initial starts

There is an absolute \(c>0\) such that, for each fixed integer \(R\ge1\), infinitely many \(L\) satisfy

\[
\min_{0\le s\le c\log_2 L} C_L(s)\ \ge\ M(L)+R.
\tag{2}
\]

Let \(k=k_R\) be the number of admissible affine forms required by Maynard's prime-cluster theorem. For a large \(X\) take \(J=\lfloor(\log_2 X)/10\rfloor\), choose distinct primes \(J<h_1<\cdots<h_k<2J\), and set \(H=h_k\). Take \(Q_0\) to be the product of primes at most \(4J\) other than the \(h_i\). Impose \(n\equiv0\bmod Q_0\). Each \(n+u\), \(2\le u\le J\), then has a factor from \(Q_0\). So does every \(2n+j\) for \(2\le j\le2H\) except possibly the \(j=h_i\). Indeed a product of two of the omitted primes exceeds \(4J\).

Using a different prime from \((8J,16J)\) for each condition, impose that \(n+1\) and each \(2n+j\) for \(j\in\{1,h_1,\ldots,h_k\}\) have a prescribed factor. The Chinese remainder theorem gives \(n=Qv+b\), \(0\le b<Q\), with \(\log Q\le(4+o(1))J+O_k(\log J)\) by the prime number theorem. In particular \(Q\le\log X\) for sufficiently large \(X\).

The forms \(Qv+b+h_i\) are admissible. At every prime dividing \(Q_0\) they reduce to the nonzero \(h_i\). For the prime imposed on \(n+1\), use \(h_i-1\ne0\). For the prime imposed on \(2n+j\), use \(2h_i-j\ne0\), as \(j\) is odd. All these nonzero differences are smaller in absolute value than the imposed prime. Any prime outside \(Q\) exceeds \(k\), so the \(k\) forms cannot cover all residues. Theorem 3.4 of Maynard, applied on \([X,2X]\) with any fixed \(0<\epsilon<5/12\), now gives a \(v\) for which at least \(R\) of the forms are prime. Its coefficient bounds hold uniformly because \(Q\le\log X\) and \(b+h_i\le Q+2J\). [Maynard, Theorem 3.4](https://doi.org/10.1112/S0010437X16007296)

Put \(L=2n\). All \(2n+j\), \(1\le j\le2H\), are composite, so \(C_L(s)\) cannot increase over \(0\le s\le2H\). The lower-endpoint count stays fixed for \(s\le2J\), since all \(n+u\), \(1\le u\le J\), are composite. It then records at least \(R\) primes \(n+h_i\). Hence every \(s\le2J\) gives \(C_L(s)\ge C_L(2H)+R\). Now \(\log_2 L=\log_2 X+o(1)\), proving (2).

The construction also gives arbitrarily long runs of consecutive non-Ramanujan primes. The last \(R\) primes \(q\le L\) all have \(B(q)\ge B(L)-(R-1)>B(L+2H)\). A Ramanujan prime is a point where \(B\) increases to a level that it subsequently retains or exceeds. Sondow conjectured arbitrarily long runs of both kinds of primes. The argument here gives the non-Ramanujan half of that qualitative prediction. [Sondow, Nicholson and Noe, §3](https://cs.uwaterloo.ca/journals/JIS/VOL14/Noe/noe12.pdf#page=4)

## Upper bound for the initial range

For each \(\epsilon>0\), every minimizer of \(C_L(s)\) over \(0\le s\le L/2\) satisfies \(s<L^{17/30+\epsilon}\) for all sufficiently large \(L\). In fact throughout \(L^{17/30+\epsilon}\le s\le L/2\), Guth and Maynard's prime number theorem in short intervals gives

\[
B(L+s)-B(L)=(1+o(1))\frac{s}{2\log L}>0.
\]

Apply their estimate at \(L\) and \(L/2\), using exponent \(17/30+\epsilon/2\) to absorb constant factors. When an interval exceeds their upper length restriction \(t^{0.99}\), subdivide into equal intervals of length comparable to \(L^{0.9}\). Across the whole range, \(\log t=\log L+O(1)\). The bound applies to global minimizers whenever an independent argument confines them to \(0\le s\le L/2\). [Guth and Maynard, Corollary 1.3](https://arxiv.org/abs/2405.20552)
