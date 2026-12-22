# Ruling out a family of two-cycles

**Fahd Afwallah · 22 December 2026 · Research proof for review**

This supplies the repeated-level case in the
[three-pivot argument](three-exceptions.md). Write a real point
as $(Z,W)=(x,\bar x)$ in isotropic coordinates. Let $C$ be an
absolutely irreducible real plane curve of bidegree $(2,2)$
in these coordinates. For a real point $x$ on $C$ such that
the fiber over $Z=x$ has two distinct finite roots in $W$,
write $w_x$ for the root other than $\bar x$.

**Lemma.** Let $K>0$ and suppose $(K-ZW)/(ZW)$ is a square
in the complex function field of $C$. There are at most an
absolute constant number of ordered pairs $x,y$ of such real
points, distinct and nonzero, satisfying
$$
 \begin{split}
             |x+y|^2 &= K,\\
 (x-y)(w_x-\bar y)&=(y-x)(w_y-\bar x)=|x|^2+|y|^2.
 \end{split}                                                    \tag{1}
$$

## 1. The image of the other root

Scale both coordinates by $1/\sqrt K$, reducing to $K=1$.
Then $(x-y)w_x=x(\bar x+\bar y)$, and likewise after exchange.
Consequently
$$
       (x^2-y^2)w_x=x,\qquad
       w_x/x=-w_y/y,\qquad xw_x+yw_y=1.                         \tag{2}
$$
The points $(x,w_x),(y,w_y)$ belong to the complex curve $C$.
The image of $C$ in
$$
                      v=W/Z,\qquad t=ZW
$$
therefore meets its transform under $(v,t)\mapsto(-v,1-t)$
at the image of $(x,w_x)$. Here $v\ne0$ and $t\notin\{0,1\}$.
Each image point lifts to at most two points because $Z^2=t/v$.
The transformed point also has at most two lifts, giving at most
four ordered pairs per image point. By Bézout and bounded degree we need only consider the case where the irreducible
closure of the image is invariant under that transformation.

Take the equation of $C$ in the form
$$
 A Z^2 W^2+(B Z+\bar B W)ZW+ E Z^2+D ZW+\bar E W^2
                         +F Z+\bar F W+G=0,                    \tag{3}
$$
where $A,D,G$ are real. Set
$$
 P_v(t)=(A t^2+(E/v+D+\bar E v)t+G)^2
            -\frac{t}{v}\big((B+\bar B v)t+F+\bar F v\big)^2.
$$
Let $m$ be the lowest total degree of a nonzero term in (3).
Put $Q_v(t)=P_v(t)/t^m$. To see its role, substitute $W=vZ$
in (3) and divide by $Z^m$. The polynomial obtained in $Z$
is irreducible over $\mathbb C(v)$ by localization at $Z$
and Gauss's lemma. It has positive degree, since a homogeneous
form of degree at least two in two variables factors. The product
of this polynomial at $Z$ and at $-Z$ equals $(-v)^m Q_v(vZ^2)$.
Hence $Q_v(t)$ has the distinct conjugates of $vZ^2$ as roots,
all with the same multiplicity. This also proves the bounded
degree used above, after clearing denominators in $v$ and
discarding any pure $v$ factors. Invariance implies
$$
                 Q_v(t)\ \text{is proportional to}\
                 Q_{-v}(1-t)\quad\text{over }\mathbb C(v).    \tag{4}
$$
In particular the lowest Laurent coefficient in $v$ of $Q_v(t)$
must be proportional to its reflection in $t=1/2$. Indeed the
lowest powers on both sides agree, so the scalar in (4) has
order zero there.

## 2. A nonzero pure quadratic coefficient

Suppose $E\ne0$. The coefficient of $v^{-2}$ is $E^2 t^{2-m}$.
It follows that $m=2$, so $F=G=0$. Now
$$
 Q_v(t)=(A t+L_v)^2-M_v t,\quad
 L_v=E/v+D+\bar E v,\quad M_v=(B+\bar B v)^2/v .
$$
If $A=0$, then $B\ne0$ by irreducibility. The unique root
$L_v^2/M_v$ and its value at $-v$ must sum to one. The pole
at $v=-B/\bar B$ is absent at its negative, hence removable.
This requires $L_{-B/\bar B}=0$, which makes the entire line
$W=(-B/\bar B)Z$ a component of (3), a contradiction.

For $A\ne0$ both leading coefficients in (4) equal $A^2$,
so there is equality. Compare the coefficient of $t$ at $v^0$
and the constant term at $v^{-1}$, respectively. This gives
$$
           |B|^2=A(D+A/2),\qquad B^2=2E(A+2D).
$$
If $B\ne0$, rotate the coordinates by opposite unit phases
so that $B$ becomes real. Thus $E=A/4$. The polynomial (3)
becomes
$$
 A\left(ZW+\frac{B}{2A}(Z+W)\right)^2
           +\left(\frac A4-\frac{B^2}{4A}\right)(Z-W)^2,
$$
which factors over the complex numbers.

If $B=0$, then $D=-A/2$. The case $|E|=|A|/4$ again factors
by the same formula after rotation. In the remaining case set
$$
          T(v)=\frac12-\frac{E}{Av}-\frac{\bar E}{A}v .
$$
In the function field $t=T(v)$ and $Z^2=T(v)/v$. The numerator
of $T(v)$ after multiplication by $v$ has two simple nonzero
roots, and so does that of $1-T(v)=T(-v)$. At a zero of
$1-T(v)$ the function $T(v)/v$ is finite and nonzero. The
extension given by $Z$ is unramified there, since a unit
with nonzero complex value has a local analytic square root.
Thus $(1-t)/t$ has a simple zero on the smooth model
of $C$, contradicting the square hypothesis.

## 3. Vanishing pure quadratic coefficients

Suppose $E=0$ and $B\ne0$. If $G\ne0$ the lowest Laurent
coefficient $-t(Bt+F)^2$ cannot be proportional to its reflection.
It has a root of odd multiplicity at zero and no root of odd
multiplicity at one. Thus $G=0$. Now $F\ne0$ since otherwise (3)
is divisible by $ZW$. Hence $m=1$ and the lowest coefficient
$-(Bt+F)^2$ forces $F=-B/2$. We have
$$
                Q_v=t(At+D)^2-M_v(t-1/2)^2.
$$
For $A\ne0$ the cubic has proportionality factor $-1$.
At $t=1/2$ this gives $D=-A/2$, and the original polynomial
has a factor $ZW-1/2$. For $A=0$ and $D=0$ it has the same
factor. For $A=0$ and $D\ne0$ evaluation at $1/2$ forces
the factor in (4) to be one, which is impossible since
the two derivatives there are $D^2$ and $-D^2$.

## 4. A quartic that survives the image test

It remains to consider $E=B=0$, so $A\ne0$ by bidegree.
Here $F\ne0$ since otherwise (3) is a quadratic in $ZW$.
The lowest Laurent coefficient is $-F^2 t^{1-m}$, so (4)
requires $m=1$ and $G=0$. Then
$$
              Q_v=t(At+D)^2-(F+\bar F v)^2/v
$$
has degree three with leading coefficient $A^2$. The scalar
in (4) is $-1$. Thus
$$
        t(At+D)^2+(1-t)(A(1-t)+D)^2=4|F|^2.
$$
Its quadratic coefficient is $3A^2+4AD$, so $D=-3A/4$.

We now use the original equations in addition to the image.
The sum of roots over $Z$ in (3) is
$$
              S(Z)=\frac{3}{4Z}-\frac{\bar F}{AZ^2}.
$$
By (1) and (2) we have $(x+y)(\bar x+\bar y)=1$ and
$(x+y)(w_x+w_y)=1$. Thus $(x,w_x,y)$ satisfies
$$
  (x,w_x)\in C,\qquad
  y^2=x^2-x/w_x,\qquad (x+y)(S(x)+S(y))=2.                     \tag{5}
$$
Consider this algebraic system over the complex numbers with
the denominators inverted. It has bounded degree and finite
fibers over $x$. A curve component would therefore have points
with $|x|\to\infty$. Along these points $t=xw_x$ tends to
infinity in modulus, since
$At^2+Dt+Fx+\bar F t/x=0$ with $F\ne0$.
Then $y^2/x^2=1-1/t$ tends to one. Along a subsequence
$y/x$ tends to one or minus one. The last left side of (5)
tends respectively to three or zero, impossible.
The isolated solutions are bounded in number by Bézout,
completing the proof.

**Disclosure.** Developed by OpenAI Codex (GPT-6) under
Fahd Afwallah's direction. External review is pending.
