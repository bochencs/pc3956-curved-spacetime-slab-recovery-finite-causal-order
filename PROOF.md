# Recovering a curved spacetime slab from one finite order

## 1. Result

Let \(S\) be a compact connected smooth three-manifold without boundary. Consider a **closed** spacetime slab
\[
 \mathcal M=[0,T]\times S,\qquad g=-dt^2+g_t,\qquad 1\le T\le T_1 .
\]
The time orientation is increasing \(t\). Rescaling units permits a different fixed positive lower bound on \(T\). The spatial metric may change with time and position. We give the bounded geometry assumptions below. They allow spatial cut loci, nontrivial topology, nonzero Weyl curvature and nonstationary metrics. No embedding, time labels, spatial atlas, topology, field equations, total volume or equation of state are given to the estimator.

Write \(\mu\) for Lorentzian volume and \(\tau(x,y)\) for directed time separation, zero for pairs which are not chronologically ordered. An unlabelled finite partial order is obtained by a Poisson sprinkling of intensity \(\rho\,d\mu\), remembering causal order. With probability one all distinct comparable pairs are timelike. Let \(n\) be the random size. For two compact spaces with directed time functions define
\[
 d_j(X,Y)=\tfrac12\inf_{\mathcal R}
   \sup_{(x,y),(x',y')\in\mathcal R}
      |\tau_X(x,x')^j-\tau_Y(y,y')^j|,\qquad j=1,2,
 \tag{1}
\]
where \(\mathcal R\) ranges over correspondences surjective on both sides. We also use these formulas for comparison with directed finite arrays. Composition gives the triangle inequality. On the continuum class these are distances up to time-oriented isometry, as proved below. The second controls distortion of the timelike squared interval, including its zero extension.

**Theorem.** There are constants \(c,C,h_0>0\), depending only on the geometry bounds, and an order algorithm with the following properties. Choose \(0<h<h_0\), with \(\rho\ge1\). From order, intensity, \(h\) and class bounds, in \(O(1+n^3)\) arithmetic operations one obtains a directed finite time array \(D\). Except on an event of probability at most
\[
       C\big(h^{-32}+\rho^2 h^{-1}+1\big)e^{-c\rho h^4},              \tag{2}
\]
simultaneously
\[
 \begin{split}
   0\le \tau(x_i,x_j)-D_{ij} &\le Ch\quad\text{for every pair},\\
   d_2(\mathcal M,D)&\le Ch,\qquad d_1(\mathcal M,D)\le C\sqrt h .
 \end{split}                                                       \tag{3}
\]
Moreover \(\widehat t_i=\max_j D_{ji}\) and \(\widehat T=\max_i\widehat t_i\) recover all sampled times and the unknown duration to \(Ch\). The sample is an \(h\)-net in a background product distance. On this same event the true model passes a fidelity criterion (§6). All continua passing the criterion for that one order are within \(Ch\) in \(d_2\) and \(C\sqrt h\) in \(d_1\) of each other, even if selected after seeing the data. Section 7 supplies a finite search returning an actual order embedding and a smooth model in an explicit non-conformally-flat class. Section 8 gives a stronger spatial reconstruction for ultrastatic slabs. Under the uniform chart and spatial \(g_0\) injectivity radius bounds of §9, all passing geometries admit smooth comparisons preserving the time layers after a constant rescaling. They align matched points to \(Ch\), the metric tensors to \(Ch^{2/3}\) and the full curvature tensors to \(Ch^{1/4}\) in uniform norm on the closed slab.

In particular \(h=(A\log\rho/\rho)^{1/4}\) allows an arbitrary fixed polynomial confidence by choosing \(A\) large. The **sampled** proper-time resolution is the four-dimensional spacing times a logarithmic factor. The bound includes arbitrarily thin intervals, both time boundaries and arbitrarily long maximizing geodesics in the slab. It makes no claim that arbitrary order embeddings without a sampling criterion must be close.

**Geometry bounds.** Fix a smooth background spatial metric \(\gamma\) for each model, writing \(d_E=|\Delta t|+d_\gamma\). Use the following uniform parameters.

1. The background diameters and volumes are bounded above. Background balls of radius \(r\le r_*\) have volume between \(c_*r^3\) and \(C_*r^3\). There are uniformly regular local charts of fixed radius about every spatial point, with bounded metric coefficients and inverses. The smooth coefficients \(g_t\) extend to \([-1,T+1]\), are uniformly bounded in \(C^3\) in these charts, and
\[
 \Lambda^{-2}\gamma\le g_t\le\Lambda^2\gamma,\qquad
          |\dot g_t(v,v)|\le 2L g_t(v,v).
\]
2. Curvature as a covariant four-tensor in the positive metric \(g^+=dt^2+g_t\) has norm at most \(K\). Assume a uniform local convex-normal radius. More explicitly, for every base point in the slab an extended convex-normal neighborhood contains its \(d_E\)-ball of radius \(r_*\) and the image of the \(g^+\)-ball of radius \(r_*\) under its injective regular exponential map. The analogous small-coordinate estimates may be imposed uniformly on a slightly larger time strip. Only local convexity is required. All constants can be enlarged and \(r_*\) reduced. Every fixed smooth slab extending a little beyond its ends satisfies such bounds by compactness. For compact smooth families one can take common constants.

As geometric input the order algorithm uses only the constants in (4) and (5), including a small-scale threshold. Upper and lower bounds in those inequalities may equivalently be supplied as class parameters. We prove them from the above hypotheses. Standard elementary facts of smooth Lorentzian geometry used here are the geodesic and Jacobi equations, the causal cone description in a convex-normal neighborhood, and existence of a maximizing causal geodesic in a globally hyperbolic region. For the last fact in this setting one can parametrize causal curves by \(t\). They are \(\Lambda\)-Lipschitz in \(d_\gamma\). Uniform limits are causal and proper time is upper semicontinuous, by the convex speed constraint and concavity of \(\sqrt{1-|v|^2}\) on the unit ball in local coordinates. A maximizing curve is locally the normal geodesic, up to parametrization, and is timelike if its length is positive. The extended time coordinate allows use of ordinary local geometry at the closed endpoints.

**Relation to previous results.** The conformal-diamond construction of Damböck [1] uses count weights and a path algorithm. We use that general idea with an additional observable that detects the coordinate scale of a step, lower confidence weights and a different mesh argument. The count observable and the factorial-moment method also appear in [2]. We need no coefficients from the higher-order vacuum expansions discussed there. Madsen [3, Corollary 5.6] studies approximate smooth isometries on deep interiors under well-conditioning. His later [4, Theorem 2.16] estimates local proper times for tested pairs with a lower count at the geometric scale, as part of curvature recovery. Here the output concerns all pairs of a single order and global directed distances on the entire closed slab. Section 9 converts squared-interval control to smooth geometric comparison, including a curvature bound obtained by averaging in the matched coordinates. For exact statistical identifiability, Braun [5, Theorem 1.4 and Lemma 2.10] proves that two finite-volume globally hyperbolic spacetimes are smoothly isometric if and only if the chronological adjacency-matrix distributions of \(k\) i.i.d. normalized-volume samples coincide for all \(k\in\mathbb N\). Section 5 explains how conditioning on cardinality, exchangeable labeling, and boundary extension recover the closed-slab identifiability conclusion from [5], and gives an alternative derivation via the quantitative total variation bound (14); the advance here lies in the quantitative bound (14) and the finite-density slab reconstruction estimates.

## 2. Two uniform volume estimates

For \(x\prec y\) put \(b=t_y-t_x\), \(s=\tau(x,y)\), and \(I(x,y)=I^+(x)\cap I^-(y)\). Define
\[
 A(x,y)=\big(I^-(y)\setminus I^-(x)\big)
         \cup\big(I^+(x)\setminus I^+(y)\big)
\]
within the slab. There are \(c_A,C_A,C_V,b_0>0\), with \(b_0\le1\), such that
\[
                  c_A b\le\mu(A(x,y))\le C_A b,                  \tag{4}
\]
\[
 \left|\frac{\mu(I(x,y))}{\kappa s^4}-1\right|\le C_V b^2
         \quad (s>0,\ b\le b_0),\qquad \kappa=\pi/24 .             \tag{5}
\]
In (5) there is no lower bound on \(s/b\).

**Proof of (4).** At a fixed spatial point, a past occupies a time prefix. For two arbitrary nearby events of \(d_E\)-distance \(u\), their past prefix lengths differ by at most \(C u\), uniformly in that spatial point. To check this, take a causal path ending at the first event. Change every time \(t\) on it to \(t-\epsilon e^{-\lambda t}\), keeping spatial positions. Take \(\lambda=2L+1\) and \(\epsilon=C_0 u\) small. The time derivative \(1+\lambda\epsilon e^{-\lambda t}\) exceeds the possible spatial norm increase \(\exp(L\epsilon e^{-\lambda t})\). At the end the advance can be made at least \((2+\Lambda)u\) by choosing \(C_0\) large. This permits a timelike connection to the second event along a short background path. If the original departure time was less than \(\epsilon\), the required prefix estimate in this direction already holds for that departure. Otherwise the new path is in the slab. Exchange the events and reverse time for the future estimate. Integration gives the upper bound, since \(d_E(x,y)\le(1+\Lambda)b\) for a causal pair. Large \(b\) costs only a uniform change of constant.

For the lower bound take first \(b\) small. Suppose \(t_x\ge1/4\). In coordinates centered at the spatial point of \(x\), normalized by \(g_{t_x}\), take a fixed small annulus of radii \([a,2a]\). For a spatial point \(z\) in it, the latest departure time \(u(t,X;z)\) reaching \((t,X)\) near \(x\) satisfies
\[
 u_t=1+O(a),\qquad
 \nabla_X u=\frac{z-X}{|z-X|}+O(a)
\]
for \(|X|+|t-t_x|\le c a\). Indeed the null equation is
\[
 0=-(t-u)^2+g_t(X)(z-X,z-X)+O((|t-u|+|z-X|)^3).
\]
The error has first derivatives of order two by the local exponential map, obtained also by integrating the geodesic equation and its first variations. The past root has \(t-u\asymp a\), so implicit differentiation gives the estimates. This is the actual arrival threshold since any path with such small time span stays in the convex-normal chart. Take \(a\) small, then \(b\ll a\). On the half-annulus \(z\cdot (X_y-X_x)\ge0\) the difference \(u(y;z)-u(x;z)\) is at least \(b-C(a+b/a)b\ge b/2\), by integration along the coordinate segment and \(|X_y-X_x|\le C b\). Both thresholds are positive. The annulus has fixed positive volume, proving the lower bound. If \(t_x<1/4\) use the time-reversed argument at \(y\). For a larger \(b\), take an initial subpair of a fixed small time length on a causal path. The corresponding differences of nested pasts and futures are subsets of the original differences. Since \(b\le T_1\), this proves (4).

**Boosted normal coordinates.** On a unit proper-time maximizing geodesic of length \(s\) and time span \(b\), write \(B=t'\). The time component of the geodesic equation gives
\[
             |d\log B/dt|\le L,\qquad
       e^{-LT_1} b/s\le B\le e^{LT_1} b/s .                      \tag{6}
\]
In particular the orthonormal frame with this timelike tangent and three perpendicular unit spatial directions, parallel along the geodesic, has \(g^+\) operator norm \(O(b/s)\). The same bound holds for its *exterior square*. In the background orthonormal frame with first vector \(\partial_t\), a Lorentz transformation is, up to spatial rotations, one boost. Its Euclidean singular values are \(\lambda,1,1,\lambda^{-1}\), with \(\lambda=B+\sqrt{B^2-1}\). This proves both bounds.

Transport the frame along radial geodesics of framed Euclidean initial length \(r\le c_0 s/b\) from any point of the geodesic, with \(c_0\) small. Their background initial speeds are at most \(C(b/s)r\). The geodesic equation in a uniform chart keeps the speeds at most twice a fixed multiple of this throughout the unit parameter interval. Parallel transport and its exterior square have bounded background norms by the linear transport equations. Thus in the transported frame the Riemann tensor is \(O((b/s)^2)\) by antisymmetry on each pair. Raising one index in this frame uses the fixed Minkowski matrix. In particular,
\[
     \|\mathrm{Riem}(\,\cdot\,,V)V\|\le C(b/s)^2 r^2                 \tag{7}
\]
in frame coordinates, for the radial velocity \(V\). The bound applies equally to spacelike radial directions. A Jacobi field on this unit interval with initial data \(J(0)=u,\,J'(0)=v\) therefore has endpoint
\[
         J(1)=u+v+O\big((b/s)^2 r^2(|u|+|v|)\big)                  \tag{8}
\]
in the transported frame. Integrate the second derivative twice, absorbing a small multiple of the supremum. For \(u=0\) this controls the exponential differential. In framed normal coordinates the metric and volume density consequently differ from their Minkowski values by \(O((b/s)^2 r^2)\).

**Proof of (5).** Center these coordinates at \(x\) with time axis toward \(y\). Then \(y=(s,0)\). For \(b_0\) small the ball \(|Z|\le 5s\) is a regular chart inside the chosen convex-normal neighborhood. Its metric error is \(O(b^2)\). Every future-directed causal curve in the ball has positive coordinate-time derivative and coordinate spatial speed at most \(1+Cb^2\). Speeds below \(1-Cb^2\) suffice for timelikeness. The entire diamond lies in this ball. To see the containment without a bounded boost assumption, the ordinary speed bound puts all causal paths from \(x\) to \(y\) in the common convex-normal neighborhood. For any interior \(z\) concatenate the two geodesics from \(x\) to \(z\) and \(z\) to \(y\). Deform this broken path continuously by moving the corner back along its first leg towards \(x\) and using the unique geodesic for the new second leg. The paths remain causal by transitivity and local convexity. Starting at the direct geodesic, a first path touching the chart sphere would stay in the closed ball, where coordinate time ranges from 0 to \(s\) and speed is at most two. It cannot reach radius \(5s\). This proves containment. Conversely every point in the narrower Minkowski diamond is reached by its two straight legs, which are causal and stay in the slab by monotonicity of original time. The two enclosing Minkowski volumes are \(\kappa s^4(1\pm Cb^2)^3\), by integrating three-ball volumes over time. The volume density comparison proves (5). This use of the bivector norm avoids losing two additional powers of the boost.

## 3. The observable edge weights

Count strict interval elements \(k_{ij}\) and the elements of the difference union in (4), \(m_{ij}\), excluding both endpoints throughout. Null boundaries have zero volume since a cone meets a vertical line in at most one boundary point. For all ordered pairs put
\[
 b^+_{ij}=c_A^{-1}(\sqrt{m_{ij}/\rho}+h^2)^2 .
\]
One may clip \(b^+_{ij}\) at a known upper bound on the duration. Use the edge \(i\to j\) only if \(i\prec j\) and \(b^+_{ij}\le b_0\). Its weight is
\[
 w_{ij}=
 \frac{(\sqrt{k_{ij}/\rho}-h^2)_+^{1/2}}
      {\{\kappa(1+C_V(b^+_{ij})^2)\}^{1/4}} .                    \tag{9}
\]
Compute \(D_{ij}\) as the maximum total weight of a directed path from \(i\) to \(j\), or zero in the absence of such a path. For an empty order declare failure and set the duration estimate to zero. Counting by triples and dynamic programming in a topological order have the stated cost. An unlabelled order determines the arrays up to a common relabelling.

For a Poisson variable \(Z\) of mean \(\rho v\),
\[
 \Pr\{|\sqrt{Z/\rho}-\sqrt v|>h^2\}\le 2e^{-\rho h^4}.
\]
Indeed the Chernoff divergence at intensity ratio \(u\) satisfies \(u\log u-u+1\ge(\sqrt u-1)^2\). For any prescribed two distinct points, after adding them to an independent sprinkling the two counts obey this estimate with their respective volumes. No independence between the counts is needed. The expected number of ordered pairs failing either test is at most \(4\rho^2\mu(\mathcal M)^2 e^{-\rho h^4}\), by the Poisson pair formula. The formula follows by conditioning on the total count, choosing two of the iid points in order and cancelling \(n(n-1)\) against the factorial. We use this same formula for the path witnesses below.

On the event of simultaneous success, \(b\le b^+_{ij}\le C(b+h^4)\) for every comparable pair. Thus (5) proves \(w_{ij}\le s\) on every retained edge. For a sufficiently small constant \(b_1>0\), every pair with \(b\le b_1\) is retained and
\[
              w_{ij}\ge s-Csb^2-C h^2/s\qquad(s>0).               \tag{10}
\]
Indeed after squaring (9) the numerator is at least \(\sqrt{\mu(I)}-2h^2\). Use (5), then divide the squared deficit by \(s+w_{ij}\ge s\). The additional \(s h^8\) is absorbed into \(C h^2/s\). Concatenation of causal paths proves \(D\le\tau\).

## 4. Recovering length along arbitrary maximizing geodesics

Fix any two timelike endpoints with proper time \(s\ge C_0 h\). Let \(\sigma\) be a maximizing unit-speed geodesic between them. Set
\[
          m=\lceil\sqrt{s/h}\rceil,\quad \ell=s/m .
\]
At each of its \(m-1\) internal division points use the image of the open Euclidean ball of radius \(h\) in the parallel orthonormal frame of §2, with the geodesic tangent first. These are auxiliary existence sets. The algorithm never needs them or the geodesic.

Their volumes are at least \(c h^4\), by (8), since \(bh/s\le T_1/C_0\). The background coordinate displacements are at most \(C b h/s\), while the time from each center to either slab boundary is at least \(c b/m\) by (6). Since \(h/\ell\le 2/\sqrt{C_0}\), a sufficiently large \(C_0\) puts all these sets inside the slab, strictly time-ordered, and every successive time span is at most \(C b/m\le b_1\). This includes both end segments.

Suppose each ball contains a sprinkled point. Write \(v_i=(u_i,z_i)\) for its vector in the parallel frame, using \(v_0=v_m=0\). Between consecutive knots join the chosen points by
\[
             \alpha(a)=\exp_{\sigma(a)} V(a),
\]
where \(V\) interpolates the two endpoint vectors linearly in the parallel frame over the length \(\ell\). Its norm is at most \(h\) and that of its covariant derivative is at most \(2h/\ell\). By (8) applied to the variation of the radial geodesic, the tangent of \(\alpha\) in the radially transported frame is
\[
           (1,0)+(v_{i+1}-v_i)/\ell
                      +O((b/s)^2 h^2).
\]
For large \(C_0\) this is future timelike with proper speed at least one half. Monotone time ensures the path is in the slab. The inequality \(\sqrt{a^2-|z|^2}\ge a-C|z|^2\) for these arguments proves that successive true lengths satisfy
\[
 s_i\ge \ell+u_{i+1}-u_i-C h^2/\ell-C\ell (b/s)^2h^2,\qquad
 s_i\ge\ell/2 .                                                     \tag{11}
\]
The first-order time changes telescope. Also \(\sum s_i\le s\) by concatenation. Combining (10) and (11), the loss on this one path is at most
\[
    C\left(\frac{m^2 h^2}{s}+\frac{b^2 h^2}{s}
                      +\frac{s b^2}{m^2}\right)\le Ch.              \tag{12}
\]
This accounts for the second-order transverse displacements, the curvature of the variation, the edge count fluctuations and the small-diamond bias. When \(s<C_0h\), nonnegativity suffices.

For fixed endpoints the probability of missing any one of the required neighborhoods is at most \(C h^{-1}e^{-c\rho h^4}\) by a union bound. At a cut point one may simply fix **any** maximizer for the prescribed endpoints when bounding the probability of failure of the *observable* conclusion. No simultaneous measurable selection is needed. The event of a deficient array entry with the count tests valid is measurable and is contained in this failure for each choice. Integrate the resulting probability bound by the pair formula. Together with §3 this proves the sample assertion with (2).

## 5. The entire slab and statistical identifiability

The function \(\tau^2\) is uniformly Lipschitz on pairs in the product background distance. We give details that will also permit finite searches. For a maximizing timelike geodesic parametrized by time over an interval of length \(b\), let \(v\) be its spatial velocity. By (6),
\[
                  1-|v|_{g_t}^2\ge c(s/b)^2 .                     \tag{13}
\]
Move each endpoint by at most \(u\) in \(d_E\). If \(s^2\le C_0 u\) the one-sided bound \(s^2-\widetilde s^2\le C_0u\) holds already. Otherwise use \(O(u)\) units of time at each end to connect the new spatial point to the old one at speed at most one half, choosing the connecting durations greater than the time shifts in magnitude. Fit the old spatial track into the remaining interval by an affine change \(t\mapsto f(t)\). This has \(|f(t)-t|\le C u\), \(|f'-1|\le Cu/b\). The squared proper speed in the old parameter loses at most \(C u/b\), which by (13) is less than half the old squared speed for sufficiently large \(C_0\). Integrating the speed loss gives at most \(C b u/s\). Squaring proves the claim after exchange of the pairs. On a common slab the same proof covers a uniform perturbation of the spatial metric of size \(u\) in the background tensor norm. It contributes \(O(u)\) to the squared speed loss. All estimates extend to pairs at the time boundaries, and to the slightly extended strip with uniform bounds.

A deterministic \(h/2\)-net for \(d_E\) of size at most \(C h^{-4}\) exists by packing, since the slab intersection of a ball of radius \(r\le r_*\) has volume at least \(c r^4\), even on its boundary. Missing a radius-\(h/2\) ball at one of these centers has total probability at most \(C h^{-4}e^{-c\rho h^4}\). On the resulting event pair each sampled point to every continuum point within \(h\). Section 4 and the squared Lipschitz estimate give (3), since \(|\sqrt a-\sqrt b|\le\sqrt{|a-b|}\). To recover \(t_i\), choose a sample within \(h\) of time zero at the same spatial position as \(x_i\). It can reach \(x_i\) by a short connection followed by a vertical path, losing at most \(Ch\) in proper time, unless \(t_i\le Ch\) already. The upper bound follows from the time parametrization. Using the net at the terminal boundary gives the assertion about \(T\).

**Separation by directed distances.** The two profiles \(\tau(x,\cdot),\tau(\cdot,x)\) together separate points of the closed slab. Different times are separated by the maximum backward separation. Distinct points at the same time have disjoint small vertical tests, using the speed bound and whichever side is available. If (1) vanishes, close the approximating correspondences and take a Hausdorff-convergent subsequence in the compact product. The limit is surjective, preserves \(\tau\) and hence is the graph of a bijection by separation. A closed graph here gives a homeomorphism. It preserves the time function and thus both boundary components.

For smoothness near a point choose four nearby events in its timelike future, or past at the terminal end, such that the four squared time separations to them have independent differentials there, both in the source and after applying the homeomorphism in the target. Such choices form open dense subsets in the product of small timelike neighborhoods by the first variation formula. Indeed the initial tangent vectors in a normal neighborhood range through an open set, and the covectors are their metric duals times a nonzero constant. The homeomorphism takes chronological sets to chronological sets, so the two open dense conditions can be met simultaneously. At a boundary use the smooth normal-coordinate extensions. These functions give smooth coordinates in which the homeomorphism is the identity, and likewise for its inverse. Infinitesimal squared separation on the open timelike cone determines the quadratic form by polarization, giving an isometry, with boundary values by continuity.

**Statistical consequence.** Let \(\mathbb P^\rho_g\) be the law of the unlabelled finite order, including its size. Two candidate continua whose \(d_2\) distance exceeds \(2Ch\), or whose \(d_1\) exceeds \(2C\sqrt h\) with the constants of (3), have
\[
  \|\mathbb P^\rho_g-\mathbb P^\rho_{\tilde g}\|_{\rm TV}
   \ge 1-2 C(h^{-32}+\rho^2 h^{-1}+1)e^{-c\rho h^4},                \tag{14}
\]
where total variation is the supremum over events. Indeed the two success neighborhoods for the observable \(D\) are disjoint. This does not assume a coupling of the two sprinklings.

Equality of the full laws \(\mathbb P^\rho_g=\mathbb P^\rho_{\tilde g}\) at **one** known positive intensity is equivalent to time-oriented isometry of the closed slabs. This exact identifiability conclusion already follows from Braun [5, Theorem 1.4 and Lemma 2.10]: equality of the Poisson size laws yields equal total volume \(\lambda=\mu(\mathcal M)=\mu(\tilde{\mathcal M})\), and conditioning on each cardinality \(k\in\mathbb N\) (each of strictly positive probability) yields the unlabelled chronological order law of \(k\) i.i.d. normalized-volume samples, which almost surely lie in the globally hyperbolic open interior \(\mathcal M^\circ=(0,T)\times S\) (causally continuous and chronocomplete by [5, Lemma 2.10]). Assigning an independent uniform random permutation of \(\{1,\dots,k\}\) to the vertices converts this unlabelled order law into the exchangeable distribution of the random chronological adjacency matrix \(C^k(X_1,\dots,X_k)\) for every \(k\in\mathbb N\), so [5, Theorem 1.4] gives a smooth chronology-preserving isometry \(\iota:\mathcal M^\circ\to\tilde{\mathcal M}^\circ\). Because \(\iota\) preserves \(\tau\) on \(\mathcal M^\circ\) and \(\tau\) extends continuously to the closed slab and separates boundary points (recovering \(t(x)=\sup_{y\in\mathcal M^\circ}\tau(y,x)\)), \(\iota\) extends to a \(\tau\)-preserving homeomorphism between the closed slabs, which is a smooth time-oriented isometry up to both boundaries by the four-event normal-coordinate argument above. The total variation inequality (14) provides an alternative derivation of this exact identifiability conclusion: conditional on each size \(k\), the unlabelled order distributions coincide independently of intensity, so \(\mathbb P^{\rho'}_g=\mathbb P^{\rho'}_{\tilde g}\) for arbitrarily large \(\rho'\) and (14) forces \(d_2(\mathcal M,\tilde{\mathcal M})=0\); conversely, a time-oriented isometry preserves volume and chronology. Accordingly, the exact identifiability statement is presented as an alternative derivation of [5], while the advance beyond [5] lies in the quantitative total variation bound (14) and the finite-density slab reconstruction estimates of §§1–9. The conclusion concerns the full distribution at one intensity; a single small realization can be compatible with many different models.

## 6. A fidelity criterion independent of the time estimates

Fix an absolute small constant \(\beta>0\) as below. For a proposed model and injection require the following tests.

* Strict order agrees with chronology, and incomparable distinct pairs are causally unrelated. The image is a \(2h\)-net for \(d_E\).
* For the total count, and for each of the two counts of §3 on every comparable pair, require \(|\sqrt{\mathrm{count}/\rho}-\sqrt{\mathrm{volume}}|\le h^2\), using the whole volume for the total count.
* Every open chronological interval of volume at least \(\beta h^4\), with arbitrary endpoints in the slab, contains a point of the image.

A compatible model admits such an injection. No condition in this definition uses \(D\), the model's time separations or agreement with a reconstructed metric.

**The witnesses follow deterministically.** Each auxiliary ball of §4 contains a chronological interval of volume at least \(\beta h^4\). In the framed normal chart at the center take the endpoints at time coordinates \(-h/8,h/8\) on the tangent axis. For sufficiently large \(C_0\), the cone speeds on the radius-\(h\) ball are between \(1/2\) and \(2\) in the sense of §2. The same first-contact argument as for (5) confines the interval to the ball. Indeed the ordinary time span is \(O(bh/s)\), arbitrarily small at large \(C_0\), so the convex-normal argument applies. The inner straight diamond of speed \(1/2\) has volume at least \(\frac12\kappa (h/4)^4 2^{-3}\) including density. We may take \(\beta=\kappa/8192\). Thus (9)–(12) and the net condition give (3) for every passing injection, up to enlarging constants. In particular two passing continua, chosen even after seeing the order, have \(d_2\le Ch\) and \(d_1\le C\sqrt h\).

**The tests hold with high probability.** We prove the stronger result with radius \(h\), count tolerance \(h^2/2\) and threshold \(\beta h^4/4\). Only the third test needs proof. For every \(v>0\) sufficiently small take a deterministic product net of mesh \(u=c_1 v\). Every open interval \(I(p,q)\) of volume at least \(v\) contains a net-endpoint subinterval of volume at least \(v/2\). Indeed round \(p\) a distance \(C_1 u\) forward in time and \(q\) by the same amount backward, then move each by at most \(u\) to a net point. The new endpoints are chronologically inside the old time cones by the speed allowance, for \(C_1\) large. This construction stays in the slab since the original time span is at least \(c v\) by the spatial volume bound. The volume change is \(O((1+C_1)u)\) by the arbitrary-endpoint prefix and suffix estimates in §2, hence small for \(c_1\) sufficiently small. This proves the claim. There are \(O(v^{-8})\) pairs of net points. Their probability of a missed interval of volume at least \(v/2\) is bounded by \(C v^{-8} e^{-\rho v/2}\). Taking \(v=\beta h^4/4\), and the stronger count tolerances in §3, proves (2). For (3) alone the proof in §§3–5 gives the smaller prefactor \(C(h^{-4}+\rho^2 h^{-1}+1)\).

This is a confidence criterion. It cannot certify that an adversarially chosen order was generated at random. There is no requirement of an exhaustive search across all smooth manifolds to construct \(D\).

## 7. A finite selector of smooth models

The abstract compatibility test can be implemented with slack. We give a finite, possibly very expensive, **sound** search which succeeds with the probability in (2). Its negative outcome means that no model passed this finite test. It does not rule out an embedding precisely on the boundary of one of the tolerances of §6.

For specificity fix \(T=1\), \(S=\mathbb R^3/\mathbb Z^3\), \(\gamma\) the flat metric. Allow smooth positive symmetric matrix fields \(g_t(x)\) with fixed ellipticity and \(C^3\) bounds in periodic coordinates on \([-1,2]\). Use uniform geometry constants for a class with doubled upper bounds and halved lower ellipticity, allowing the selector this slack. These geometry constants exist by the uniform geodesic equation and its first variations at small radii. For example on a small coordinate ball, the exponential map based at any point of the ball differs from the affine map in derivative by \(O(r)\) on velocities of length \(O(r)\). Its image contains the ball on enlarging the velocity radius by a fixed factor, by contraction. Squared Euclidean distance from the center is strictly convex on geodesics in a slightly larger ball, by the Christoffel bound. Thus the unique short joining geodesics stay in the ball. A geodesic contained in a sufficiently small ball has length in coordinates \(O(r)\), by the same convexity or the bounded curvature of its Euclidean arc-length parametrization. This gives the stated local convexity. The search uses bounding constants as inputs. They can be conservative. For real parameters the finite arithmetic implementation uses an upper mesh and lower safety margins, or rational input bounds.

This subclass has unrestricted spatial dependence within the bounds and no finite-parameter assumption. For a simple non-conformally-flat example take
\[
            g_t=dx^2+(1+\epsilon\cos(2\pi x))^2 dy^2+dz^2,
                        \qquad 0<\epsilon<1/2.
\]
The two-dimensional factor has curvature \(-f''/f\) for \(f=1+\epsilon\cos(2\pi x)\), so the spatial Ricci tensor is not proportional to the metric where this curvature is nonzero. In an ultrastatic four-metric \(C_{0i0j}\) is one half the trace-free spatial Ricci tensor, by direct Weyl decomposition.

### 7.1. Finite metric and position nets

Use a small rational tolerance \(u>0\) with
\[
                 u\le c_2 \min\{\beta h^4,e^{-\rho h^4}\}.         \tag{15}
\]
An arbitrarily smaller rational tolerance works. Take a finite uniform \(u^2\)-net of the input metrics in supremum norm, with smooth centers satisfying the enlarged bounds, and a position net of mesh \(u^2\) for the possible image of every label. These nets are independent of the true metric. The spelling of the labels is irrelevant since all assignments to the finite net are tested.

Here is one explicit metric net construction. In space convolve with the product Fejér approximate identity of degree \(m\) in each coordinate. Its mass is one, and its mean coordinate distance is \(O((1+\log m)/m)\), by bounding each kernel by \(C\min(m,1/(m|x|^2))\) for \(|x|\le1/2\). In time take the Bernstein polynomial of degree \(k\) on \([-1,2]\). Its error is \(O(k^{-1/2})\) by the binomial variance. Both preserve ellipticity by positivity. Each time derivative of order \(j\le3\) uses the corresponding \(j\)-th finite differences, times \((k)_j/3^j\), averaged by the lower-degree Bernstein basis. The integral formula for finite differences shows that this preserves the corresponding derivative bound, including mixed derivatives after spatial convolution. Choose \(m,k\) so the sum of errors is below \(u^2/3\). All real Fourier coefficients in sine and cosine notation at the Bernstein nodes have known bounds. Enumerate rational roundings of all of them, symmetric in matrix indices, on sufficiently fine finite grids. The error of rounding in \(C^3\) is bounded by the grid width times the sum of the norm bounds of the finitely many basis functions. Make this smaller than \(u^2/3\) and smaller than one quarter of the allowed slack. Use only polynomials certified inside the enlarged bounds. Certification is finite by checking the eigenvalue and derivative inequalities with inward margins on a fine regular grid, using the computable derivative bounds through order four of these finite polynomials to extend to the grid cells. A fixed rounding error much smaller than the slack in the test values is enough. Thus every true metric has at least one surviving approximant. No assertion that a general member of this class is real analytic is needed.

### 7.2. Finite causal and volume tests

Write \(p^\pm(v)\) for moving an event vertically by \(\pm v\), using the extension when necessary. All the following operations use only the candidate metric and its bounds. There is a finite predicate \(B(p,q)\) such that
\[
        q^-(u)\in J^+(p)\ \Longrightarrow\
            B(p,q)\ \Longrightarrow\ q\in I^+(p).                \tag{16}
\]
We include the construction to avoid an oracle for exact geodesics. If \(b=t_q-t_p<u\) return false. Otherwise break this time interval into equal steps between \(r/2\) and \(r\), with \(r\ll u\). Enumerate piecewise affine spatial paths using grid mesh \(r^2\) at the intermediate times, the actual two spatial endpoints and all short lifts of each segment to the covering space. Keep only coordinate speeds bounded by \(2\Lambda+1\). Require an upper bound on the speed in the starting metric of each segment at most \(1-C_3 r\), using numerical enclosures of width at most \(r\). Choose \(C_3\) greater than the variation bound for this speed along a segment, so every certified segment is timelike.

For completeness take a causal path ending by \(t_q-u\). Leave its initial time fixed and dilate time according to
\[
       t\longmapsto t+\alpha(e^{\lambda(t-t_p)}-1),\qquad
       \lambda=2L+1,\quad \alpha=c_3u ,
\]
with \(c_3\) small. The final delay is at most \(u/2\). The new derivative exceeds the possible metric speed increase
\(\exp(L\alpha(e^{\lambda(t-t_p)}-1))\) by at least \(c u\). Wait vertically at the end until \(q\). The resulting path has speed at most \(1-cu\). Its chords have starting-metric speed at most \(1-cu+Cr\) by integrating velocities in that fixed norm. Rounding the interior vertices adds at most \(Cr\). Taking \(r/u\) sufficiently small gives a certified path. This includes the purely vertical case. For the reverse test, if \(B(p,q^+(u))\) is false then \(q\notin J^+(p)\). These are decisive one-sided certificates even when the original pair is almost null.

Here and below an arrival function can be truncated beyond time \(3/2\) for endpoints in \([0,1]\). At any fixed destination in space the future occupies a suffix of time, and the change in its threshold from perturbing its starting event by \(w\), moving the destination by \(w\), and perturbing the metric by \(w\) in uniform norm is \(O(w)\). For the starting event and destination this follows as in (4), adding short vertical-time connections with bounded spatial speed at the ends. For the metric use the dilation just displayed with \(\alpha=Cw\), which absorbs the \(O(w)\) speed increase. Interchange the two paths' data for the reverse bound, clipping late arrivals at the truncation level. The analogous past threshold bound uses time reversal. In particular the symmetric difference volume of each cone within the slab is \(O(w)\) under these perturbations. If the time threshold falls exactly at a boundary, its clipped value has the same bound.

It follows that the required volumes are computable to absolute error \(Cu\) by finite product quadrature. For clarity, take boxes of diameter at most \(u\), evaluate the chronological predicates (16) at their centers, and use the union, intersection and difference rules of §§2–3. Uncertainties in a forward cone are confined at each spatial location to a time strip of length \(Cu\) about the cone threshold, by (16) and its spatial variation. For a backwards cone one can run the same test with reversed time. A bounded number of such masks suffices. The volume density has a uniform Lipschitz bound and can be evaluated with error \(u\). This proves the claimed accuracy also when the cone vertices are not sample points.

### 7.3. Selection and its success probability

Enumerate the nets in §7.1, discarding repeated image points. Apply the following finite tests to each assignment.

1. Require \(B(p,q)\) for every ordered pair and failure of \(B(p,q^+(u))\) for every directed nonrelation between distinct points. Check that a deterministic product \(h/8\)-net of the slab is within \(3h/2\) of the assigned points in \(d_E\).
2. Apply the count tests of §6 with the computed volumes clipped at zero and tolerance \(3h^2/4\). Use \(c_2\) sufficiently small that the numerical square-root errors are less than \(h^2/16\).
3. Set \(v=\beta h^4\). Use the inner endpoint net from §6, chosen with mesh sufficiently small that the rounding there loses at most \(v/8\) in volume. For every net pair whose computed interval volume is at least \(2v/3\), require an image point \(w\) with both \(B(p,w)\) and \(B(w,q)\) true. Require the volume errors below \(v/24\).

Return any survivor, or declare the finite test negative. The comparisons with numerical tolerances can use rational outward bounds, rejecting any ambiguous case. The arithmetic precision can be chosen in advance with errors much smaller than the fixed gaps between the thresholds in these tests and in the soundness and completeness arguments.

Every survivor passes §6. In particular an interval of volume at least \(v\) contains an inner net interval of volume at least \(7v/8\), and its certified image point is interior. For completeness suppose the stronger probabilistic tests of §6 hold in the true model. In addition exclude sample pairs lying within \(C_4 u\) in time of the arrival threshold of one at the other's spatial position, in either order. Their failure probability is at most \(C\rho^2 u\) by the pair formula and time-strip volume. The first condition in (15) and the stronger count tests leave slack in the volume and net checks, since rounding the metric and events changes volumes by \(O(u^2)\). The threshold exclusion and (16) ensure correct certification of every relation and nonrelation, taking \(C_4\) sufficiently large. Distinct image points can be assured by additionally excluding sample separations \(\le 3u^2\), at cost \(C\rho^2u^8\).

For test 3 every queried net interval has true volume greater than \(v/2\) by the same comparisons. Move its first endpoint forward and its second backward by \(C_5u\). The true inner volume remains above \(v/4\) by §2 if \(c_2\) is small. It therefore contains a true sample. Its rounded image passes both certificates. For the first leg, delaying the start by \(C_5u\) gives at least \(c C_5u\) of arrival margin in the unshrunk interval, by advancing a path's times as in the proof of (4), with initial advance at most \(C_5u\) and final advance at least \(c C_5u\). The last leg already has the needed end margin. The \(O(u^2)\) perturbations preserve both with \(C_5\) large. Thus at least one candidate survives. The additional error probabilities are absorbed by (2). This establishes a sound continuum selector with a high-probability guarantee for graphs drawn from the specified smooth input class.

## 8. Spatial distances at full sample resolution for ultrastatic metrics

Assume in this section that \(g_t\) is independent of \(t\). Write \(d\) for its spatial geodesic distance, and take a known positive lower bound for spatial injectivity radius. Spatial coordinates and the metric remain unknown. There is an order procedure giving all sampled spatial distances to \(Ch\) on the same event as (3), and hence reconstructing the whole compact spatial manifold to \(Ch\) in ordinary Gromov–Hausdorff distance. This includes spatial pairs too far apart to communicate during the slab. The proof uses neither a small spatial diameter relative to \(T\) nor a curvature sign.

Write \(x_i=(t_i,z_i)\). In an ultrastatic metric one has
\[
             \tau(x_i,x_j)^2=((t_j-t_i)_+^2-d(z_i,z_j)^2)_+.
\]
Indeed Jensen's inequality bounds proper length in terms of average speed and a minimizing spatial geodesic attains the bound for timelike pairs. Choose \(a>0\) with \(25a<\min(1,\mathrm{inj}(S))\), and put \(g(r)=\max(a,\min(8a,r))\). For pairs with true time gap at least \(8a\), compute
\[
 \widehat G_{ij}=
 \sqrt{\max\{a^2,\min\{64a^2,\,
     (\widehat t_i-\widehat t_j)^2-D_{ij}^2-D_{ji}^2\}\}} .
\]
It estimates \(g(d(z_i,z_j))\) to \(Ch\), including spacelike pairs, because the clipping precedes the square root.

Use reference layers \(E,L,A\) defined by \(\widehat t_i/\widehat T\) in \([0,1/10]\), \([9/10,1]\), \([9/20,11/20]\) respectively. Each is a \(C h\)-net of the spatial manifold after projection. Indeed use the spacetime net at the middle time of each layer, (3), and uniform comparison with the background. For a point \(i\) in the lower estimated half take witnesses \(W=L\); otherwise take \(W=E\). All true time gaps from \(i\) or from \(A\) to those witnesses are at least \(0.35T-Ch>8a\) for small \(h\), since \(8a<0.32\). For two members of \(A\) use \(W=L\). For the chosen comparisons let
\[
                R_{ij}=\max_{k\in W}
                           |\widehat G_{ik}-\widehat G_{jk}|.
\]
Since \(g\) is 1-Lipschitz, \(R_{ij}\le d(z_i,z_j)+Ch\). There are two lower bounds.

* If \(d(z_i,z_j)\le4a\), extend a minimizing geodesic backward from \(z_i\) an additional \(2a\). The extension still minimizes from its new endpoint to \(z_j\). A witness within \(Ch\) of that endpoint gives \(R_{ij}\ge d(z_i,z_j)-Ch\), since both distances are in the unclipped range. At coincident projections the inequality is automatic.
* If \(d(z_i,z_j)>4a\), a witness within \(Ch\) of \(z_i\) gives \(R_{ij}\ge3a-Ch\).

Assign every point a proxy in \(A\) minimizing \(R_{ij}\) over \(j\in A\), keeping points of \(A\) themselves fixed. A spatially close point of \(A\) gives \(R_{ij}\le Ch\), so every proxy is within \(Ch\). On \(A\) join pairs with \(R_{ij}\le2a\). Their \(R_{ij}\) agree with actual distances within \(Ch\). Compute minimal total \(R\)-length using at most \(K=1+\lceil 2\,\mathrm{diam}_{\rm upper}/a\rceil\) edges, using a class upper bound for the spatial diameter. This bounded number prevents accumulation of errors on arbitrary short edges. Each pair is joined within this bound by splitting a spatial minimizer into pieces of length at most \(a\) and approximating division points by the projected net \(A\). Thus the reported distance is within \(Ch\) in both directions by the triangle inequality. Extend the results to the whole sample by proxies.

The same proof works for every passing model of §6. In particular the two projected spatial manifolds of any passing ultrastatic models are within \(Ch\) of each other by the sample correspondence and net property. The finite array need not obey the metric axioms exactly. A genuine metric approximation on \(A\) can be obtained by adding a fixed upper error bound \(C'h\) to each retained edge and taking ordinary shortest paths. Every edge then dominates its true distance, and the same bounded-chain construction gives the upper bound.

## 9. A global smooth comparison, including the boundary

We strengthen the correspondence conclusion. Assume the uniform geometry bounds of §1 in product coordinate boxes of fixed size containing background balls of a fixed radius about their centers. For the spatial metric \(g_0\) also use a uniform positive lower injectivity radius. These assumptions hold, for instance, for the enlarged torus class of §7. All metrics are smooth. The estimates below use bounds only through order three. Use primes for a second model, with \(d'_E\) its positive background distance.

**Smooth comparison theorem.** Suppose \(\mathcal R\) is a correspondence of the two closed slabs such that
\[
 \left|\tau(x,y)^2-\tau'(x',y')^2\right|\le e
   \qquad ((x,x'),(y,y')\in\mathcal R).                             \tag{17}
\]
For sufficiently small \(e>0\) there is a smooth diffeomorphism
\[
 \Phi(t,z)=((T'/T)t,\phi(t,z)),\qquad
 \sup_{(x,x')\in\mathcal R}d'_E(\Phi(x),x')\le Ce,\qquad
 \|\Phi^* g'-g\|_{C^0(g^+)}\le C e^{2/3}.                          \tag{18}
\]
In particular it preserves the boundary components and maps the chosen time axis into the future timelike cone. We do not claim exact preservation of null directions by an approximate isometry. Applying (18) to §6 gives \(O(h)\) point matching and \(O(h^{2/3})\) tensor error for every pair of passing geometries. In combination with §7 it gives a reconstruction in smooth coordinates up to diffeomorphism, including changes of the metric with time.

### 9.1. Local coordinates from chains

First,
\[
                 |T'-T|+|t_{x'}-t_x|\le Ce                        \tag{19}
\]
on the correspondence. Take the maxima of the squared functions over both variables, over the first variable and over the second variable. These give \(T^2,t_x^2,(T-t_x)^2\) respectively. Use \(2Tt_x=T^2+t_x^2-(T-t_x)^2\). The estimate is linear in \(e\) even at the initial surface.

Two matched pairs with \(d_E(x,y)\le u\) have \(d'_E(x',y')\le C u\), for any sufficiently small fixed \(u>0\) and \(e\le c u^2\). Indeed take a point vertically above or below \(x\), toward the more distant end of the slab, at time difference \(C_0 u\). Its two separations to \(x,y\), with the appropriate orientation, are both at least \(u\) by the speed allowance. Its match is thus causally connected to both images with time differences \(O(u)\) by (19). Use the speed bound in the second slab. The same observation holds in reverse.

We record the uniform smoothness estimates used below. In the extended small normal neighborhoods the signed squared interval
\[
          \sigma(x,y)=-g_x(\exp_x^{-1}y,\exp_x^{-1}y)
\]
is smooth and agrees with squared time separation with the correct order on nearby timelike pairs. All causal paths of sufficiently small time span stay in such neighborhoods by the speed bound. The exponential map and its inverse in the velocity variable have bounded derivatives through order two in both arguments, by the geodesic equation with \(C^2\) Christoffel symbols on a fixed small box and the inverse function theorem. The first variation formulas, including
\[
 d_x\sigma(x,y)=2g_x(\exp_x^{-1}y,\cdot),\qquad
      g_x^{-1}[d_x\sigma,d_x\sigma]=-4\sigma(x,y),                  \tag{20}
\]
therefore give uniform bounds on \(\sigma\) through order three. In normal-frame coordinates based at a point \(p\) and at radius \(Cr\), for \(v,w=O(r)\) one has
\[
    \sigma(\exp_p v,\exp_p w)=-\eta(v-w,v-w)+O(r^3),               \tag{21}
\]
where \(\eta\) is the Minkowski form. This follows by expansion in the original smooth charts, since \(\exp_p v=p+v+O(r^2)\) in coordinate components and the analogous inverse expansion holds. All frames here have time vector \(\partial_t\).

Choose ten fixed vectors \(a_j\) in Minkowski space in a strictly future timelike chain starting at zero, such that the ten matrices \(a_j a_j^{\mathsf T}\) are a basis of the symmetric matrices and the first four vectors are independent. Such chains exist. Future timelikeness of every successive difference is a nonempty open condition. Each determinant condition excludes the zeros of a nonzero polynomial, as witnessed separately by the coordinate vectors and their pairwise sums. Fix one chain once and for all.

For a center \(p\) and \((p,p')\in\mathcal R\), take
\[
          y_j=\exp_p(\pm r a_j)
\]
in an orthonormal frame, choosing the common sign toward the more distant time boundary. Take \(r>0\) sufficiently small but **fixed**, depending only on the class and the chain. All these events and \(p\) form a timelike chain inside the closed slab. The squared separations between distinct chain members are bounded below by \(c r^2\) by (21) and the strict timelike margins. Choose any matched \(y'_j\). The image chain is again timelike and all its points are within \(Cr\) of \(p'\) by (19) and the speed bound. Write \(v'_j=\exp_{p'}^{-1} y'_j\). The Minkowski Gram matrix of the first four \(v'_j/r\) differs from that of the first four \(a_j\) by \(O(r+e/r^2)\), by subtracting (21) for every pair from the two individual squared intervals and using (17). Its determinant is bounded away from zero, and the normalized vectors have bounded Euclidean lengths. Thus they form a uniformly conditioned basis. In particular no genericity assumption on the image choices is necessary.

The four functions \(\sigma(\cdot,y_j)\), \(1\le j\le4\), give a local coordinate map \(U\) near \(p\), and the corresponding four primed functions give \(U'\) near \(p'\). By (20) both derivatives are invertible with inverse norm at most \(C/r\) at the centers. Uniform \(C^3\) bounds supply fixed neighborhoods with bounded inverse derivatives through order three and a uniform lower Lipschitz bound on each coordinate map there. For example take a ball where the derivative differs from the central derivative by less than half the smallest singular value. The image contains a ball of fixed positive radius around the central value by contraction. All constants can now depend on the fixed \(r\). The charts extend beyond either boundary when required. Reduce the neighborhoods so all ten interval functions have their required timelike orientations inside the slabs.

On a smaller fixed neighborhood of \(p\), \(f=(U')^{-1}U\) is defined since the two central values differ by \(O(e)\). For every \(x\) there and \((x,x')\in\mathcal R\), the nearby-pair observation following (19) puts \(x'\) inside the target chart after reducing the source radius once more. Thus (17) and the inverse Lipschitz estimate give \(d'_E(f(x),x')\le Ce\), using the extended distance if needed. Retain the spatial part of \(f\) and replace its time coordinate by \((T'/T)t\), calling the result \(f_p\). This replacement is \(O(e)\) by (19). The maps \(f_p\) are smooth up to the boundary with uniform \(C^3\) bounds, map into the correct time slab and follow every local assignment in \(\mathcal R\) to \(Ce\).

### 9.2. Recovering the metric

For each of the ten anchors the functions
\[
       u_j(x)=\sigma(x,y_j),\qquad
       v_j(x)=\sigma'(f_p(x),y'_j)
\]
differ uniformly by \(O(e)\) by (17) and the matching just proved. On a slightly smaller fixed neighborhood they therefore satisfy
\[
                      |du_j-dv_j|\le C e^{2/3}.                     \tag{22}
\]
Indeed take the three-point one-sided derivative formula of step \(e^{1/3}\), with error at most \(C(e/e^{1/3}+e^{2/3})\) by the third derivative bound. At either end use the inward direction in time. No extrapolation of noisy functions outside the slab is needed.

The first four \(du_j\) are a uniformly conditioned coframe. Thus (22) and the corresponding primed coframe imply that \(Df_p\) has uniformly bounded inverse. Put \(k_p=f_p^*g'\). Formula (20) in the target gives \(k_p^{-1}[dv_j,dv_j]=-4v_j\). Consequently
\[
              |(k_p^{-1}-g^{-1})[du_j,du_j]|\le C e^{2/3}.
\]
At \(p\) the ten tensors \(du_j\otimes du_j\) span the symmetric covariant tensors by construction and (20). On a further fixed neighborhood this is still a uniformly conditioned basis. Inverting this ten-dimensional linear system and using the metric bounds proves
\[
                      |f_p^*g'-g|\le C e^{2/3}.                    \tag{23}
\]
This reconstruction of a tensor from first derivatives avoids division by the square of a shrinking interpoint distance.

### 9.3. Joining the local maps

Take a cover with a uniformly bounded number of centers and a smooth nonnegative partition of unity \(\chi_i\), with bounded first derivatives and supports inside smaller neighborhoods of the maps \(f_i=f_{p_i}\). There is a fixed positive margin for further local comparisons around each support. This follows by packing small product balls, taking smooth coordinate cutoffs equal to one on a smaller covering and normalizing the sum. All overlapping maps follow the same matching to \(Ce\). Their spatial parts \(z_i(x)\) thus differ by \(O(e)\) in a common target chart and have derivative differences \(O(e^{2/3})\) by the same three-point argument as (22). For this argument one can restrict to a fixed small box around the point of overlap, since all maps have bounded first derivatives and the atlas has a uniform radius. Coordinate transitions have uniform \(C^3\) bounds. For instance spatial charts are related by an isometry of the expressions of \(g'_0\). Uniform bounds on the first derivatives follow by ellipticity, and the transformation law of Christoffel symbols and its derivative bound the next two derivatives.

Use the common time coordinate and take the spatial weighted center \(z\) solving
\[
              \sum_i\chi_i(x)\exp_z^{-1}z_i(x)=0                   \tag{24}
\]
for the positive spatial metric \(g'_0\), within \(O(e)\) of the active points. In a common target chart the left side is \(\sum_i\chi_i z_i-z+O(e^2)\), its derivative in \(z\) is \(-I+O(e)\), and each derivative of the individual logarithm in its endpoint is \(I+O(e)\). These are the smooth diagonal Taylor estimates for the spatial exponential inverse. The map adding the left side to \(z\) is a contraction on a ball of radius \(C e\) about any one active point, taking the ball into itself for large fixed \(C\). The near solution is unique, independent of chart, and smooth by implicit differentiation. At a support boundary inactive terms can be set to zero outside their defining charts since the supports have a fixed margin. Differentiating (24), the terms with differentiated weights cost \(O(e)\), and the derivative of the center differs from any active \(Dz_i\) by \(O(e^{2/3})\). The same comparisons hold with a fixed local map defined on a slightly larger neighborhood even if its weight is zero there.

This defines a smooth map \(\Phi\) satisfying both estimates (18) by (23) and the map and derivative comparisons. It has a uniformly invertible differential and is injective on neighborhoods of uniform size. For the latter assertion compare in common coordinates with one fixed \(f_i\) near each point. Its derivative varies by at most \(C\) times the radius by the \(C^3\) bounds, while the derivative of \(\Phi\) differs from it by \(O(e^{2/3})\). On a small convex coordinate box, truncated by a time boundary if necessary, integration along line segments gives a uniform lower Lipschitz bound. The map is relatively open also at the boundaries because the time change is positive linear. If \(\Phi(x)=\Phi(y)\), matched points \(x',y'\) have \(d'_E(x',y')\le Ce\). The reverse nearby-pair observation after (19), used at a fixed scale sufficiently smaller than the local injectivity radius, forces \(x,y\) into one injectivity neighborhood. Thus \(x=y\). Compactness and connectedness give surjectivity. This proves (18).

### 9.4. Measuring the full curvature tensor

Under the same assumptions the **same** comparison map satisfies
\[
       \|\Phi^*\mathrm{Riem}(g')-\mathrm{Riem}(g)\|_{C^0(g^+)}
                       \le C e^{1/4},                               \tag{25}
\]
where we use the all-lowered tensor. Thus the selector of §7 also gives a smooth output whose curvature, including the Weyl tensor, is recovered to \(O(h^{1/4})\) on the whole slab under the matching. Curvature uses the smooth output model and its derivatives. One need not differentiate an interpolant of the discrete array.

We begin on a smaller fixed chart of §9.2 with \(k=f_p^*g'\) and write \(w_j=v_j-u_j\), so \(|w_j|\le Ce\). Both \(g,k\) have uniformly bounded coefficients through order two and uniformly bounded inverses. The interpolation applied to (23) using a one-sided two-point formula of step \(e^{1/3}\) gives
\[
                 |D(k-g)|\le C e^{1/3}.
\]
To estimate second derivatives retain the underlying first-order structure. Equations (20) and their pullbacks give the exact identities
\[
 (k^{-1}-g^{-1})[du_j,du_j]
             =-4w_j-k^{-1}[du_j+dv_j,dw_j] .
\]
Invert the system using the ten source covectors as in §9.2 and use \(k-g=-k(k^{-1}-g^{-1})g\). For each component this yields
\[
             (k-g)_{ab}=\sum_j A^j_{ab}w_j+
                       \sum_{j,m} B^{jm}_{ab}\partial_m w_j,       \tag{26}
\]
where all coefficients are bounded together with their first derivatives. This follows from uniform invertibility, (20), and the uniform \(C^3\) bounds on the charts and functions. No derivative estimate of order four on either spacetime is used.

In the chosen coordinates the all-lowered curvature equals a **constant** linear combination of second derivatives of the metric plus a smooth expression in the metric, its inverse and first derivatives. This follows by lowering the upper index in the differentiated Christoffel symbols. The difference of the latter, lower-order expressions for \(k\) and \(g\) costs \(O(e^{1/3})\). For the leading part average against a nonnegative smooth kernel of coordinate integral one, supported in the interior of the slab within \(C r\) of the test point, with \(L^1\) norms of derivatives of orders \(i=1,2,3\) at most \(C_i r^{-i}\). A fixed rescaled smooth bump suffices, translated inward by \(2r\) in time near either boundary. Integrate twice by parts to put the two derivatives of \((k-g)_{ab}\) on the kernel. Insert (26) and integrate the \(\partial_m w_j\) term once by parts, differentiating either its coefficient or the twice differentiated kernel. This bounds the averaged leading difference by \(C e(r^{-2}+r^{-3})\).

The true coordinate components of both curvature tensors are uniformly Lipschitz. For \(k\) use
\(\mathrm{Riem}(k)=f_p^*\mathrm{Riem}(g')\), the target metric bounds through order three and the local map bounds through order two. In particular no bound on the third derivatives of \(k\) is needed. The difference between the pointwise and the averaged comparison costs \(Cr\). Taking \(r=e^{1/4}\) proves the local assertion. Finally \(\Phi\) and any active \(f_p\) have point and derivative discrepancies at most \(Ce\) and \(Ce^{2/3}\) respectively. The same target tensor pullback argument transfers the pointwise estimate to \(\Phi\), proving (25). Algebraic contraction gives the corresponding statements for Ricci, scalar and Weyl curvature.

## 10. A finite check on a curved product

We give a test of the implementation and explicit constants for its one-sided confidence statement. It also illustrates a limitation of the conservative lower weights at finite density.

### 10.1. Constants for the test space

Take the ultrastatic slab of duration one with space \(S^2_R\times S^1\), sphere radius \(R=3/4\), circle circumference \(2.1\), and product metric. Its spatial Ricci eigenvalues are \(R^{-2},R^{-2},0\), giving nonzero Weyl curvature in the four-metric. Spatial injectivity radius exceeds one. Use \(b_0=1,\ c_A=0.37,\ C_V=1.2\), clipping the upper estimate \(b^+\) at the known duration. We verify these choices.

For \(0<b\le1\) put \(\lambda_b=\sin(b/R)/(b/R)\). In spatial normal coordinates on the ball of radius \(b\), the metric has Euclidean eigenvalues \(1,1,\lambda_a^2\) where \(a\) is the length of the spherical component. The radial direction has eigenvalue one. The volume density lies between \(\lambda_b\) and one. If \(B(v)\) denotes the volume of a spatial ball of radius \(v\), homogeneity and nesting give, for a comparable pair,
\[
  2\mu(A)\ge\int_{t_x}^{t_y} (B(v)+B(1-v))\,dv
               \ge \frac{\pi\lambda_1}{3} b.
\]
Indeed \(B(v)\ge (4\pi/3)\lambda_1 v^3\) for \(v\le1\), and \(v^3+(1-v)^3\ge1/4\).

Use spatial normal coordinates at the first endpoint. Let \(D\) be the vector for the second endpoint and \(Y\) the vector for a point in a spatial slice of the diamond, with lengths \(d,r\) and mutual angle \(\theta\). Here \(s^2=b^2-d^2\). Any minimizing spatial leg from \(Y\) to \(D\) stays inside the radius-\(b\) ball because its length plus \(r\) is at most \(b\). Its squared length is at least
\[
 (1-\lambda_b^2)(r-d)^2+\lambda_b^2 |Y-D|^2
           =(r-d)^2+2\lambda_b^2 rd(1-\cos\theta).
\]
In fact the metric energy dominates \(\lambda_b^2\) times Euclidean energy plus \(1-\lambda_b^2\) times radial energy. Use a constant-speed parametrization on the unit interval and Cauchy–Schwarz. Conversely a straight coordinate segment has metric length at most its Euclidean length.

At fixed \(r\) and slice time, Euclidean angular measure in three dimensions is uniform in \(\cos\theta\). Hence the proportion allowed by the second leg is at most \(\lambda_b^{-2}\) times the flat proportion and at least that proportion. This includes empty or full caps by clipping and holds directly when \(rd=0\). Integrate against \(r^2 dr\), solid angle and time, using the density bounds, to obtain
\[
 \lambda_b \kappa s^4\le\mu(I)\le \lambda_b^{-2}\kappa s^4 .
\]
Now \(\lambda_1>0.72\) by the alternating sine series,
\(1-\lambda_b^2\le b^2/(3R^2)\),
\(1/(3R^2\lambda_1^2)<1.2\), and \(\pi\lambda_1/6>0.37\).
These suffice for all the weights used here.

### 10.2. The check and its limitations

The accompanying Python program first compares packed order rows and a path dynamic program against separate Boolean counting and max-plus Floyd–Warshall on 27 randomly generated, relabelled finite orders. Across 10,884 comparable pairs and three edge thresholds, the largest absolute difference was \(4.5\times10^{-16}\) or less.

The second check uses one Poisson realization with seed 5931, \(\rho=450\), \(\rho h^4=25\). The bound in §3 gives an upper probability of \(4(\rho\,4\pi R^2\cdot2.1)^2e^{-25}<0.00248\) for **any overestimate**, with exact arithmetic. This bound uses the count test alone. It supplies no two-sided accuracy guarantee at this density. True time separations are computed from spherical and circle distances solely for the comparison.

| True time | Comparable pairs | Positive estimates | Mean estimate |
|---|---:|---:|---:|
| 0.0 to 0.2 | 107,250 | 0 | 0 |
| 0.2 to 0.4 | 219,233 | 0 | 0 |
| 0.4 to 0.6 | 184,681 | 0 | 0 |
| 0.6 to 0.8 | 83,236 | 2,735 | 0.005219 |
| 0.8 to 1.0 | 10,552 | 7,988 | 0.192046 |

In this draw 6,807 points gave 604,952 comparable pairs. None was overestimated to numerical precision. Only 10,723 received a positive weight, no path improved a direct weight and the largest deficit was 0.906592. In particular the short pairs reveal the price of requiring simultaneous lower confidence at modest density. These numerical checks do not validate the asymptotic error rate, and they do not implement the exhaustive model search of §7.

## References

1. Jacob Damböck, *Finite-density reconstruction of time separation on curved four-dimensional conformal diamonds*, Physics Commons issue 375, manuscript identified in the issue at commit adafe5cc831ef47037e85308c44b45272b0d0076.
2. Jacob Hollenbeck, Physics Commons issue 706, *Corrected Weyl-squared coefficients and a calibrated Poisson-count observable*, and its review in issue 2702. Only the count methodology is relevant here.
3. Nathan Madsen, *On the Uniqueness of Embeddings of Causal Sets*, arXiv:2607.05840v1, especially Corollary 5.6.
4. Nathan Madsen, *Reconstruction of the Riemann tensor from causal order and element counts*, arXiv:2610.36695v1, especially Theorem 2.16.
5. Mathias Braun, *Spacetime reconstruction by order and number*, arXiv:2507.01907v1 (2025), especially Theorem 1.4 and Lemma 2.10.
