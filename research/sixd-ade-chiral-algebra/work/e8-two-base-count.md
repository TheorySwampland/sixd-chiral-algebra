# E8 restricted-row count

The thirteen E8 two-base rows contain 416,806 raw cochain coefficients, with a largest factor block of 10,508 columns. This exceeds both the current affine solver cap of 564 and the suggested 2,000-column planning threshold. No covariance matrix was launched and the solver cap was left unchanged.

The smaller actual-quantum row set \(AA,AB,AC,BB\), for \(A=w_8\), \(B=w_{12}\), and \(C=w_{14}\), contains only 4,609 coefficients and has maximum factor-block size 295. This is computationally bounded, but a theorem that these four rows determine the full algebra is not assumed. The available [fourth-pole propagation calculation](e8-bb-jacobi.md) has explicit boundary limitations; the subsequent higher-row argument is separate work.

## Row choice

The thirteen rows are

\[
(8,j),\quad j=8,12,14,18,20,24,30,
\qquad
(12,j),\quad j=12,14,18,20,24,30.
\]

All counts use the E8 degrees \(2,8,12,14,18,20,24,30\), conformal homogeneity, and strictly negative additional R degree. Only even losses can occur. They precede skew symmetry, covariance, Jacobi equations, and gauge quotients.

| Row set | Cochain coefficients | Largest factor block |
| --- | ---: | ---: |
| Thirteen two-base rows | 416,806 | 10,508 |
| \(AA,AB,AC,BB\) | 4,609 | 295 |
| Seed stress rows \(TT,TA,TB\) | 144 | 31 |
| Full stress row | 25,516 | 1,346 |

If the common \(TT\) coefficient is excluded, the two seed stress rows contain 143 coefficients and the remaining full stress row contains 25,515.

The largest thirteen-row block occurs at \((w_{12},w_{30})\), loss 22, output factor type \(T^5w_8\). The largest four-row block occurs at \((w_{12},w_{12})\), loss 14, output \(T^4\). The largest full stress-row block occurs at \((T,w_{30})\), loss 20, output \(T^5\).

## Sector size

| Additional loss | Thirteen-row coefficients | Largest block | Four-row coefficients | Largest block |
| --- | ---: | ---: | ---: | ---: |
| 2 | 3,066 | 40 | 228 | 16 |
| 4 | 7,598 | 126 | 436 | 45 |
| 6 | 14,523 | 370 | 632 | 109 |
| 8 | 23,095 | 746 | 764 | 189 |
| 10 | 32,229 | 1,615 | 787 | 203 |
| 12 | 40,321 | 2,845 | 704 | 254 |
| 14 | 45,974 | 3,771 | 558 | 295 |
| 16 | 48,409 | 5,104 | 345 | 237 |
| 18 | 47,059 | 6,475 | 131 | 110 |
| 20 | 42,669 | 8,993 | 23 | 22 |
| 22 | 35,941 | 10,508 | 1 | 1 |
| 24 | 27,994 | 9,666 | 0 | 0 |
| 26 | 20,288 | 7,194 | 0 | 0 |
| 28 | 13,439 | 7,341 | 0 | 0 |
| 30 | 8,013 | 6,074 | 0 | 0 |
| 32 | 4,148 | 3,774 | 0 | 0 |
| 34 | 1,618 | 1,581 | 0 | 0 |
| 36 | 381 | 380 | 0 | 0 |
| 38 | 40 | 40 | 0 | 0 |
| 40 | 1 | 1 | 0 | 0 |

The seed stress-row counts at losses \(2,4,6,8,10,12\) are \(25,36,39,31,12,1\). All later seed stress rows vanish by degree. [The result file](e8-two-base-count-result.json) also records every full stress-row sector and all block witnesses.

## Candidate input-sum reduction

A subsequently proposed row choice keeps all fifteen nonstress pairs of total input weight at most 36:

\[
AA,AB,AC,BB,AD,BC,AE,CC,BD,AF,BE,CD,CE,BF,DD,
\]

where \(A,B,C,D,E,F,G\) have weights \(8,12,14,18,20,24,30\). This removes the large \(AG,BG\) rows and adds \(CC,CD,CE,DD\) relative to the thirteen-row set. Its proposed propagation property, including the PVA analogue, remains an independent hypothesis at this counting stage.

| Row set | Cochain coefficients | Largest factor block |
| --- | ---: | ---: |
| Thirteen full two-base rows | 416,806 | 10,508 |
| Fifteen pairs of input sum at most 36 | 229,099 | 3,247 |
| Six initial rows \(AA,AB,AC,BB,AD,BC\) | 12,615 | 431 |

The largest fifteen-row block occurs at \(BF\) or \(DD\), loss 18, with output factor type \(T^4w_8\). It still exceeds the 2,000-column planning threshold. The six initial rows remain below the unchanged 564-column affine-solver cap; their largest block is at \(AD\) or \(BC\), loss 16, output \(T^4\).

| Additional loss | Fifteen-row coefficients | Largest block | Six-row coefficients | Largest block |
| --- | ---: | ---: | ---: | ---: |
| 2 | 2,906 | 28 | 466 | 20 |
| 4 | 6,824 | 96 | 930 | 50 |
| 6 | 12,322 | 275 | 1,440 | 116 |
| 8 | 18,503 | 575 | 1,842 | 233 |
| 10 | 24,188 | 851 | 2,007 | 339 |
| 12 | 28,216 | 1,245 | 1,944 | 308 |
| 14 | 29,762 | 1,978 | 1,646 | 408 |
| 16 | 28,643 | 2,842 | 1,243 | 431 |
| 18 | 25,123 | 3,247 | 759 | 314 |
| 20 | 20,159 | 2,678 | 287 | 132 |
| 22 | 14,690 | 2,689 | 49 | 24 |
| 24 | 9,565 | 2,602 | 2 | 1 |
| 26 | 5,317 | 1,908 | 0 | 0 |
| 28 | 2,231 | 950 | 0 | 0 |
| 30 | 579 | 272 | 0 | 0 |
| 32 | 69 | 34 | 0 | 0 |
| 34 | 2 | 1 | 0 | 0 |

No covariance elimination was launched for either new set. These counts describe the benefit of a possible propagation theorem; they do not establish that theorem or determine any kernel dimension.

## Reproduction and scope

~~~sh
uv run research/sixd-ade-chiral-algebra/work/e8-two-base-count.py
~~~

[The script](e8-two-base-count.py) uses the partition generating series described in [the exceptional feasibility note](exceptional-feasibility.md). It counts factor types and spectral-variable powers without enumerating their jet monomials. No E7 work, covariance elimination, or full 18.7-million-coefficient E8 computation is performed.

The four actual quantum rows are aligned with the smallest candidate row set. Their matched values do not themselves prove higher-row agreement. A proved propagation statement, including its pole-one and pole-two boundaries, is the missing structural input before this smaller count can support a full identification.
