# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.6"]
# ///
"""Even-weight physical Gram constraints for the finite E7 candidates."""

from contextlib import redirect_stdout
import importlib.util
import io
import json
from pathlib import Path

import sympy as s


root = Path(__file__).parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, root / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


fast = load("e7_positive_fast", "virasoro-block-fast.py")
previous = load("e7_positive_previous", "e7-quantum.py")
octic = load("e7_positive_octic", "e7-octic.py")
previous.blocks = fast
octic.blocks = fast


def block(h, level, left=(6,6), right=(6,6)):
    return fast.block(h, level, left, right, 9583)


with redirect_stdout(io.StringIO()):
    mixed = previous.general_mixed()
    _, three_octic = octic.three_octic()
    _, four_octic = octic.four_octic()

record = json.loads((root / "e7-gram-resultant.json").read_text())
gram_record = json.loads((root / "e7-gram-constraint.json").read_text())
X,V = s.symbols("x2 v2")
model = {name:s.sympify(value) for name,value in gram_record["physical"].items()}
output = []

for candidate in record["rational_candidate"]:
    if not candidate["positive"]:
        continue
    values = {name:s.sympify(value) for name,value in candidate["value"].items()}
    point = {X:values["X"],V:values["V"]}
    U,P,Y,S,B,p10 = [s.factor(model[name].subs(point))
                     for name in ("U","P","Y","S","B","p10")]
    x_value,v_value=values["X"],values["V"]
    a_squared=P**2/U
    couplings={h:value for h,value in ((6,a_squared),(8,x_value),(10,Y))}
    # The AAAB coefficients below already rescale its AB vector by sqrt(U/X).
    cross={6:P,8:U,10:S}
    aa_poles={}
    aaab_poles={}
    for h in range(12):
        aa_poles[h]=(block(0,h) if h!=1 else s.Integer(0))+sum(
            value*block(p,h-p) for p,value in couplings.items() if h>=p)
        aaab_poles[h]=sum(value*block(p,h-p,(6,8),(6,6))
                          for p,value in cross.items() if h>=p)
    G12=s.Matrix([[s.factor(s.sympify(value).subs(point)) for value in row]
                   for row in gram_record["gram"]])
    g11=sum(value*s.binomial(13-h,2) for h,value in aa_poles.items())-block(0,14)
    g11-=sum(value*block(p,14-p) for p,value in couplings.items())+G12[0,0]*block(12,2)
    g12=sum(value*s.binomial(13-h,2) for h,value in aaab_poles.items())
    g12-=sum(value*block(p,14-p,(6,8),(6,6)) for p,value in cross.items())
    g12-=G12[0,1]*block(12,2,(6,8),(6,6))

    solved={name:s.factor(value.subs(point)) for name,value in mixed.items()}
    tchannel={0:s.Integer(1),6:solved[s.Symbol('p6')],8:solved[s.Symbol('p8')],
              10:solved[s.Symbol('p10')],12:solved[s.Symbol('p12')],14:solved[s.Symbol('p14')]}
    t_sum=sum(value*block(p,h-p,(6,6),(8,8))
              for h in range(16) for p,value in tchannel.items() if h>=p)
    schannel={6:x_value,8:U,10:v_value,12:solved[s.Symbol('w2')]}
    g22=U/x_value*(t_sum-sum(value*block(p,14-p,(8,6),(8,6))
                             for p,value in schannel.items()))
    g13=solved[s.Symbol('p14')]
    g23=three_octic[s.Symbol('s14')].subs({s.Symbol('r6'):U,
           s.Symbol('r8'):U*B/x_value,s.Symbol('r10'):S*p10/Y})
    g33=four_octic[s.Symbol('n14')].subs({s.Symbol('u2'):U,
           s.Symbol('b2'):B**2/x_value,s.Symbol('d2'):p10**2/Y})
    G14=s.Matrix([[g11,g12,g13],[g12,g22,g23],[g13,g23,g33]]).applyfunc(s.factor)
    minors=[s.factor(G14[:n,:n].det()) for n in (1,2,3)]
    print('X approximation:',float(x_value),'weight14 leading minor signs:',
          [s.sign(value) for value in minors],flush=True)
    output.append({'X':str(x_value),'V':str(v_value),
                   'gram14':[[str(value) for value in row] for row in G14.tolist()],
                   'leading_minor':[str(value) for value in minors],
                   'leading_minor_sign':[int(s.sign(value)) for value in minors],
                   'survives_gram14':bool(minors[2] != 0),
                   'gram12_minor':candidate['first_minor']})

survivors=[item for item in output if item['survives_gram14']]
assert len(survivors)==1
assert s.sympify(survivors[0]['X'])==s.Rational(1148224931277841751104,647549372363784217593175)
print('Unique candidate with nonzero required weight14 determinant:',survivors[0]['X'])
(root/'e7-positive-gram.json').write_text(json.dumps(output,indent=2)+'\n')
