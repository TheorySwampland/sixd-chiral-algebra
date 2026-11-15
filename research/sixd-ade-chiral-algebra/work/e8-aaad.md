# E8 AAAD correlator and the remaining ACD parameter

The complete \(AAAD\) correlator leaves exactly one parameter,

\[
t=\frac{y\,C_{ACD}}{x e},
\qquad
x=C_{AAB},\quad y=C_{AAC},\quad e=C_{ABD}.
\]

Every other common spectral product through weight twenty-four is an explicitly determined affine function of \(t\). Thus this calculation supplies a complete parameterized correlator, but does not fix \(C_{ACD}\). It does not exclude \(t=0\).

The subsequent [AABD reconstruction](e8-aabd.md) supplies the additional constraint and fixes \(t=78746633/112517388\). The parameterized formulas below remain valid and can now be specialized to that value.

This is a new exact deduction dated 2026-11-15, pending independent review. It retains the physical PBW spectrum and the primitive/composite orthogonal normalization used in [the AABB data](e8-aabb-result.json) and [the AAAC reconstruction](e8-aaac.md). No principal W-algebra coefficient is supplied.

## Channel and normalization

Let \(A,B,C,D\) be the unit-normalized primary generators of weights \(8,12,14,18\), with \(c=29768\). Choose the primitive \(D\) orthogonal to lower normal-product states. Then \(C_{AAD}=0\), while the already determined \(AB\to D\) coupling obeys \(e^2>0\).

Consider

\[
G_D(z)=\langle A(\infty)A(1)A(z)D(0)\rangle.
\]

The shared \(AA\) and \(AD\) primary directions have weights

\[
12,\ 14,\ 16,\ 18,\ 20,\ 22,\ 24.
\]

The weight-eight product vanishes because it contains \(C_{AAD}\). At weight twelve, cyclicity gives the known nonzero product \(x e\). The weight-fourteen product is \(y C_{ACD}\).

At higher weights, the products mean the pairing of the \(AA\) and \(AD\) primary projections, after subtracting every lower Virasoro family. In a primary space of dimension greater than one, this is the sum over an orthonormal basis, or equivalently the single projection along the \(AA\) primary vector. In particular, the weight-twenty-four product is retained as an aggregate; it is not identified with a primitive-generator coupling.

Normalize by \(x e\), and write the common spectral products as \(r_h\). Then

\[
r_{12}=1,\qquad r_{14}=t.
\]

The remaining five products \(r_{16},r_{18},r_{20},r_{22},r_{24}\) are the quantities solved below.

## Exact reconstruction

At zero, the \(AD\) pole bound is twenty-six. Its Ward blocks use external pairs \((8,8)\) and \((8,18)\). At one, the \(AA\) pole bound is sixteen, with external pairs \((18,8)\) and \((8,8)\). Only the weight-twelve and weight-fourteen primary families contribute to the singular principal part at one.

The smallest shared infinity family has weight twelve, so

\[
G_D(z)=O(z^{-12}).
\]

Canceling the possible powers \(z^{-1},\ldots,z^{-11}\) gives eleven exact linear equations. Their coefficient matrix has rank five in the six initially unknown products at weights \(14,16,\ldots,24\). Keeping \(r_{14}=t\) gives a unique solution for the other five.

The complete result has the particularly simple closed form

\[
\boxed{
\frac{G_D(z)}{xe}
=
\frac{
\sigma^3+\left(t-\frac{599557}{186596}\right)\delta
}{
z^{14}(1-z)^4
},
\qquad
\sigma=z^2-z+1,\quad \delta=z^2(1-z)^2.
}
\]

Both full rational crossing identities hold for arbitrary \(t\):

\[
G_D(z)=z^{-26}G_D(1/z),
\qquad
G_D(z)=(z-1)^{-16}G_D\!\left(\frac{z}{z-1}\right).
\]

There is no undetermined polynomial term because of the infinity decay. Thus the surviving parameter is a genuine freedom of this entire correlator, rather than an artifact of truncating its Laurent expansion.

For example, the first two composite products are

\[
r_{16}
=\frac{36440333811140934556\,t+265335354376968020379}
{89839529302020181164},
\]

\[
r_{18}
=\frac{
67\left(92725039987903779469011646445124\,t
+2297707768125471737311190003725741\right)
}{
56437736097070548923415950923858060
}.
\]

The exact affine expressions for every weight through twenty-four are recorded in [e8-aaad-result.json](e8-aaad-result.json). The boxed meromorphic function and the fixed Ward blocks provide an equivalent complete specification.

## Consequence for the AC row

The normalization \(x,y,e\) is already fixed, including the nonzero magnitudes needed for the division defining \(t\). In particular,

\[
\boxed{
C_{ACD}^2
=
\frac{
3561988832483192435665438424439464820297543725490669529304823
}{
6103080793754305488062704909450661902422734069454509507924218750
}\,t^2.
}
\]

This is the primitive degree-eighteen contribution to the \(AC\) channel. It is separate from the already known projection onto the weight-eighteen \(AA\) composite. The parameterized \(AAAD\) result therefore allows the unknown primitive part of an \(ACCA\) reconstruction to be expressed in the single coordinate \(t\). An additional constraint is still required to select \(t\); reality alone only makes it real.

The products \(r_h\) also determine the \(AD\) projections along the \(AA\) composite vectors once their norms are specified. They do not determine directions orthogonal to those vectors in a degenerate primary space. No complete \(AD\) or \(AC\) OPE is claimed.

## Reproduction

Run

~~~sh
uv run research/sixd-ade-chiral-algebra/work/e8-aaad.py
~~~

The [script](e8-aaad.py) builds the exact Ward-block principal parts with [the fast Gram routine](virasoro-block-fast.py), solves the eleven infinity equations, keeps \(t=r_{14}\) as its sole coordinate, and verifies both full crossing identities. It reads the fixed \(x^2,y^2,e^2\) from the AABB result to calculate the displayed multiplier of \(t^2\), and writes the complete parameterized output to JSON. The calculation completed in approximately \(0.29\) seconds. No live process or additional validation remains pending.
