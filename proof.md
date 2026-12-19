# The cost of returning the surface of a swimming sphere

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal proposers. Research note for review, 19 December 2026 UTC.

## 1. A question about a swimmer's stride

How close to the optimal steady slip can a spherical swimmer get if **every material point has to return**, its excursion is small and surface compression is bounded? We prescribe a nonzero translation per period. The problem concerns the hydrodynamic cost of the outer flow in a continuous envelope model [1,2]. It does not include metabolism or dissipation beneath the envelope.

Use radius, period and dynamic viscosity one. The exterior is an unbounded Newtonian fluid at zero Reynolds number, with zero total force and torque. In body coordinates consider smooth axisymmetric tangential motions without azimuthal swirl. At time $t$, a material point whose initial polar angle was $a$ has polar angle $\Theta(a,t)$ and its original azimuth. The maps are smooth orientation-preserving sphere diffeomorphisms, smooth and 1-periodic in time, with $\Theta(a,0)=a$. A shorter fundamental period is allowed. Both poles stay fixed.

For $0<a<\pi$ set
$$
     Y(a,t)=\log\tan\frac{\Theta(a,t)}2,\qquad
     J(a,t)=\frac{\sin\Theta(a,t)}{\sin a}\,\partial_a\Theta(a,t).
$$
$J$ is the local area ratio from time zero. For given $M>1$ require
$$
       \max_tY(a,t)-\min_tY(a,t)\le d=\tfrac14,\qquad
       \frac{\max_t J(a,t)}{\min_t J(a,t)}\le M
                  \quad\text{for all interior labels}.
$$
The first condition measures meridian travel in units of the local distance to the axis: $dy=d\theta/\sin\theta$. It implies a total angular range at most $1/4$ radian, tightening near either pole. The second compares **any** two phases for the same patch. Neither constraint depends on a choice of material labels.

\newpage

## 2. Cost and open question

Write $u(\Theta(a,t),t)=\partial_t\Theta(a,t)$ and let $P_n$ be the Legendre polynomial with $P_n(1)=1$. In the convention of [1, Eqs. (17)–(22)] with positive velocity toward increasing angle, put
$$
  \alpha_n(t)=\frac12\int_0^\pi u(\theta,t)\sin^2\theta\,
                    P_n'(\cos\theta)\,d\theta,\quad n\ge1.
$$
The stride is $U=\int_0^1\alpha_1\,dt$. Impose **$U=2/3$**. The time-averaged power divided by $12\pi$ and the mechanical efficiency are
$$
 D=\int_0^1\left[\alpha_1^2+
       \sum_{n\ge2}\frac{(2n+1)^2}{3n(n+1)}\alpha_n^2\right]dt,
       \qquad \eta=\frac{U^2}{2D}.
$$
Let $R(M)$ be the infimum of $D/U^2-1$ over the stated motions (empty infimum $+\infty$). This relative excess vanishes for the steady slip $u=\sin\theta$, which is not a closed stroke.

Define $w(y)=\operatorname{sech}^3 y$ and a number using a scalar periodic minimization:
$$
 C=\frac{3\pi}{4}\min_p\int_{\mathbb R}
            w(y)\left(p(y)+2+\frac1{p(y)}\right)dy ,
$$
where $p$ ranges over positive smooth $d$-periodic functions of mean $3$. It represents inverse speed of a narrow return band in $y$. Logarithms are natural.

**Is $\displaystyle\lim_{M\to\infty}(\log M)R(M)=C$?**

We give the following bounds for review:
$$
 15.25<\liminf_{M\to\infty}(\log M)R(M)
 \le\limsup_{M\to\infty}(\log M)R(M)\le C<2\pi^2 .
$$
Consequently the efficiency supremum tends to $1/2$ at fixed stride and small excursion. The unresolved question is the leading price of finite compression.

\newpage

## 3. Why a narrow return band?

![](stroke.png){width=100%}

**Left.** A kinematic illustration on an interior band: material labels are level sets of $4y+\arg(1-0.985\exp(-2\pi i(t+3y)))/\pi$. The slope in $y$ is positive. The amber lines mark return phases and the dark line follows one material element. This sketch by itself does not impose the stride or pole regularity. **Right.** Leading harmonic of the feasible modulation in §8, magnified by $10^{13}$.

Michelin and Lauga [1, §IV, especially (59) and Figures 13–14] analyze a traveling recovery shock. In the regime they discuss near $1/2$, both their nondimensional speeds increase and excursions become large. We use a different profile with logarithmic wings. An abrupt pulse of fixed shape does not become cheap merely by narrowing: a half-derivative seminorm squared in one dimension is invariant under spatial dilation. A logarithmic profile can have energy of order the reciprocal log of the width ratio. Compare [3, Lemma 1 and Theorem 2] on vanishing geodesic distance.

Here the return must close **all** material paths exactly, keep a prescribed first mode on average, and realize the critical energy with a known constant. Sections 4–6 give an obstruction by testing the cost against complete material paths. Sections 7–8 solve the auxiliary scalar problem, and §§9–13 construct smooth admissible strokes. The small improvement over $2\pi^2$ only affects the benchmark; the gap to the general lower bound is much larger.

\newpage

## 4. The square-root operator

For $\theta\in(0,\pi)$ let $y=\log\tan(\theta/2)$, so $\sin\theta=\operatorname{sech}y$. Use
$$
     h=u-\sin\theta,\quad \psi=\sqrt{\sin\theta}\,h,\qquad
     L=-\partial_\theta^2+\frac{3}{4\sin^2\theta}
$$
with its Friedrichs realization on $L^2(0,\pi;d\theta)$. Let $\Pi$ project onto $\sin^{3/2}\theta$ and $B=\sqrt L-\tfrac12\Pi$. At the specified stride the excess is exactly
$$
        D/U^2-1=\frac34\int_0^1
                        \langle\psi,B\psi\rangle\,dt .
$$
Indeed a mode with coefficient one has velocity
$$
     V_n=\frac{2n+1}{n(n+1)}\sin\theta\,P_n'(\cos\theta).
$$
Its squared norm with weight $\sin\theta$ is $2(2n+1)/(n(n+1))$ by Legendre orthogonality and the polynomial equation. The functions $\sqrt{\sin\theta}\,V_n$ form a complete orthogonal system by polynomial density after removing $\sin^{3/2}\theta$. Substitution gives $L$ eigenvalue $(n+1/2)^2$ with the indicated endpoint behavior. Thus $B/3$ gives exactly the modal weights, including one in the first mode. Subtracting the steady slip alters only $\alpha_1$, by $-2/3$, and removes $U^2$ from $D$ after time integration.

For upper bounds we may replace $B$ by $\sqrt L$. Its energy is the least extension energy
$$
  \int_0^\infty\!\int_0^\pi
    \left(|\partial_z f|^2+|\partial_\theta f|^2+
          \frac{3|f|^2}{4\sin^2\theta}\right)d\theta\,dz,\qquad f(\theta,0)=\psi .
$$
Expand in eigenfunctions: for eigenvalue $\lambda^2$ the minimizing extension multiplies the boundary coefficient by $e^{-\lambda z}$. We will also use $\langle f,\sqrt L f\rangle\le\|f\|_2\|L^{1/2}f\|_2$ by Cauchy--Schwarz.

\newpage

## 5. A lower bound from the crowding of trajectories

Relabel the trajectories by $q=(\min Y+\max Y)/2$, and write $l(q)=\max Y-\min Y$. Fix $|q|\le A$ for now. This is a strictly ordered coordinate covering the real line since the original motions are diffeomorphisms and excursions are bounded. It and its inverse are locally Lipschitz for each stroke, by the derivative bounds on compact material intervals.

For any fixed phase, push the measure
$$
                \frac{dq}{1+k l(q)^2},\qquad k=5/2,\qquad |q|\le A
$$
to the current angle $\theta$. Call the result $\mu_t$. Its density is at most $C_A M$. Indeed $J$ in $y$ coordinates involves the area element $\operatorname{sech}^2 y\,dy\,d\phi$. Thus the ratio of derivatives of $Y$ with respect to the same original label at any two times is at most $e^{2d}M$. The midpoint derivative relative to the current $Y$ is bounded by this number, also by comparing differences before taking derivatives. The change to $\theta$ costs a bounded factor.

An angular interval of length $\epsilon$ has preimage in current $y$ of length at most $C_A\epsilon$ on this compact set. Each $q$ contributing to it is within $l(q)/2$ of that interval in $y$. Integrating the resulting weight bound outward on both sides gives
$$
       \mu_t(I)\le K+C_A\epsilon,\qquad K=\int_0^d\frac{dx}{1+kx^2}.
$$

The kernel of $B^{-1}$ is bounded in absolute value by
$\pi^{-1}\log_+(1/|\theta-\theta'|)+O(1)$. Indeed $B^{-1}=L^{-1/2}+\Pi/3$. In the heat representation of $L^{-1/2}$ with weight $s^{-1/2}/\sqrt\pi$, dominate for $s<1$ by the free line kernel $(4\pi s)^{-1/2}e^{-|\theta-\theta'|^2/(4s)}$ by positivity of the potential and Dirichlet killing (truncate the potential and pass to the limit). The large-time tail is bounded by the spectral gap and fixed-time kernel bound. Integrating the small-time kernel gives the stated coefficient.

\newpage

## 6. How much does a closed path cost?

Integrate the kernel bound in §5 against $\mu_t$ using balls of radius $e^{-s}$, $0<s<\infty$. Use the local mass estimate up to $\log M$ and the density estimate thereafter. Schur's test yields
$$
 \int |\psi|^2d\mu_t\le
   \left(\frac{K}{\pi}\log M+O_A(1)\right)\langle\psi,B\psi\rangle .
$$
Indeed for the map $f\mapsto B^{-1/2} f$ into $L^2(\mu_t)$ the product with its adjoint has this kernel with measure $\mu_t$.

Along a fixed path with $v=\dot Y$, $\psi^2=w(Y)(1-v)^2$. The cross term integrates to zero by periodicity. Put $l=l(q)$, $r=3|\tanh q|$, $E=\int_0^1 w(Y)v^2dt/w(q)$. Choose $x=\pm(Y-q)$ so that
$$
 \log(w(Y)/w(q))\ge-rx-3x^2/2 .
$$
This follows by differentiating $\log w$ twice. Consequently
$$
 E\ge 4l^2(1-l^2/16)^2,\qquad
 E\int_0^1(l/2-x)\,dt\ge (16/9)l^3 e^{-3d/2}.
$$
For the first inequality integrate $\sqrt{w(Y)/w(q)}\,|v|$ across the range twice, using $1-rx/2-3x^2/4$ as a lower bound for the square root, then square. For the second include $\sqrt{l/2-x}$ in the same integral, use $w(Y)/w(q)\ge e^{-3d/2}$ and apply Cauchy--Schwarz. A path need not traverse monotonically.

Thus $\int_0^1\psi^2dt/w(q)$ along this path is at least
$$
     1-rl/2-3l^2/8+E+\frac{16rl^3 e^{-3d/2}}{9E}.
$$
At $l=0$ use one. Minimize the last two terms over $E$ above its lower bound, divide the expression by $1+kl^2$ and take the infimum over $0\le l\le d$ to obtain $b(q)$. Integrate with §5 and take $M\to\infty$ first, then $A\to\infty$. The resulting lower bound on the scaled liminf is
$\frac{3\pi}{4K}\int_{\mathbb R}w(q)b(q)dq>15.25$ by §15.

\newpage

## 7. Optimal inverse speed for one wave

It is useful to solve a slightly broader scalar problem than in §2. Allow positive smooth $p$ on the line with
$$
        \int_y^{y+d}p(s)\,ds\ge 1-d=3d
                           \quad\text{for every }y .
$$
This sliding constraint will keep a material point from going too far between returns. The minimum remains $C$ with the same prefactor. This claim is about the scalar integral, not yet arbitrary sphere motions.

Let $W(y)=\sum_{j\in\mathbb Z}w(y+jd)$. On a period, the optimizer is
$$
       p_*(y)=(1-\lambda/W(y))^{-1/2}
$$
with $\lambda\in(0,\min W)$ uniquely chosen for mean three. The mean increases continuously from one to infinity, using the quadratic upper bound on $W-\min W$ near a minimum. Strict convexity of $F(p)=p+2+1/p$ and $W F'(p_*)=\lambda$ prove optimality among periodic functions of mean three.

For the extension to the sliding constraint let $\phi=wF'(p_*)=\lambda w/W$. Its translates sum to $\lambda$. Define
$$
       m(y)=\frac{d}{dy}\sum_{j\ge0}\phi(y-jd).
$$
The sum divided by $\lambda$ is the fraction of the translated mass on the left, including $y$ itself. Its derivative is nonnegative because $(\log w)'$ decreases: each left term has at least the logarithmic derivative of every strictly right term before normalization. The fraction goes from zero to one by exponential decay and positivity of the periodic denominator, so $\int m=\lambda$. Telescoping gives $\phi(y)=\int_{y-d}^y m(x)\,dx$.

Therefore $\int \phi p\ge(1-d)\int m$ by Tonelli, with equality for $p_*$. Integrating the supporting line of $F$ proves the claim for the larger class. This prevents a nonperiodic choice of this scalar inverse speed alone from improving $C$.

\newpage

## 8. Why the tiny modulation is real

Write $W=(\pi/(2d))(1+z)$, using $\int w=\pi/2$. Fourier series give
$$
 z(y)=2\sum_{j\ge1}a_j\cos(2\pi jy/d),\qquad
 a_j=\frac{1+(2\pi j/d)^2}{\cosh(\pi^2 j/d)} .
$$
Indeed the transform of $\operatorname{sech} y$ at angular frequency $\omega$ is $\pi/\cosh(\pi\omega/2)$ by the beta integral with variable $e^{2y}$. Its second derivative is $\operatorname{sech} y-2w(y)$, giving the coefficients by direct integration over translated periods.

Constant $p=3$ costs $2\pi^2$ and does not solve the Euler equation because $W$ is nonconstant. The feasible trial $3-12z$ gives a lower bound on the improvement $2\pi^2-C$:
$$
      \frac{3\pi^2}{8}\left\langle z^2
                        \frac{16/3-48z}{1-4z}\right\rangle ,
$$
where brackets denote a period average. This is exact trial subtraction after dropping a term linear in $z$. Conversely minimize $(1+z)F(p)-8p/9$ pointwise, then add back $8/3$ on average. With $A=1+z$ this gives $2A+2\sqrt{A(A-8/9)}+8/3$. Rationalizing the difference from $AF(3)$ bounds the improvement above by
$$
 \frac{3\pi^2}{8}\left\langle
      z^2\frac{64/9}{2/3+10z/3+2\sqrt{(1+z)(1/9+z)}}
                 \right\rangle .
$$
Both expressions are stable to evaluate. From $a_{j+1}/a_j\le8e^{-4\pi^2}$ and $\langle z^2\rangle=2\sum a_j^2$ we get $|z|<2\cdot10^{-14}$ and the enclosure
$$
     3.23769057276 < 10^{27}(2\pi^2-C) < 3.23769057277.
$$
The more substantial issue is whether the general stroke cost can lie below the single-wave benchmark at leading order.

\newpage

## 9. A smooth phase profile

We construct admissible strokes whose scaled excess approaches at most the scalar benchmark. Fix a small $\sigma>0$ and put
$$
  p=p_*+\sigma,\quad Q(y)=\int_0^y p(b)\,db,\quad
  s=t+Q(y),\quad V(y)=c\,p(y).
$$
Here $c$ will vary in a small closed interval about 1, chosen so that $d/c+\int_y^{y+d}p>1$ uniformly. We keep $\sigma$ fixed until the end.

Let $N$ be a large integer, $\epsilon=e^{-N}$, $0<R<1/4$ fixed. Use a smooth nonnegative radial profile $\xi_N(r)$ equal to $1-N^{-3}$ on $0\le r\le\epsilon$ and zero for $r\ge R$. Make it a decreasing linear ramp in $\log r$ except for smooth joins of bounded log length. Explicitly take a smooth step $H$ equal to zero up to 0 and one from 1 onward, and integrate
$H(b-\log\epsilon)H(\log R-b)$ from $\log r$ to infinity, normalizing to the stated plateau. Then
$$
  \pi\int_0^\infty |\xi_N'(r)|^2 r\,dr
     =\pi/N+O(N^{-2}),\qquad
  |r\xi_N'|\le C_0/N.
$$
The first expression is the Dirichlet integral in a half-plane. Away from the plateau $\xi_N\le C_0(1+|\log r|)/N$ within the support. In the phase variable $s$ denote by $\xi$ the 1-periodization of $\xi_N(|s|)$. Set $H_N=\xi/(1-\xi)$, $m_N=\int_0^1 H_N\,ds$.

Both $\xi$ and $H_N$ have $L^2(ds)$ norm $O(1/N)$: for distances below $e^{-N/2}$ use $H_N\le N^3$, and elsewhere the denominator stays uniformly positive. All asymptotic bounds through §13 may depend on fixed $\sigma$ and the choice of joins but are uniform for $c$ in the chosen interval.

\newpage

## 10. A staircase with exactly one unit of mass

Choose a fixed $B_0>\sup 1/V$. Let $\rho_\epsilon$ be a nonnegative smooth bump of mass one in $|s|<\epsilon/2$, periodically repeated. Use the rescaling of a fixed bump even and decreasing for positive arguments. Define
$$
 g(s,y)=\frac{H_N(s)}{V(y)}
       +m_N\left(B_0-\frac1{V(y)}\right)
       +(1-m_NB_0)\rho_\epsilon(s).
$$
It is nonnegative for large $N$ and has phase mean one. Define $G(s,y)=\int_0^s g(b,y)db$ so $P=G-s$ is 1-periodic and bounded by one. Throughout, subscripts $y$ on two-variable phase functions mean **fixed phase**. In particular
$$
  G_y=(1/V)'\int_0^s(H_N-m_N)\,db .
$$
Both $G_y$ and $G_{yy}$ are uniformly $O(1/N)$ and $\partial_sG_y$ is $O(1/N)$ in phase $L^2$. The large central bump has constant mass independent of $y$. If its mass varied by $O(1/N)$, a short-scale step in the derivative of the label could matter for the leading energy.

First consider the interior formula for the inverse material label:
$$
   F(y,t)=y/c-t+G(t+Q(y),y)
         =y/c+Q(y)+P(t+Q(y),y).
$$
It is time periodic and $F_y=1/c+pg+G_y>0$. Therefore all level curves return exactly, and their speed in the meridian coordinate is
$$
     v=-F_t/F_y=\frac{c(1-g)}{1+Vg+cG_y}.
$$
Away from the central bump the leading fractional velocity deficit is
$$
   1-v/c\ \simeq\ (1+1/V)\xi .
$$
The next sections make this approximation precise in the required energy. In the center $v$ is close to $-1/p$, the speed of a constant phase. The prescription is on the inverse label, so periodicity of the Eulerian velocity is not being substituted for closure of material trajectories.

\newpage

## 11. Excursions, the poles and the specified stride

In the second expression for $F$ multiply $P$ by a smooth cutoff $\chi(y)$, equal to one on $|y|\le N^2$ and zero on $|y|\ge2N^2$, rescaled from a fixed function taking values in $[0,1]$. In this formula
$$
    F_y=1/c+p(1-\chi+\chi g)+\chi G_y+\chi'P .
$$
Hence $0<c_0\le F_y\le C_0 e^N$ for large $N$; polynomial factors such as $N^3$ are smaller than $e^N$. Near the poles every trajectory is stationary, giving smooth sphere maps. Use the level label $F(y,0)$ for a starting point $y$.

For all $0\le h\le1$ we have $F(y+d,t+h)>F(y,t)$. In the uncut formula the difference is bounded below by
$$
 d/c-h+\left\lfloor h+\int_y^{y+d}p\right\rfloor-O(1/N).
$$
Indeed $G$ is nondecreasing with increment one per period and its slow derivative is small. If the floor vanishes use $h<1-\int_y^{y+d}p$; otherwise use $h\le1$. Both give a uniform positive margin. Cutting off takes a convex combination with the positive difference of $y/c+Q(y)$, up to $O(N^{-2})$ from changing $\chi$. This proves the excursion constraint by temporal periodicity. The ratio of the area densities $\operatorname{sech}^2 y/F_y$ per unit label over a cycle is at most $M_N=C_1e^N$ by this excursion bound.

The cut speed is uniformly bounded since the numerator $\chi(1-g)$ is controlled by the denominator. In the interior $v=c+O(1/N)$ in phase $L^1$, using the small wings and bounded speed on the short core. Since $u=\sin\theta\,v$, we obtain
$$
     U=\tfrac12\int_0^1\!\int_{\mathbb R}
                  \operatorname{sech}^4y\,v\,dy\,dt=2c/3+O(1/N).
$$
The cutoff tails are exponentially small. By continuity in $c$ choose $c_N=1+O(1/N)$ giving exactly $U=2/3$.

\newpage

## 12. Leading energy in the return band

In §4 the field is $\psi=\sin^{3/2}\theta\,(v-1)$. Consider its main oscillatory part
$$
 \psi_0=-A(\theta)\xi(s),\qquad
 A=\sin^{3/2}\theta\,(c+1/p),\quad
 s=t+Q(y),\quad b=\partial_\theta s=p/\sin\theta .
$$
Extend $\xi(s)$ into $z\ge0$ by summing
$\xi_N(\sqrt{(s-j)^2+(bz)^2})$ over integers $j$, with disjoint supports. Write the extension as $\Xi$. In the two leading derivative terms of the extension of $\psi_0$, differentiate the radial function through $s$ with coefficient $b$ and through $bz$ with coefficient $b$. Integrating in $t$ and $z$ gives at each $\theta$
$$
             A^2 b(\pi/N+O(N^{-2})).
$$
Here the local phase and scaled vertical coordinate cover exactly one periodic half-strip, and the Jacobian contributes $1/b$.

All other squared terms, before taking cross terms, integrate to $O(N^{-2})$. To check this, the half-plane integrals of $\xi_N^2$ and $r^2|\xi_N'|^2$ with area measure are $O(N^{-2})$. The coefficients left after scaling are bounded by a constant times
$$
    \frac{|A'|^2+A^2(b'/b)^2+A^2/\sin^2\theta}{b},
$$
which is integrable since $A'=O(\sin^{1/2}\theta)$ and $|b'|/b=O(1/\sin\theta)$. This accounts also for differentiating the local scale in $bz$. Cauchy--Schwarz makes the cross terms $o(1/N)$. Consequently
$$
    \int_0^1\langle\psi_0,\sqrt L\psi_0\rangle\,dt
    \le\frac{\pi}{N}\int_{\mathbb R} w(y)p(y)(c+1/p(y))^2\,dy+o(1/N).
$$
This uses $d\theta=\sin\theta\,dy$ and explains the weight and inverse-speed dependence in the scalar problem.

\newpage

## 13. Errors in the half-derivative norm

Here energy means $\langle f,\sqrt L f\rangle$ integrated in time. The term $(c-1)\sin^{3/2}\theta$ has energy $O(N^{-2})$. We justify the other errors explicitly.

**Wings.** First omit the central bump in $g$ in the uncut velocity formula, retaining the original $G_y$. Put $a=m_N(B_0-1/V)$, $b_0=cG_y$, $X=\xi$. After multiplying numerator and denominator by $1-X$ the formula becomes
$$
   v_{\rm wing}=c\frac{(1-a)(1-X)-X/V}
                              {1+(Va+b_0)(1-X)} .
$$
At $a=b_0=0$ this is $c-(c+1/p)X$. Extend the difference by replacing $X$ with $\Xi$ from §12, multiplying by $\sin^{3/2}\theta$ and a fixed smooth cutoff in $z$ equal to one at zero and supported in $[0,1]$. In this extension keep $b_0$ at the boundary phase. Its size and its slow $y$ derivative are $O(1/N)$, and its phase derivative is $O(1/N)$ in phase $L^2$.

The rational difference and its partial derivatives in $X,V$ are uniformly $O(1/N)$; those in $a,b_0$ are bounded. Also $a,a'=O(1/N)$ in the slow variable. Terms with derivatives on $\Xi$ therefore cost $O(N^{-3})$ by §12. The rest cost $O(N^{-2})$ using $\partial_\theta y=1/\sin\theta$, $\partial_\theta s=p/\sin\theta$ and the integrable weight $\sin^3\theta/\sin^2\theta$. The potential term satisfies the same bound. This treatment avoids a Lipschitz estimate on the steep profile itself.

**Pole cutoff.** The difference between the cut and uncut speeds occurs only for $|y|\ge N^2$. Both speeds and their total $y$ derivatives are bounded by $e^{C_2 N}$ using the explicit profiles, the denominator bounds and the fixed bump scaling. After multiplying by $\sin^{3/2}\theta$, even the full first-derivative squared norm and the potential integral are $O(e^{C_3 N-2N^2})$. Thus we may freely compare to the uncut formula for energy purposes.

\newpage

## 14. The central bump and the bound for all large budgets

**Bump.** The change from restoring the central bump in the uncut speed is supported inside the plateau $H_N=N^3-1$. As a function of the added amount $h\ge0$, the change is a bounded smooth prefactor times a difference of reciprocals
$$
     (D_0+Vh)^{-1}-D_0^{-1},\qquad D_0=1+H_N+Va+b_0 .
$$
This follows by writing the speed as $-c/V+c(1+(1+b_0)/V)/(1+Vg+b_0)$. Here $D_0$ is comparable to $N^3$. For each $t$ the resulting difference in $\psi$ has sup norm and total variation $O(N^{-3})$. For detail, the reciprocal change at fixed slow coefficients is monotone in $h$ with derivative bounded by $C/(N^3+h)^2$, and the bump is monotone on each half. The derivatives through $V,a,b_0$ cost at most $C N^{-3}(1+|\partial_s b_0|)$ per unit $y$ on the support. Integrate over each phase period, using §10 and bounds on $p$. Summing with $\sin^{3/2}\theta$ and its $y$ derivative is harmless by exponential decay. Total variation is invariant under monotone reparametrization.

For a zero-endpoint error $f$ of this kind, the sine coefficients are bounded by $C N^{-3}/j$ by integration by parts. The squared derivative norm is at most $e^{C_4N}$ as in §13. Thus $\sum j|f_j|^2=O(N^{-5})$ by splitting at $e^{(C_4+1)N}$. This controls the required energy: by the interval Hardy inequality the form of $L$ is bounded by a constant times the Dirichlet Laplacian form. Apply the extension principle of §4 to its sine-series extension.

Combining by the energy norm triangle inequality, choosing $c_N$ and then letting $\sigma\downarrow0$ proves $\limsup(\log M)R(M)\le C$. For each fixed slack the construction works for every sufficiently large budget by taking $N=\lfloor\log(M/C_1)\rfloor$. There is no exchange of the limits in slack and budget.

\newpage

## 15. Reproduction and a smooth finite comparison

The certificate in `verify.py` uses 232-bit Arb arithmetic. For §6 split $l\in[0,d]$ into 256 equal intervals $[a,b]$ and $\tanh|q|$ into 512 intervals $[z_0,z_1]$. Bound the first part of the expression by
$$
       1-3z_1 b/2-3 b^2/8
$$
from below. For the remaining two terms minimize $E+T/E$ with $T=3z_0(16/9)a^3e^{-3d/2}$ and $E\ge4a^2(1-d^2/16)^2$. Divide the positive sum by $1+kb^2$ and take the minimum over the excursion boxes. Integrate with $w(q)dq=\sqrt{1-z^2}\,dz$ on the positive side and double. The resulting bound is greater than $15.25038$. The program separately encloses the gain in §8 by bounding both rational factors over the full range of $z$ used there.

For a smooth check with finite compression, in the cosine coordinate use the material map
$$
 X(a,t)=a+(1-a^2)b(\cos \tau+a\sin\tau),\qquad
 \tau=2\pi n t,\quad n=100,\quad b=\sqrt{5/(4\pi n)} .
$$
Here $a\in[-1,1]$ is a reference cosine, not initial angle. Compose with the inverse initial map to normalize labels. With $r=\sqrt2 b$ the area derivative $X_a$ lies in $[1-2r,1+2r]$. The maps are smooth on the sphere since $(1-X^2)/(1-a^2)$ extends smoothly and positively. It is at least $1-2r-r^2$ even along a segment between two positions. Hence the excursion in $-\operatorname{atanh}X$ is at most $2r/(1-2r-r^2)<d$. The area ratio is below $1.435$. Direct integration gives
$$
       U=-\tfrac12\int_0^1\int_{-1}^1 X_t X_a\,da\,dt
         =8\pi n b^2/15=2/3 .
$$
This is a feasibility check only. The extra subcycles make this particular example expensive.

\newpage

## 16. Independent checks and scope

The audit sums $w$ directly on the real line, computes the multiplier in §7 and integrates the optimized period. With 10 and 24 points per period it finds the same gain to more than 20 significant digits. An unboxed numerical quadrature of the path inequality, using the actual excursion in its factors, gives about $15.34$. Direct modal integration of §15 gives $D\approx524.63$. These are checks, not interval claims. A separate test solves for material paths given a smooth inverse label on an interior band and checks both closure and transport.

For a proof of equality one would need to control the **combined** return of different trajectories. In §5 we use only a maximal local mass bound from the excursion; §6 then minimizes for each label separately. This allows different labels to prefer incompatible histories. Conversely, to refute equality it suffices to construct a sequence obeying all constraints with scaled cost bounded strictly below $C$. A finite mode cut alone gives no upper bound on the cost of such a sequence.

### References

1. S. Michelin and E. Lauga, [Efficiency optimization and symmetry-breaking in a model of ciliary locomotion](https://doi.org/10.1063/1.3507951), [preprint](https://arxiv.org/abs/1007.2101v1), §§II, IV. Their angular amplitude and the log-coordinate excursion here are different.
2. H. Guo, H. Zhu, R. Liu, M. Bonnet and S. Veerapaneni, [Optimal ciliary locomotion of axisymmetric microswimmers](https://doi.org/10.1017/jfm.2021.744), [preprint](https://arxiv.org/abs/2103.15642v2), §3.2, including a displacement variance penalty.
3. M. Bauer, P. Harms and S. C. Preston, [Vanishing distance phenomena and the geometric approach to SQG](https://arxiv.org/abs/1805.04401v3), §3.2–3.3, critical Sobolev profiles and distance. Vanishing distance alone does not give a compression rate at fixed stride.
4. J. San Martín, T. Takahashi and M. Tucsnak, [An optimal control approach to ciliary locomotion](https://doi.org/10.3934/mcrf.2016005), [manuscript](https://hal.science/hal-01062663v1), especially the controls following (1.19). See also V. P. Ruban, [Optimal dynamics of a spherical squirmer in Eulerian description](https://arxiv.org/abs/1905.11002v1) on the modal dynamics.
