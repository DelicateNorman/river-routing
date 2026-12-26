# Can a square drainage basin beat 0.63?

**Critical energy, a cost of monotone drainage, and a modified Peano construction**

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)  
Equal contributions / 26 December 2026 / Newly posed problem

## 1. The problem and the results

On $\{0,\ldots,N-1\}^2$, each site receives one unit of rain. Every site except the southwest outlet $(0,0)$ routes everything it receives to **one** horizontal or vertical nearest neighbor. All paths must reach the outlet. For each directed edge $e$ used, let $A_e$ be the number of sites draining through it, including the site from which it departs. Put
$$
 E(T)=\sum_e\sqrt{A_e},\qquad e_N=N^{-2}\min_T E(T).
$$
There is no edge out of the outlet. The model is a specialization of optimal channel networks [1,2]: a drop proportional to discharge to power $-1/2$ gives energy proportional to the square root of discharge. We take the tree model as given, without prescribing a separate topographic field.

**Question.** With natural logarithms, is
$$
                        c=\lim_{N\to\infty}\frac{e_N}{\ln N}<0.63\ ?
$$
We pose this numerical threshold, not the general network model. A single finite square can certify yes (Section 2); no would require a lower bound for all trees.

**Results for review.** Write $d_N$ for the same minimum per site restricted to west and south steps, with limiting coefficient $d$. We prove existence and
$$
 \tfrac12\le c<0.632030,\qquad
 1/\sqrt 2\le d\le\frac{2+\sqrt2}{4\ln 2}.
$$
Thus requiring shortest paths strictly increases the leading cost. Our upper construction improves on the charge of a direct Peano refinement in the same physical units, between 0.63519 and 0.63520. Both minima per site differ from their leading logarithms by bounded amounts.

There is also a continuous tradeoff. Let $B(T)$ be the sum of $A_e$ over north and east steps: it counts steps away from the outlet, once per unit of water. For $0\le\alpha\le1$ impose $B(T)\le N^{2+\alpha}$. The minimum of $E/(N^2\ln N)$ then converges to
$$
                       \alpha c+(1-\alpha)d.
$$
These are claims for the stated lattice and the global minimum. A local energy minimum or a grid with diagonal bonds can behave differently.

\newpage

## 2. From flows to trees and finite witnesses

**Routing lemma.** We may first lay out separate paths for the different units of rain, even if paths cross, split again or revisit sites. With $f_e$ the resulting nonnegative flow on each directed edge, the relaxed cost is $\sum\sqrt{f_e}$, and the count of steps away is linear in $f$. There exists a distribution of drainage trees for which both costs in expectation are no larger than the respective relaxed costs.

First remove directed cycles by subtracting the minimum flow around each cycle. This preserves divergence and only decreases the two costs. In the resulting acyclic graph the outlet has no outgoing flow: any positive outgoing path would have to end at another sink, impossible since every other vertex has net supply one. At each non-outlet site independently pick one outgoing edge with probability proportional to its flow. This gives trees, since all paths end at the only sink. In topological order the expected incoming volume plus local supply equals the prescribed outgoing total. The choice at the vertex is independent of this volume, so each edge carries its prescribed flow in expectation. Concavity and linearity prove the assertion. If the original routes use only west and south steps this remains true. In all applications we may estimate the cost of superposed route systems separately by subadditivity of the square root.

**Products and restriction.** For either $h=e$ or $h=d$,
$$
 h_{mn}\le h_m+h_n,\qquad n^2 h_n\le M^2 h_M\quad(n\le M). \tag{1}
$$
For the product, drain each side-$n$ square of a side-$mn$ grid to its own southwest corner. Route those corner loads by a side-$m$ tree with edge lengths multiplied by $n$ and masses by $n^2$. Its cost is multiplied by $n^2$. The routing lemma gives (1) after normalization. For restriction delete the extra sources and project paths by clamping both coordinates to the smaller range. This may contract edges; merged edges do not cost more. Apply the lemma again.

**Limit.** In both cases the limit of $h_N/\ln N$ equals $\inf_{m\ge2} h_m/\ln m$. For fixed $m$ and integer $p\ge2$, take $k=\lfloor\log_m(N/p)\rfloor$, $t=\lceil N/m^k\rceil$. For $N\ge p$, $p\le t\le mp$ and $N\le tm^k\le(1+1/p)N$. Apply (1) to get
$$
 h_N\le(1+1/p)^2(k h_m+h_t).
$$
First take the upper limit, after division by $\ln N$, then send $p$ to infinity. This proves the claim. The monotone tree on a side-two grid with loads $1,1,2$ gives the upper bound for $d$. A finite grid attaining a strict ratio below 0.63 suffices for $c<0.63$, and such a grid must exist if that inequality is true.

\newpage

## 3. Lower bounds from the main channels

Fix a threshold $t\ge1$. Edges with $A_e\ge t$ form a connected tree containing the outlet when the outlet is included even in the empty case. This follows because the flow increases downstream. Let $L$ be their number, and let $s(v)$ count the path steps before first hitting this main tree, zero on the tree. Then
$$
 F(t)=\sum_e\min(A_e,t)=tL+\sum_v s(v). \tag{2}
$$
Every subthreshold edge carries exactly the sources still on their approach to the tree.

For each integer $j\ge0$ sites with $s(v)\le j$ lie in the union of radius-$j$ lattice diamonds about the tree vertices. Build this union from the root, adding a vertex through its parent. The initial diamond has $1+2j(j+1)$ points. Each new diamond contributes at most $2j+1$, by translating one step and counting the rows. For monotone drainage only northeast triangles are needed: offsets $x,y\ge0$, $x+y\le j$. The initial size is $(j+1)(j+2)/2$ and the increment at most $j+1$. Counting on the whole lattice only enlarges these bounds.

Sum the lower bounds for $\#\{s>j\}$ over $0\le j<R$. From (2) one gets
$$
 F(t)\ \ge\ RN^2-O(R^3)+(t-C_R)L,
 \qquad
 C_R=\begin{cases}
 R^2 &\text{unrestricted},\\
 R(R+1)/2 &\text{monotone}.
 \end{cases}
$$
Use the largest nonnegative integer $R$ with $C_R\le t$, equal to $\beta\sqrt t+O(1)$ with $\beta=1$ or $\sqrt2$, respectively. The implicit constants here are absolute. In particular
$$
 F(t)\ge\beta N^2\sqrt t-O(N^2+t^{3/2}).
$$
Use the elementary identity
$$
 \sqrt a=\tfrac14\int_0^\infty \min(a,t)t^{-3/2}\,dt .
$$
Discard the nonnegative contributions outside $1\le t\le N^2$. Integration gives $E\ge(\beta/2)N^2\ln N-O(N^2)$. This proves the two lower bounds. No independence or scale law for the basin areas was assumed.

\newpage

## 4. Sampling one scale

The next estimate gives both finite-size accuracy and a lower bound with a detour budget. Fix integers $m\ge2$, $1\le R\le N/m$. Divide as much of the square as possible into disjoint full blocks of side $mR$ from the origin. Let
$$
 \eta_R=(mR\lfloor N/(mR)\rfloor/N)^2,\quad
 K_R(A)=\min\{\sqrt A,A/R,mR\},\quad
 S_R=N^{-2}\sum_e K_R(A_e).
$$
For any drainage tree we have
$$
 \eta_R(e_m-6)\le S_R,\qquad
 \eta_R(d_m-6)\le S_R+\frac{2m B(T)}{N^2 R}. \tag{3}
$$
If the original tree is monotone the last term vanishes.

In each block group sites into $m^2$ cells of side $R$. Choose a uniformly random site in each cell, independently of two random shifts, one per axis, uniform on $\{0,\ldots,R-1\}$. In block coordinates project a fine coordinate $x$ to
$$
 \min\{m-1,\max\{0,\lfloor (x-U)/R\rfloor\}\},
$$
where $U$ is the common shift for that axis in that block. Use the same projection for the sampled paths in the block. Each fine step becomes at most one coarse step in the original direction, with probability at most $1/R$ of surviving. The sampled point of a cell projects to its index or one below in each coordinate. Connect the corresponding coarse source to this projected start in at most two west or south steps.

Follow the fine path to its first exit from the block or to the outlet. Include the exit step for the projection. A west or south exit projects to the corresponding low side. An east or north exit projects to a high side. If the fine path ends at the outlet that projects to the local root. Finish from any side around the perimeter. The connection costs total at most $2m^2$ per block. Perimeter routes use at most $4(m-1)$ directed edges if routed consistently, for example sending the top row west and the right side south, then the other sides to the root. No edge need carry more than $m^2$ units. Hence the two overheads together cost at most $6m^2$.

For monotone coarse routes, send all sources of the top row and right column directly around the perimeter. For each other sample, if the projected fine path has even one east or north step, discard it and replace the whole route by a shortest monotone path of length at most $2m$. Any high-side exit from these interior cells would force such a step since the starting index is at most $m-2$ on either axis.

\newpage

## 5. Averaging the scales

To finish (3), count usage of each fine edge up to first exit, before any samples with wrong-way steps are discarded. The number $Z_e$ of sampled users is at most $m^2$, with expectation at most $A_e/R^2$ since each site has chance $1/R^2$ to be sampled. An edge can belong to at most one block's paths, determined by its tail. The shift is independent of $Z_e$, and $\sqrt{Z_e}\le Z_e$ since the count is integral. Thus the expected projected cost of that edge is at most
$$
 R^{-1}\min\{\sqrt{A_e}/R,A_e/R^2,m\}=K_R(A_e)/R^2 .
$$
When edges merge, subadditivity gives the same upper estimate after summation. The expected count of discarded samples is at most the expected number of their projected wrong-way steps, bounded in all blocks together by $B(T)/R^3$ using the same sampling and shift probabilities. Apply the routing lemma to the resulting coarse paths block by block and multiply by $R^2/N^2$ to get (3).

**Scale accounting.** For $x=\sqrt A>0$,
$$
 \sum_{R\ge1}\frac{K_R(A)}{R\sqrt A}
 =\sum_{R\ge1}\min\{1/R,x/R^2,m/x\}
 \le\int_0^\infty\min\{1/u,x/u^2,m/x\}\,du=\ln m+2.
 \tag{4}
$$
The integrand is nonincreasing; the breaks are $x/m,x$. Thus $\sum S_R/R\le(\ln m+2)E(T)/N^2$. Also
$$
 \sum_{1\le R\le N/m}\eta_R/R=\ln N+O_m(1)
$$
for fixed $m$, since $1-\eta_R\le2mR/N$. For the unrestricted or monotone optimum, respectively use the first or second bound of (3), with no error term in the latter case. Divide by $\ln N$ and send $N$ to infinity. This gives, for $h=e$ or $d$ and corresponding coefficient $z=c$ or $d$,
$$
       z\ln m\ \le h_m \le z(\ln m+2)+6, \quad m\ge2. \tag{5}
$$
The left inequality is Section 2. In particular the bounded remainder claim is uniform in the side length. Neither (4) nor (5) assumes convergence of the area distribution of optimal trees.

\newpage

## 6. Counting detours

Each path from $(i,j)$ has length $i+j+2b$, where $b$ counts its east or north steps. Thus $2B(T)/N^2$ is the excess mean length above $N-1$. Fix $0\le\alpha\le1$ and allow $B(T)\le N^{2+\alpha}$.

**Lower bound.** Sum (3) with weights $1/R$, using the unrestricted estimate through $R\le N^\alpha$ and the monotone estimate above this cutoff, always keeping $R\le N/m$. The last term costs at most
$$
                 2m N^\alpha\sum_{R>N^\alpha} R^{-2}=O(m).
$$
The two sums of $\eta_R/R$ have respective leading coefficients $\alpha$ and $1-\alpha$ in units of $\ln N$, also when either is zero. Use (4), divide by $\ln N$ and take the lower limit with $m$ fixed. It is at least
$$
     \frac{\alpha(e_m-6)+(1-\alpha)(d_m-6)}{\ln m+2}.
$$
Now send $m$ to infinity.

**Matching construction.** For $\alpha=0$ a monotone tree suffices. Otherwise take $l=\lfloor N^\alpha/(\ln N)^3\rfloor$ and $t=\lceil N/l\rceil$ for sufficiently large $N$. Use the product construction of Section 2 on side $tl$, draining each side-$l$ square by an unrestricted optimum, and the array of corners by a monotone optimum. Delete extra sources and clamp paths to side $N$. Expected cost per site after passage to a tree is at most
$$
                  (tl/N)^2(e_l+d_t).
$$
For the backstep count, the macro paths never contribute. Inside one small square $A_e\le l^2$, so $\sum A_e\le l\sum\sqrt{A_e}=l^3 e_l$. Clamping does not increase the backstep count. Hence expected backsteps per site are at most $(tl/N)^2 l e_l=O(N^\alpha/(\ln N)^2)$ by (5).

By Markov's inequality the probability that the tree violates the budget is $o(1)$. Conditioning on meeting it increases the expected-cost upper bound by a factor at most $1+o(1)$. Some admissible tree achieves this bound. Since $tl/N\to1$, $\ln l/\ln N\to\alpha$ and $\ln t/\ln N\to1-\alpha$, the upper limit is at most $\alpha c+(1-\alpha)d$. This proves the tradeoff, with no supposition that one outcome of randomized rounding simultaneously beats both unconditional means.

\newpage

## 7. A construction in physical diamonds

We next bound $c$. For integer physical coordinates $(x,y)$ put $u=x+y,\ v=x-y$. A square of side $L$ in $u,v$ is a diamond in the physical lattice. An arrow from one corner to the opposite corner is a **horizontal or vertical** segment of length $L$ in the physical frame. Use half-open squares for assigning rainfall, closed squares for routes. With even side $L$ and even corner coordinates in $u,v$, the square contains $M=L^2/2$ physical sites: take $u,v$ of equal parity.

An arrow denotes a routing task, not a permanent edge. Given external load $qM$ arriving at the tail, transport it and all the local rain to the head. The head can also be any chosen corner when $q=0$. For $L=2$ route the external load straight along the arrow and collect local rain separately. The latter costs at most two steps per unit, since any site in the diamond has physical Manhattan distance at most $L$ to the head.

**Subdivision.** For dyadic $L>2$ cut the square into smaller aligned dyadic squares. Give each an arrow. The head of the big square is the sink. A child's output is its external input plus its own rainfall. Collect all outputs at each vertex and assign the full sum to one chosen outgoing child, with zero input to other outgoing children. An external supply to the parent also enters at its tail. We use acyclic diagrams with no other sinks. Solve in topological order for the loads. Recursion then gives definite routes. The rotated or reflected versions needed to fit any parent preserve lengths and cell sizes. Shared vertices can carry distinct routes: the routing lemma is applied only after the construction.

**Normalization.** Charge only the straight external paths at the final level for now. On dividing a terminal cost $L\sqrt{qM}$ by $\sqrt2 M$, it is $\sqrt q$. A nonterminal cost in the same units is the area-weighted average of its children's charges, since the parent routes are composed of the child routes. This accounting can overestimate the cost when routes coincide.

For the ordinary split of a square into four, send three arrows from parent corners to the center and one from the center to the parent head. The normalized external loads in the four children are
$$
                      4q,\quad 0,\quad 0,\quad 4q+3. \tag{6}
$$
This is the cross-shaped Peano refinement of [1, Section 3] drawn in physical coordinates. We price it here for the four-neighbor model. The factor $\sqrt2$ above, and the eventual conversion from depth to natural logs, are both needed.

\newpage

## 8. Pricing an arbitrary empty-cell pattern

Let $\epsilon_j$ be independent fair bits and
$$
 X=\sum_{j=1}^\infty 3\epsilon_j4^{-j},\qquad
 G(q)=\mathbb E\sqrt{q+X},\qquad b=G(0)/2.
$$
By the first digit, $G(4q)+G(4q+3)=4G(q)$. Hence the mean of $G$ after (6) is $G(q)+b$. Also $0\le G(q)-\sqrt q\le1$. A depth-$h$ ordinary refinement from input zero thus has normalized terminal charge $hb+O(1)$. This benchmarks the accounting of this construction, not a lower bound on any class of optimized trees.

**Adaptive rule.** When $q>0$ use (6). When $q=0$ allow a fixed pattern of the kind in Section 7 with child side ratios $2^{-k_i}$, $k_i\ge1$. Let $w_i=4^{-k_i}$, and let $q_i$ be the computed child inputs measured in units of their own rainfall. Put
$$
 K=\sum_i w_i k_i,\quad p=\sum_{i:q_i>0}w_i,\quad A=\sum_i w_iG(q_i),
 \qquad
 \delta=\frac{K b-A+G(0)}{K+2p}.
$$
If $\delta<0$ revert to the ordinary pattern and use $\delta=0$. For the chosen pattern define
$$
                  V(q)=G(q)+2\delta\,{\bf1}_{q>0}.
$$
For $q>0$ the ordinary split has two positive-input children, hence the mean of $V$ increases by $b-\delta$. For $q=0$ with the chosen empty pattern the increase is $A+2p\delta-G(0)=K(b-\delta)$. Thus for either rule the increase per unit of **mean depth** is $b-\delta$.

Refine until side two. If the empty pattern would overrun the remaining depth, use ordinary splits for the rest of that branch. A random area point samples children with probabilities $w_i$. Along its path all depth increments sum to $h=\log_2(L/2)$. Summing the conditional mean identities through this finite tree gives mean terminal $V$ equal to $V(0)+(b-\delta)h+O(1)$. The fallback affects only the last bounded number of levels and each step has bounded discrepancy. Replacing $V$ by $\sqrt q$ also costs a bounded amount. Restoring the local collection costs, each diamond therefore costs per physical site at most
$$
                         \sqrt2 (b-\delta)h+O(1).
$$

\newpage

## 9. Boundary transfer and an explicit improvement

Tile the plane by the half-open diamonds of side parameter $L=2^{h+1}$. Cover the side-$N$ square with all tiles meeting it, taking $N=mL$ for a fixed integer $m$. The total number of sites assigned to these tiles is at most $(N+2L)^2$ since they lie inside the square expanded by $L$ on each side. The number of tiles is $O(m^2)$. Join each tile head to the outlet by a Manhattan path of length $O(N+L)$ carrying at most $L^2/2$. The total added cost is $O_m(N^2)$. Delete external sources, clamp both coordinates to the basin and apply Section 2. After division by $N^2\ln N$, first let $h$ tend to infinity, then $m$ tend to infinity. The coverage factor tends to one, so
$$
                         c\le \frac{\sqrt2}{\ln2}(b-\delta). \tag{7}
$$

**The pattern.** Use $[0,8]^2$ in $u,v$, draining to $(0,0)$ with no external input. The basic three splits give 64 arrows. Reverse the arrows from $(2,4)$ to $(1,5)$ and from $(4,2)$ to $(5,1)$. At $(1,5)$ and $(5,1)$ route incoming water along the newly reversed arrows. At $(2,4)$ and $(4,2)$ send it toward $(3,3)$. Each change reroutes three units of rain, taking a unit square as the mass unit.

![](routing.png)

The drawing uses physical axes. Orange marks the revised paths. An arrow denotes a recursive task; it need not be a single final link. In panel C restart the rule sooner on seven unchanged regions, shown shaded. This gives the 31-arrow pattern tabulated next.

For a check on the direction of improvement before compression, let $G_j=G(j)$. The sum of child potentials drops by
$$
 2(G_{15}-G_9)+G_{48}-G_{42}-2(G_2-G_0)>0.2478.
$$
This identity compares the 64 unit cells only at zero incoming flow. With large external flow the gain on the common reach can be too small. Our rule does **not** modify loaded cells this way.

\newpage

## 10. Full certificate

Write $ab\to cd$ for $(a,b)\to(c,d)$. The first eligible outgoing arrow in the following list carries all arriving water. All other arrows at that tail have zero external load.

~~~text
44->33  42->33  24->33  40->51  51->42  60->51  51->62  62->53
64->53  42->53  53->44  04->15  06->15  15->24  15->26  26->35
24->35  46->35  35->44  33->22  22->11  20->11  02->11  11->00
88->44  04->22  40->22  08->26  80->62  48->26  84->62
~~~

The arrow squares have disjoint interiors and cover $[0,8]^2$. In a topological traversal, add to the head the incoming weight assigned to each arrow plus the square of its side. The outlet receives 64. Grouping by side and normalized input gives

$$
\begin{array}{c|c|c}
\text{side}&q_i&\text{multiplicity per listed value}\\\hline
4&0&1\\
2&0&6\\
1&0&12\\
1&2,3,9,12&2\\
1&42,51,60,63&1
\end{array}
$$

Thus $K=17/8$, $p=3/16$, and
$$
 64A=52G_0+2(G_2+G_3+G_9+G_{12})+G_{42}+G_{51}+G_{60}+G_{63}.
$$
Inserting in (7) gives
$$
 0.6320296<\frac{\sqrt2}{\ln2}(b-\delta)<0.632030,\qquad
 0.63519<\frac{\sqrt2}{\ln2}b<0.63520 .
$$
These are enclosures of the construction charges, **not** lower bounds on $c$.

For exact reproduction, truncate the bit series at 14 digits. For each resulting value $x$ the tail is in $[0,4^{-14}]$. Average the square root at both endpoints, rounding outwards using integer square roots. For a sharper independent check take 12 digits; the conditional tail mean is half the interval width, so use the mean of the two endpoint square roots below and the midpoint square root above by concavity. The second code also recomputes loads by tracing all 64 individual unit sources.

\newpage

## 11. Verification and scope

For the first check, $G_j$ is bounded by averaging over integers $s$ whose 14 base-four digits are each 0 or 3. Use $\sqrt{4^{14}j+s}$ and $\sqrt{4^{14}j+s+1}$ rounded down and up at binary precision 68, then divide the averages by $2^{14}$. Bound $\sqrt2$ using integer square roots as well. For any integer $n\ge2$, write $n=2^k x$ with $1\le x<2$ and compute $\ln n=k\ln2+\ln x$ via
$$
 \ln x=2\sum_{i=0}^{31}\frac{z^{2i+1}}{2i+1}+\mathcal R,\qquad
 0\le\mathcal R\le\frac{2z^{65}}{65(1-z^2)},\quad z=\frac{x-1}{x+1}.
$$
Use the same formula at two. The second calculation uses $\ln2=\sum_{j\ge1}2^{-j}/j$ through 80 terms, with tail at most $2^{-80}/81$.

**Checker.** For a finite grid the code checks all paths reach the outlet by processing from leaves, computes exact integer flows and uses upper square roots with a lower logarithm. For a template the code checks a proper aligned dyadic tiling, a single sink and acyclicity. Input order specifies priority. For a cell of side $s$ and incoming mass $w$ in unit areas, the same cylinder bound applies with $j=w/s^2$, clearing the square denominator. If $B$ bounds $b$ above and $D$ bounds $A-G(0)$ above, use
$$
             \min\left\{B,\frac{D+2pB}{K+2p}\right\}
$$
as an upper bound on the charge per depth (including the fallback to the ordinary template). The formula is monotone in both arguments. Thus a strict report certifies a construction.

Section 2 implies that the finite-tree test with exact comparisons is sufficient in principle to witness any strict improvement below the target. The supplied precision can miss a very small margin; it cannot turn equality into a strict success. A negative answer requires a mathematical lower bound. A search confined to Peano variants is not sufficient.

**Model limits.** Backsteps here are away from the outlet in grid distance, not uphill flow. There is no imposed elevation profile, no capacity limit and no claim about a local optimization algorithm. Multiplying the cost of every bond by a constant would rescale the target. Including a notional edge from the outlet carrying $N^2$ units would change $e_N$ by $1/N$ but would change the finite witness convention, so our checker always omits it.

\newpage

## 12. Sources and status

1. F. Colaiori, A. Flammini, A. Maritan and J. R. Banavar, [Analytical and numerical study of optimal channel networks](https://doi.org/10.1103/PhysRevE.55.1298), Phys. Rev. E 55, 1298 (1997); [preprint](https://arxiv.org/abs/cond-mat/9610004v2), Sections 2–4. Corner drainage, area and discharge, equations (36)–(37), the Peano refinement and its area recursion (38)–(54), and the diagonal-cut argument (69)–(79). At the critical exponent the displayed general lower bound (78) is of area order, while the construction has a logarithmic correction specifically noted before (79). Those estimates do not give a sharp logarithmic coefficient. The embedding using first and second neighbors there is distinct from our physical diamond construction.
2. L. Briggs and M. Krishnamoorthy, [Exploration of Network Scaling: Variations on Optimal Channel Networks](https://arxiv.org/abs/1210.7572v1), 2012 preprint. Section 3 and Theorem 3 use an eight-neighbor model. The proof here requires the four-neighbor convention.
3. A. Giacometti, [Local minimal energy landscapes in river networks](https://arxiv.org/abs/cond-mat/0008424v1), 2000. Numerical work on local minima and scaling. The question here concerns global minima.
4. F. Santambrogio, [Optimal channel networks, landscape function and branched transport](https://doi.org/10.4171/IFB/160), Interfaces Free Bound. 9 (2007), 149–169. Continuous transport formulation and the motivation for an exponent close to one half.
5. P. Pegon and M. Petrache, [Optimal quantization with branched optimal transport distances](https://arxiv.org/abs/2309.08677v3), Section 2.4. Approximation by atomic measures in an irrigable regime, as distinct from the present fixed lattice at criticality.

We found no earlier resolution of the specific threshold. Our proposed results do not require an assumption that empirical scaling exponents describe the mathematical minimizers. We make no priority claim for the elementary estimates. See the research log for searches, limits and numerical controls.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) contributed equally, including supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivation, code and writing. Original text and data CC BY 4.0; code Apache-2.0.
