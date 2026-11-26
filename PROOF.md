# Exact variance-budget frontiers for partial charging at bounded entanglement depth

**Byline:** Chain.Ren · Independent research  
**Version:** [proof-v1.0.1](https://github.com/Asakitan/partial-quantum-battery-depth-frontiers/releases/tag/proof-v1.0.1) · 2026-11-27 (Australia/Sydney). OpenAI Codex contributed to the proof, writing and checks.

## Model and two distinct targets

Start $N$ qubits in $|0^N\rangle$ and evolve them with an arbitrary, time-independent Hermitian charging Hamiltonian $H$ on these qubits, without an ancillary system, in units $\hbar=1$. Let $\sigma=\Delta_{\psi(0)}H$; this standard deviation is constant along the unitary orbit. At **every** time up to $T$, require that the pure state have entanglement depth at most $k$, i.e. be a product over some partition with all block sizes at most $k$. We optimize the dimensionless cost $T\sigma$, or equivalently the time for a prescribed positive $\sigma$. We do not constrain the mean energy of $H$ relative to its ground level.

Consider either (i) target squared fidelity $|\langle1^N|\psi(T)\rangle|^2\ge F$, or (ii) target mean excitation $W(T)=\langle\sum_{i=1}^N|1\rangle\langle1|_i\rangle\ge W$. In the Pauli-$Z$ convention with level spacing two, the increase in battery energy is $2W$. Fidelity and mean excitation are not interchangeable.

**Theorem.** For $1\le k\le N$, put $m=\lceil N/k\rceil$, $q=\lfloor N/k\rfloor$, and $r=N-qk$. Set $f(v)=(\arcsin\sqrt v)^2$ for $0\le v\le1$.

1. For $0\le F\le1$, the minimum time–standard-deviation product is
   $$
   C_F=\sqrt m\;\arcsin(F^{1/(2m)}).
   $$
2. For $0\le W\le N$ and $r=0$, the minimum is $C_W=\sqrt{q f(W/N)}$. When $r>0$ its square is the one-variable convex minimum
   $$
   C_W^2=\min\{q f(p)+f(u):\;0\le p,u\le1,\quad qkp+ru=W\}.
   $$
   This minimum is characterized uniquely for $0<W<N$. Let $p_*$ solve $f'(p_*)=k/r$. For $W\le qk p_*$, use $p=W/(qk),u=0$. Beyond that threshold the optimal $p,u$ solve $qkp+ru=W$ and $f'(p)/k=f'(u)/r$ with $0<u<p<1$. At full charge all these probabilities equal one.

The complete endpoint $F=1$ or $W=N$ gives $\pi\sqrt m/2$, the known variance-based complete-charge cost. [Sun, Lu and Jin](https://arxiv.org/html/2605.16935v1) use product-trajectory geometry for the complete target and explicitly leave approximate charging outside that benchmark. Our extensions treat both incomplete targets at fixed variance; the formulas are *not* asserted for a separately fixed mean-above-ground budget or a combined Margolus–Levitin/variance normalization.

## 1. A static partition and its geometric bound

There are finitely many admissible partitions. For each partition, the set of times when the state factors over it is closed: factorization is equivalent to all two-by-two minors of every single-block versus rest amplitude flattening vanishing. If each flattening has rank one, each block has a pure reduced state and one can factor the blocks successively. These closed sets cover $[0,T]$. At least one contains an interval of positive length when $T>0$ (a finite union of closed sets with empty interior has empty interior). Each amplitude of $e^{-itH}|0^N\rangle$ is entire in $t$; so are the minors. The minors for that partition vanish on the entire time interval by the identity theorem. Thus a fixed partition with sizes $s_1,\ldots,s_l\le k$ suffices, even though the imposed constraint initially allowed different partitions at different times.

Along such a path choose differentiable normalized block vectors locally; for instance, in any neighborhood where a coordinate of a block ray is nonzero its one-dimensional reduced projector yields a smooth representative. Phase choices leave all speeds below invariant. The Fubini–Study speed in the convention with distance $\arccos|\langle a|b\rangle|$ is $\sqrt{\|\dot\psi\|^2-|\langle\psi|\dot\psi\rangle|^2}$. On the autonomous global orbit this equals $\sigma$. On a product path its square is the sum of the squared block speeds $v_i(t)^2$: differentiating the product, the phase terms in the cross-inner-products cancel exactly against those of $|\langle\psi|\dot\psi\rangle|^2$. Minkowski's integral inequality and the length–distance bound therefore give
$$
T\sigma\ \ge\ \left(\sum_i\left[\int_0^T v_i(t)\,dt\right]^2\right)^{1/2}
\ \ge\ \left(\sum_i\theta_i^2\right)^{1/2},\qquad
\theta_i=\arccos|\langle0^{s_i}|\psi_i(T)\rangle|.
$$
This is the fixed-partition geometry used in complete charging. We now optimize its endpoint expression at the specified incomplete targets.

## 2. Fidelity target

The block target $|1^{s_i}\rangle$ is orthogonal to its initial vector. Therefore its final probability is at most $\sin^2\theta_i$. For $F>0$,
$$
F\le\prod_i\sin^2\theta_i\le\sin^{2l}\!\left(l^{-1}\sum_i\theta_i\right),
$$
using concavity of $\log\sin\theta$ on $(0,\pi/2]$. Cauchy–Schwarz now gives $T\sigma\ge\sqrt l\,\arcsin(F^{1/(2l)})$. Both factors are nondecreasing as $l$ increases, and $l\ge m$. This gives the stated bound; $F=0$ needs no evolution.

## 3. Mean-excitation target and optimal packing

The block number operator has eigenvalue zero on the vacuum and all its other eigenvalues are at most $s_i$. Thus the total mean excitation is bounded by $\sum_i s_i p_i$ with $p_i=\sin^2\theta_i$, while the square of the cost is at least $\sum_i f(p_i)$.

Order capacities $s_i$ decreasingly and allow the probabilities to be similarly reordered: this only increases the capacity-weighted sum, leaving cost unchanged. The packed list $(k,\ldots,k,r)$, omitting a zero remainder and padding with zeros as necessary, has the same total as any admissible list but at least as large a sum at every prefix. Summation by parts against the nonincreasing nonnegative $p_i$ therefore increases or preserves their weighted sum. Terms paired with zero capacities may be discarded without raising cost. Since cost increases with each $p_i$, any surplus excitation above $W$ may be removed by decreasing probabilities, so the best possible scalar cost is realized on the packed list with equality in its energy constraint.

On $(0,1)$, writing $v=\sin^2\theta$ gives $f'(v)=2\theta/\sin(2\theta)$. This strictly increases from $1$ to infinity, since $\sin z-z\cos z$ is strictly increasing for $0<z<\pi$. Thus $f$ is strictly convex. Replacing all full-block probabilities by their average reduces cost at fixed charge and gives the formula in the theorem. For $r>0$, eliminate $p=(W-ru)/(qk)$. The derivative with respect to $u$ is $f'(u)-(r/k)f'(p)$, strictly increasing. The lower endpoint $u=0$ is optimal exactly when feasible and $f'(W/(qk))\le k/r$. If that fails and $W<N$, the lower-end derivative is negative (including the endpoint $p=1$ by a limit), and the upper-end derivative is positive: if $u=1$ it diverges, and if $p=0$ it is at least $1-r/k$. The unique interior solution then has $p>u$. This proves the characterization including the inactive-remainder regime.

## 4. Sharpness without additional controls

For any chosen blocks and angles, let $X_i$ flip every computational bit in block $i$ (a product of local Pauli $X$ operators) and set $H=\sum_i(\theta_i/T)X_i$ for $T>0$. The terms commute and each block evolves from vacuum to $\cos\theta_i|0^{s_i}\rangle-i\sin\theta_i|1^{s_i}\rangle$ at $T$. All intermediate states factor across the same partition. Distinct block flips send the global vacuum to orthogonal vectors and each has zero initial expectation, giving $T^2\sigma^2=\sum_i\theta_i^2$. Thus the geometry bound and all individual-block probability bounds are simultaneously saturated. For fidelity, take $m$ blocks and the common angle $\arcsin(F^{1/(2m)})$; for energy, use the optimizing packed probabilities and their corresponding angles. Rescaling all frequencies realizes any positive standard-deviation budget when the optimal target cost is positive. Zero targets are attained at $T=0$. ∎

**Example.** For $N=5,k=2,W=2$ the packed sizes are $2,2,1$. The optimal probabilities are $1/2,1/2,0$ because $f'(1/2)=\pi/2<2$. Hence $C_W=\pi\sqrt2/4$. If the target instead is $F=1/8$, then all three probabilities should be $1/2$, and $C_F=\pi\sqrt3/4$. [verify.py](verify.py) checks these protocols' endpoint observables and variances, and the combinatorial packing on small partitions.
