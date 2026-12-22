# A fixed circumradius with two distance lists

**Fahd Afwallah · 22 December 2026 · Research proof for review**

**Theorem.** Under the hypotheses of [the two-pin theorem](two-pins.md),
the number of unordered triangles of any given circumradius satisfies
$$
                     \max_R m_R\le n^{1+o(1)}
$$
uniformly for fixed progression rank and coefficient exponent.

We count the choices for the other two vertices when a specified
vertex can be reflected in the line of the pins without changing
the radius. This strengthens the multiplicity estimate in
[two-pins.md, §5](two-pins.md#5-multiplicity-at-a-fixed-radius).
It requires no bound on the number of square classes in the
configuration.

## 1. Reduction to a reflected vertex

Apply the specialization and dilation in §§1–2 of the two-pin
proof. They preserve the entire partition of the triangles into
radius classes. We use $R$ for the common radius **after** these
operations. For a real number field $K$ of bounded degree, every
abscissa and every squared ordinate lies in $\mathcal O_K$.
All coordinates are algebraic integers of absolute logarithmic
height $O(\log n)$. The constants here and below may depend on
the parameters of the two-pin theorem.

We use the [divisor lemma in §2](number-field-angles.md) in the
following form. In any fixed field of bounded degree, a nonzero
algebraic integer of height $O(\log n)$ has at most $n^{o(1)}$
integral divisors of height $O(\log n)$, uniformly in the field.
In each application we specify a field and product common to all
the remaining choices. Sums and products of boundedly many of
our integral coordinates have height $O(\log n)$, as does an
algebraic integer whose square has this bound.

By §3 of the two-pin proof the triangles meeting the axis at a
vertex cost $O(n)$ at this radius. Ordinary triangles cost
$n^{1+o(1)}$. Every other triangle has a vertex whose reflection
gives a genuine triangle of the same radius. Fix this vertex $z$
and translate horizontally by its abscissa. Write
$$
       z=(0,v),\qquad \bar z=(0,-v),\qquad p=(x,y),\qquad q=(s,t).
$$
All three ordinates are nonzero. The translation preserves the
arithmetic bounds. We show that only $n^{o(1)}$ ordered pairs
$p,q$ can give two genuine triangles $zpq,\bar z p q$ of radius
$R$. A common circle would have center on the axis. At most two
such centers are possible for fixed $z,R$ and each circle has
room for only two input points besides $z$. Hence assume the
circles are different.

Let $T$ be the directed cotangent at $z$, with the dot product
of $p-z,q-z$ divided by their determinant. The directed cotangent
at $\bar z$ is $-T$. Indeed the equal radii give equal absolute
cotangents, and equality of directed cotangents would put all
four points on the same circle. In particular $T\ne0$. Write
$d=|p-q|^2$. Adding and subtracting the two dot product equations
gives
$$
 \begin{aligned}
    D_0:=xs+yt+v^2&=Tv(s-x),\\
            -v(y+t)&=T(xt-sy),\\
              4R^2&=d(1+T^2).
 \end{aligned}                                                    \tag{1}
$$
The last identity is the sine rule. Also, by (6)–(7) of the
two-pin proof,
$$
      xy(s^2-t^2+v^2)=st(x^2-y^2+v^2).                           \tag{2}
$$
Neither $x$ nor $s$ vanishes. For example $x=0$ would imply
$y^2\ne v^2$ since $p$ differs from $z,\bar z$, so (2) forces
$s=0$, contradicting noncollinearity.

## 2. A zero coefficient in the reflection equation

First suppose $x^2-y^2+v^2=0$. By (2) we have
$y^2=x^2+v^2$ and $t^2=s^2+v^2$. Here $x\ne s$, since otherwise
$p,q$ are reflections of each other and their circumcircle with
$z$ has center on the axis. Put $Y=yt$. Expansion using
$Y^2-x^2s^2=v^2(x^2+s^2+v^2)$ gives
$$
 v^2(s-x)^2+D_0^2=2YD_0,\qquad
 dD_0=2(s-x)^2(xs+Y).
$$
Substituting in (1) gives a fixed product
$$
                       v^2R^2=Y(Y+xs).                          \tag{3}
$$
It belongs to $K(R^2)$, a field of bounded degree since any one
witness triangle computes $R^2$ in $K$ with at most three
square roots adjoined. Both factors lie in that same fixed field
for every candidate, since $Y=(v^2R^2-Y^2)/(xs)$ and $Y^2\in K$.
They are algebraic integers of height $O(\log n)$, and (3)
gives the same properties for the nonzero product.

There are therefore $n^{o(1)}$ choices for $Y$. It determines
$xs$ by (3), then $x^2+s^2$ from the identity for $Y^2-x^2s^2$.
This leaves boundedly many choices for $x,s$ and hence for $y,t$.

## 3. Fixing the chord in the other case

Now $x^2-y^2+v^2\ne0$. By (2),
$$
              \frac{t}{y}=\frac{x(s^2-t^2+v^2)}{s(x^2-y^2+v^2)}
                            \in K.
$$
Thus $yt\in K$, $d\in\mathcal O_K$, and $u=T/v\in K$. For this
last assertion use the first line of (1) if $s\ne x$. If $s=x$,
the second gives $u=-(1+t/y)/(xt/y-s)$ with nonzero denominator
since $x\ne0$ and $t\ne y$.

If there is any such pair choose one witness $p_0,q_0$. Write
$4R^2=a/b$ using the product of squared side lengths and squared
doubled area of $zp_0q_0$. Both are nonzero algebraic integers
of height $O(\log n)$ in $F=K(v,y_{p_0},y_{q_0})$, of bounded
degree. All candidates have $T\in K(v)\subseteq F$. As in the
chord count in §3 of the two-pin proof, with $\xi=bd$ we have
$$
       (\xi T)^2=\xi(a-\xi),\qquad
        (2\xi-a+2i\xi T)(2\xi-a-2i\xi T)=a^2.
$$
The first identity ensures integrality and height $O(\log n)$
of $\xi T$, hence also of both factors. In $F(i)$ the divisor
lemma gives $n^{o(1)}$ choices for the first factor, whose real
part determines $d$. For each $d$ there are at most two values
of $T$ by (1). Fix $d,T$ and hence $u\ne0$ from now on.

## 4. Recovering the midpoint

Put
$$
    m=(s+x)/2,\quad r=(s-x)/2,\quad h=(t+y)/2,\quad w=(t-y)/2.
$$
Then $w^2=d/4-r^2$, and the first two equations of (1) give
$$
       m^2+h^2=d/4-v^2+2uv^2r,\qquad (ur-1)h=umw .
$$
Define
$$
       J=u^2d/4-1,\qquad E=1+u^2d/4-2ur .
$$
Here $J$ is fixed and $E$ determines $r$. We have
$E=(ur-1)^2+u^2w^2$, $J-E=2(ur-1)$ and
$m^2+h^2=R^2-v^2E$ by (1). Squaring the equation for
$(ur-1)h$ gives the identity
$$
                 4Em^2=(R^2-v^2E)(J-E)^2 .                     \tag{4}
$$
For each $E\ne0$ this gives $m^2$, and then $h^2,w^2$, leaving
boundedly many pairs. We bound the number of such $E$ by a
second application of the divisor lemma.

To clear denominators uniformly take $Q=4bdv^2$ and put
$$
                e=QE,\qquad j=QJ,\qquad L=QR^2 .
$$
These quantities and $Qm,Qm^2$ are algebraic integers in $F$
of height $O(\log n)$. Indeed $L=adv^2$, $Q u^2d/4=d(a-bd)$ and
$(Qu)^2=16bdv^2(a-bd)$. The expressions $2r,2m$ are sums
or differences of integral abscissae.

**Case $J\ne0$.** Now $E=0$ is impossible by (4). After
multiplying (4) by $Q^3$ we obtain
$$
             4 Q e (Qm^2)=(L-v^2e)(j-e)^2 .
$$
Consequently $e$ divides the fixed nonzero integer $Lj^2$
in $\mathcal O_F$, leaving $n^{o(1)}$ choices.

**Case $J=0$ and $E\ne0$.** Cancel $E$ in (4) to get
$4m^2=E(R^2-v^2E)$. Completing the square gives
$$
     (2v^2e-L+4ivQm)(2v^2e-L-4ivQm)=L^2 .
$$
In $F(i)$ there are $n^{o(1)}$ choices for the first factor.
The product is nonzero, so the second is determined, and their
sum determines $e$.

**Case $J=E=0$.** Here $r=1/u$, $w=0$ and $m^2+h^2=R^2$.
Thus $p=(m-r,h)$ lies on the fixed circle centered at $(-r,0)$
with radius $R$. At most three input points lie on it, and
$q=p+(2r,0)$ is determined.

This finishes the count for a specified reflected vertex and
radius. Summing over $z$ and including the classes set aside in
§1 proves the theorem. The bound for a specified reflected vertex
does not by itself control the multiplicity at a vertex that
stays fixed in the reflection.

[Finite exact checks](experiments/two_pins.py) cover (3), (4)
and the three cases following (4).

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments under Fahd Afwallah's direction. They await external review.
