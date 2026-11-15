# E7 weight ten correlator constraints

Three further exact rational reconstructions supply new polynomial conditions on the low-coupling curve of [e7-quantum.md](e7-quantum.md). In particular, the \(AABC\) correlator relates already determined low couplings, and comparison of \(AABC\) with \(ACCA\) computes the same \(BCC\) coupling in two ways. These conditions can select among candidate solutions of the weight-twelve Gram equation; they are not a full E7 vertex-algebra identification by themselves.

Here \(A,B,C\) have weights \(6,8,10\), \(c=9583\), and all previous physical PBW and gradient inputs are retained. No principal-W OPE coefficient enters this calculation. The new deductions, dated 2026-11-15, await independent review.

## Three sextic insertions

Use the prior couplings \(a,x,y,u,v,b,d\), and introduce

\[
e=C_{ACC},\qquad f=C_{BCC},\qquad g=C_{CCC}.
\]

The function \(\langle C(\infty)A(1)A(z)A(0)\rangle\) has singular primary channels of weights \(6,8,10\), with coefficients \(ay,xv,ye\). Its rational principal parts and the covariance relation with prefactor \(z^{-8}\) give

\[
ye=-\tau ay+\sigma xv,\qquad
\tau=\frac{63943397}{160621980},\qquad
\sigma=\frac{76680}{32771}.
\]

This is a direct, denominator-free crossing result. Since the independently established gradient coefficient \(y\) is nonzero, it determines \(e\).

Subtracting the lower Virasoro families from its regular weight-twelve coefficient also gives

\[
\langle v_{AA},v_{AC}\rangle_{12}
=\frac{5\left(170168465159702323964983497710\,ay
+75039965866217568399683424759\,xv\right)}{183661689157615723738879378638}.
\]

This contracts the complete coupling vectors in the two-dimensional weight-twelve primary space.

## Two sextic insertions

Set

\[
H(z)=\langle C(\infty)B(1)A(z)A(0)\rangle.
\]

At zero the complete singular \(AA\) channels have weights \(6,8,10\), with coefficients

\[
p=av,\qquad q=xd,\qquad r=yf.
\]

At one the complete singular \(AB\) channels have weights \(6,8,10,12\), with coefficients

\[
k_6=xy,\qquad k_8=uv,\qquad k_{10}=ve,\qquad k_{12}.
\]

The last coefficient contracts the entire \(AB\) and \(AC\) coupling vectors in the weight-twelve primary space. Permuting the two sextic fields while fixing the octic insertion and infinity gives

\[
H(z)=(1-z)^{-10}H\left(\frac z{z-1}\right).
\]

The resulting exact relations are

\[
\begin{aligned}
p={}&-\frac{3195}{28172}k_{10}
+\frac{1474208921956511}{2756081683275444}k_6
+\frac{71884872128475}{144695637768032}k_8,\\
q={}&\frac{323113094}{881044085}k_{10}
+\frac{105740679002348785486}{1292895143135031251925}k_6
+\frac{246941644728381201}{565646900205998845}k_8,\\
r={}&\frac{862294198619}{740887751130}k_{10}
-\frac{57842931431315163836175259}{231578204494066058386044450}k_6
+\frac{13825074614827838439}{19514416144103496304}k_8,\\
k_{12}={}&\frac{184058965}{211543548}k_{10}
+\frac{1178568751778793664922584367}{2760080684962906025323841412}k_6
+\frac{8060579697720040618479}{3761127683977343251936}k_8.
\end{aligned}
\]

The first two constrain quantities already reconstructed from \(AAAA,AAAB,AABB\). The third determines \(f\), while the fourth supplies another primary Gram entry. Every same-weight primary direction is included through the aggregate coefficient; no selection of one primitive inside a repeated primary space is assumed.

## Sextic and weight ten pair

For \(K(z)=\langle A(\infty)C(1)C(z)A(0)\rangle\), the origin channels have weights \(6,8,10,12,14,15\). Their first three coefficients are \(Y=y^2,V=v^2,E_2=e^2\); write the remaining contractions as \(q_{12},q_{14},q_{15}\). The weight-fifteen coefficient is left unrestricted; no positive-square interpretation for that odd-spin channel is imposed.

The crossed common \(AA/CC\) channels have weights \(0,6,8,10,12,14,16,18\). Their first coefficients are \(1,A_E=ae,s_8=xf,s_{10}=yg\), followed by unrestricted aggregate contractions \(s_{12},s_{14},s_{16},s_{18}\). This includes every primary space allowed by the PBW character; odd channels in \(AA\) or \(CC\) vanish by Bose symmetry.

The nine necessary vanishing conditions at infinity fix all nine unknown contractions, and the resulting function satisfies \(K(z)=z^{-20}K(1/z)\) exactly. The low entries useful for further consistency are

\[
\begin{aligned}
s_8=xf={}&-\frac{42075}{100076}A_E
+\frac{13473}{28172}E_2
+\frac{5730589016593}{9043477360502}V
-\frac{11363572911061}{136102799174096}Y
-\frac{913955245232234805}{9590961789157553784967},\\
s_{10}=yg={}&-\frac{1369661991}{4979225740}A_E
+\frac{2326775337}{1154030765}E_2
-\frac{29063475773379630}{148181898290505521}V
-\frac{1259178378022394287}{16725843119003625060}Y
-\frac{5379052623415368936}{112303118734231729769297},\\
q_{12}={}&-\frac34 A_E
+\frac{138311469}{70514516}E_2
+\frac{149382838080629827659}{470140960497167906492}V
-\frac{82921756091788114875168679}{1771903649605816213788145104}Y
-\frac{59370347760}{486568998592649}.
\end{aligned}
\]

The complete nine linear forms are retained in [e7-decuplet-data.json](e7-decuplet-data.json), regenerated by the script. The \(q_{12}\) entry gives the \(AC\) coupling-vector norm needed for an additional rank-two Gram constraint.

## Rational consistency on the coupling curve

Use the earlier positive quantities \(X=x^2,U=u^2,Y=y^2\), the linear forms \(P=au\), \(p_{10}=yd\), and

\[
S=\alpha P+\beta U,\qquad
E=-\tau P+\sigma\frac{XS}{Y}.
\]

Then \(e=E/\sqrt U\), \(v=\sqrt{X/Y}\,S/\sqrt U\), and every displayed equation can be imposed rationally. The first two \(AABC\) constraints become

\[
\frac{PS}{U}=
-\frac{3195}{28172}\frac{SE}{U}
+\frac{1474208921956511}{2756081683275444}Y
+\frac{71884872128475}{144695637768032}S,
\]

\[
p_{10}=
\frac{323113094}{881044085}\frac{SE}{U}
+\frac{105740679002348785486}{1292895143135031251925}Y
+\frac{246941644728381201}{565646900205998845}S.
\]

Define

\[
R=\frac{862294198619}{740887751130}\frac{SE}{U}
-\frac{57842931431315163836175259}{231578204494066058386044450}Y
+\frac{13825074614827838439}{19514416144103496304}S.
\]

The \(AABC\) result says \(xf=XR/Y\). Equating it with the \(ACCA\) result gives a further necessary rational equation:

\[
\frac{XR}{Y}=
-\frac{42075}{100076}\frac{PE}{U}
+\frac{13473}{28172}\frac{E^2}{U}
+\frac{5730589016593}{9043477360502}V
-\frac{11363572911061}{136102799174096}Y
-\frac{913955245232234805}{9590961789157553784967}.
\]

The denominators \(U,Y\) were independently proved nonzero on the physical branch. Clearing them therefore introduces no physical zero branch. Solving these equations together with the earlier cubic and primary Gram condition is a separate algebraic elimination step; no claim is made that they already exhaust every higher OPE constraint.

## Additional rank-two Gram constraint

The vectors \(v_{AA},v_{AB},v_{AC}\) all belong to the same two-dimensional primary space. The three new entries are the regular \(CAAA\) coefficient above, the \(AABC\) coefficient \(k_{12}\), and the \(ACCA\) coefficient \(q_{12}\). They are also stored under `primary12` in the JSON record.

Rescale \(v_{AB}\) by \(\sqrt{U/X}\) as in the octic note, and \(v_{AC}\) by \(\sqrt{U/Y}\). The resulting entries are rational:

\[
\langle v_{AA},\widetilde v_{AC}\rangle
=\frac{5\left(170168465159702323964983497710\,P
+75039965866217568399683424759\,XS/Y\right)}{183661689157615723738879378638},
\]

\[
\langle\widetilde v_{AB},\widetilde v_{AC}\rangle
=\frac UY\left(
\frac{184058965}{211543548}\frac{SE}{U}
+\frac{1178568751778793664922584367}{2760080684962906025323841412}Y
+\frac{8060579697720040618479}{3761127683977343251936}S\right),
\]

\[
\langle\widetilde v_{AC},\widetilde v_{AC}\rangle=\frac UYq_{12}.
\]

Together with the previously computed \(AA,AB\) Gram block, their determinant must vanish. This is an additional necessary test on the finite low-coupling candidates, using only the already computed correlators. It does not require a higher-weight block calculation.

## Reproduction

Run `uv run research/sixd-ade-chiral-algebra/work/e7-decuplet.py`. It reconstructs all three functions, checks the exact covariance identities, and regenerates the JSON coefficient record. The calculation uses [virasoro-block-fast.py](virasoro-block-fast.py), whose exact fraction-free block solves avoid dense symbolic inverses at vacuum level nineteen. The script was executed successfully.
