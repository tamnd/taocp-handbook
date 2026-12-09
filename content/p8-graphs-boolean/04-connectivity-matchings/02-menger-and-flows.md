---
title: Menger's theorem and flows in networks
follows: "2.3.4.2"
sources: [BoMu08, Knu97]
reads_with: [BoMu08:7, BoMu08:9]
requires: [P1, P8.1, P8.2, P8.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Menger's theorem and flows in networks

### Statement

Two towns are joined by roads. A bridge, or a closed town, breaks one route, so a traveller who wants a spare route needs two routes that share nothing. The connectivity numbers of Section 4.1 count what must be removed to separate two places, and the natural dual number counts the routes that can be used side by side. Menger's theorem says that the two counts agree. The proof goes through a more general problem, that of pushing the largest amount of material through a network whose arcs have a limited capacity, and it gives an algorithm along with the theorem.

**Definition P8.4.16 (network and flow).** A *network* is a digraph $D$ without loops, two different vertices $s$, the *source*, and $t$, the *sink*, and a *capacity* $c(a)$ that is a nonnegative integer for each arc $a$. A *flow* assigns to each arc $a$ a real number $f(a)$ with $0 \le f(a) \le c(a)$ so that for each vertex $v$ other than $s$ and $t$ the flow into $v$ equals the flow out of $v$. Here $f^+(v)$ is the sum of $f(a)$ over the arcs $a$ that leave $v$, and $f^-(v)$ the sum over the arcs that enter $v$. The *value* of $f$ is $|f| = f^+(s) - f^-(s)$. A flow with integer values on all arcs is an *integer flow*.

Lean: not yet defined in Mathlib.

**Example P8.4.17.** The network $N$ has the vertices $s, a, b, c, t$ and the seven arcs below. The list gives each arc with its capacity.

| arc | $sa$ | $sb$ | $sc$ | $at$ | $bt$ | $ca$ | $ct$ |
|---|---|---|---|---|---|---|---|
| capacity | 3 | 3 | 1 | 1 | 4 | 1 | 4 |

The function with $f(sb) = f(bt) = 3$ and $0$ on the other arcs is a flow of value $3$: the vertex $b$ has $3$ in and $3$ out, and $a$ and $c$ have nothing. The function with $f(sc) = f(ca) = f(at) = 1$ and $0$ elsewhere is a flow of value $1$. The function with $f(sa) = 2$ and $f(at) = 1$ and $0$ elsewhere is not a flow, since $a$ has $2$ in and $1$ out.

**Example P8.4.18.** The network $M$ has the vertices $s, a, b, t$ and the arcs $sa$ with capacity $2$, $sb$ with $1$, $ab$ with $1$, $at$ with $1$ and $bt$ with $2$. The flow with $f(sa) = 2$, $f(sb) = 1$, $f(ab) = 1$, $f(at) = 1$, $f(bt) = 2$ carries the full capacity on each of the five arcs. Its value is $2 + 1 = 3$.

A flow splits a network into two sides at any place where the sink is cut off from the source.

**Definition P8.4.19 (cut).** A *cut* of a network is a set $S$ of vertices with $s \in S$ and $t \notin S$. Its *capacity* $c(S)$ is the sum of $c(a)$ over the arcs $a$ that leave $S$, that is the arcs with the tail in $S$ and the head outside $S$.

Lean: not yet defined in Mathlib.

**Example P8.4.20.** The network $N$ has $8$ cuts, one for each subset of $\{a, b, c\}$ that is put on the side of $s$. Their capacities are $7$ for $\{s\}$, $5$ for $\{s, a\}$, $8$ for $\{s, b\}$, $11$ for $\{s, c\}$, $6$ for $\{s, a, b\}$, $8$ for $\{s, a, c\}$, $12$ for $\{s, b, c\}$ and $9$ for $\{s, a, b, c\}$. For example $S = \{s, a\}$ has the leaving arcs $sb$, $sc$ and $at$ with capacities $3 + 1 + 1 = 5$. The arc $ca$ enters $S$ and does not count.

**Example P8.4.21.** The network $M$ has the four cuts $\{s\}$ with capacity $2 + 1 = 3$, $\{s, a\}$ with $1 + 1 + 1 = 3$ (the arcs $sb$, $ab$, $at$), $\{s, b\}$ with $2 + 2 = 4$ and $\{s, a, b\}$ with $1 + 2 = 3$. The least capacity is $3$, and the flow above has the value $3$.

No flow can beat the capacity of any cut, because everything that leaves the source must cross the cut. This is the first half of the main theorem, and it is a short calculation.

**Lemma P8.4.22 (flow across a cut).** Let $f$ be a flow of a network and $S$ a cut. The flow out of $S$ minus the flow into $S$ equals the value of $f$.

Node: none · Lean: not yet stated

*Proof.* Add the quantities $f^+(v) - f^-(v)$ over all $v \in S$. For $v \in S$ other than $s$ the quantity is $0$, since $t \notin S$. So the sum is $f^+(s) - f^-(s) = |f|$. Now count the contribution of each arc $a$ from $u$ to $w$. If $u, w \in S$, then $f(a)$ is counted once with the sign $+$ in $f^+(u)$ and once with the sign $-$ in $f^-(w)$, which cancel. If $u \in S$ and $w \notin S$, it is counted once with $+$. If $u \notin S$ and $w \in S$, it is counted once with $-$. If both are outside $S$, it is not counted. So the sum equals the flow out of $S$ minus the flow into $S$. $\square$

**Corollary P8.4.23 (weak duality).** The value of each flow is at most the capacity of each cut.

Node: none · Lean: not yet stated

*Proof.* By the lemma, $|f| = f(\text{out of } S) - f(\text{into } S) \le f(\text{out of } S) \le c(S)$, since $f \ge 0$ and $f \le c$ on each arc. $\square$

**Example P8.4.24.** In $N$ the cut $\{s, a\}$ has capacity $5$, so no flow of $N$ has a value above $5$. In $M$ the three cuts of capacity $3$ show that $3$ cannot be beaten, and the flow of the example reaches it.

To go from a flow to a better one, the algorithm below looks for a way through the network along which more material fits. That way may use an arc against its direction, to take back a previous choice. The residual arcs record both kinds of step.

**Definition P8.4.25 (residual arcs, augmenting path).** Let $f$ be a flow. Each arc $a$ from $u$ to $v$ gives up to two *residual arcs*: a forward residual arc from $u$ to $v$ with the residual capacity $c(a) - f(a)$ when $f(a) < c(a)$, and a backward residual arc from $v$ to $u$ with the residual capacity $f(a)$ when $f(a) > 0$. An *augmenting path* for $f$ is a path from $s$ to $t$ in which each step is a residual arc.

Lean: not yet defined in Mathlib.

**Example P8.4.26.** For the flow of $N$ with $f(sb) = f(bt) = 3$ and $0$ elsewhere, the residual arcs are $sa$ (capacity $3$), $sc$ ($1$), $at$ ($1$), $bt$ ($1$), $ca$ ($1$), $ct$ ($4$), and the backward arcs $bs$ ($3$) and $tb$ ($3$). The forward arc $sb$ is saturated and gives no forward residual arc. The path $s, c, a, t$ is augmenting, and so is $s, c, t$.

**Example P8.4.27.** For the flow of $M$ with $f(sa) = 1$, $f(at) = 1$ and $0$ elsewhere, the residual arcs are the forward arcs $sa$ ($1$), $sb$ ($1$), $ab$ ($1$), $bt$ ($2$) and the backward arcs $as$ ($1$) and $ta$ ($1$). The path $s, b, t$ is augmenting with bottleneck $1$. The path $s, a, b, t$ is augmenting too, and its bottleneck is $1$.

### Proof

The algorithm begins with the zero flow and applies augmenting paths until none is left. Then it finds the matching cut at once, as the set of vertices that the source can still reach.

**Algorithm P8.4.28 (augmenting paths).** Input: a network with integer capacities. Output: a flow $f$ with no augmenting path.

1. Set $f(a) \leftarrow 0$ for each arc $a$.
2. Search for an augmenting path $P$ for $f$. If there is none, stop.
3. Let $\delta$ be the least residual capacity on $P$. For each forward residual arc of $P$ from the arc $a$, set $f(a) \leftarrow f(a) + \delta$. For each backward residual arc of $P$ from the arc $a$, set $f(a) \leftarrow f(a) - \delta$. Go to step 2.

Node: none · Lean: not yet stated

The search of step 2 may use any rule that finds a path from $s$ to $t$ in the graph of the residual arcs, for instance a breadth-first search.

**Example P8.4.29.** Run the algorithm on $N$ with the choice of paths shown. Start with the zero flow.

1. The path $s, b, t$ has residual capacities $3$ and $4$. So $\delta = 3$, and the flow has $f(sb) = f(bt) = 3$, value $3$.
2. The path $s, c, a, t$ has residual capacities $1, 1, 1$. So $\delta = 1$, and $f(sc) = f(ca) = f(at) = 1$ is added, value $4$.
3. The path $s, a, c, t$ uses the forward arc $sa$ with residual $3$, then the backward arc from $a$ to $c$, which undoes the flow on $ca$ and has residual $1$, then the forward arc $ct$ with residual $4$. So $\delta = 1$, and the flow becomes $f(sa) = 1$, $f(ca) = 0$, $f(ct) = 1$, value $5$.

After the third step the flow is $f(sa) = 1$, $f(sb) = 3$, $f(sc) = 1$, $f(at) = 1$, $f(bt) = 3$, $f(ca) = 0$, $f(ct) = 1$, with value $5$. From $s$ the residual arcs lead only to $a$, since $sb$ and $sc$ are saturated. From $a$ no residual arc leaves: $at$ is saturated and $ca$ carries nothing, so there is no backward arc from $a$ to $c$. So the set $S = \{s, a\}$ is all that $s$ can reach, there is no augmenting path, and $c(S) = 3 + 1 + 1 = 5$ equals the value of the flow. The flow is therefore a largest one and $\{s, a\}$ is a cut of least capacity. In the third step the backward arc cancelled the flow on $ca$ that the second step had sent, and sent it through $ct$ instead, which a method that only adds along forward arcs could not do.

For $M$ the run $s, a, t$ ($\delta = 1$), then $s, b, t$ ($\delta = 1$), then $s, a, b, t$ ($\delta = 1$) gives the flow of value $3$ and then stops.

**Lemma P8.4.30 (augmentation).** Let $f$ be a flow with integer values, $P$ an augmenting path for $f$ and $\delta$ the least residual capacity on $P$. Then step 3 produces an integer flow $f'$ with $|f'| = |f| + \delta$ and $\delta \ge 1$.

Node: none · Lean: not yet stated

*Proof.* Each residual capacity is a positive integer, so $\delta \ge 1$ is an integer, and $f'$ has integer values. For capacities: a forward step raises $f(a)$ by $\delta \le c(a) - f(a)$, so the result is at most $c(a)$. A backward step lowers $f(a)$ by $\delta \le f(a)$, so the result is at least $0$. The path visits each vertex once, so it uses at most one residual arc between two given vertices in one direction, and it cannot use both residual arcs of one arc, which would visit their two ends twice. So each arc of the network changes at most once, and the bounds above are enough. For conservation, write $\text{net}(w)$ for $f^-(w) - f^+(w)$. A residual step from $x$ to $y$, forward or backward, raises $\text{net}(y)$ by $\delta$ and lowers $\text{net}(x)$ by $\delta$: a forward step adds $\delta$ to an arc that enters $y$ and leaves $x$, and a backward step removes $\delta$ from an arc that leaves $y$ and enters $x$. An inner vertex $w$ of $P$ is the head of one step and the tail of the next, so $\text{net}(w)$ is unchanged and conservation holds. At $s$ only the first step acts, and it lowers $\text{net}(s)$ by $\delta$, so $|f'| = -\text{net}'(s) = |f| + \delta$. $\square$

**Theorem P8.4.31 (max-flow min-cut).** Let a network have integer capacities. The augmenting path algorithm stops, after at most $c(\{s\})$ augmentations. The flow $f$ at the end is an integer flow of largest value among all flows, and $S$, the set of vertices that can be reached from $s$ by residual arcs, is a cut with $c(S) = |f|$. So the largest value of a flow equals the least capacity of a cut.

Node: none · Lean: not yet stated

*Proof.* By induction on the number of augmentations, with the augmentation lemma, each flow that the algorithm holds is an integer flow, and its value is the number of units added so far. The value of a flow is at most the capacity $c(\{s\})$ of the cut $\{s\}$ by weak duality, so the number of augmentations, each of which adds at least $1$, is at most $c(\{s\})$. So the algorithm stops, with a flow $f$ that has no augmenting path.

Let $S$ be the set of vertices reachable from $s$ by paths of residual arcs. Then $s \in S$ and $t \notin S$, since a path to $t$ would be an augmenting path, so $S$ is a cut. Let $a$ be an arc from $u \in S$ to $w \notin S$. If $f(a) < c(a)$, the forward residual arc from $u$ to $w$ would put $w$ in $S$. So $f(a) = c(a)$. Let $a$ be an arc from $u \notin S$ to $w \in S$. If $f(a) > 0$, the backward residual arc from $w$ to $u$ would put $u$ in $S$. So $f(a) = 0$. By the lemma on cuts, $|f| = c(S) - 0 = c(S)$.

Let $g$ be any flow. By weak duality $|g| \le c(S) = |f|$, so $f$ has the largest value. Each cut $S'$ has $c(S') \ge |f| = c(S)$ by weak duality, so $S$ has the least capacity. $\square$

The proof works for the algorithm of this section only when the capacities are integers. The step that needs integers is the stop: with irrational capacities and bad choices of paths the algorithm may add smaller and smaller amounts for ever. The notes at the end mention this.

**Corollary P8.4.32 (integrality).** If all capacities of a network are integers, then the network has a flow of the largest value among all flows (integer or not) that takes an integer value on each arc.

Node: none · Lean: not yet stated

*Proof.* The flow that the algorithm returns is an integer flow by the augmentation lemma, and it has the largest value by the theorem. $\square$

**Example P8.4.33.** For $N$ the run above gives the integer flow of value $5$, and $5$ is the capacity of the cut $\{s, a\}$. A flow of value $5$ with fractional values may exist as well, but the corollary says that one with integer values exists. The corollary was checked on all networks with the four vertices $s, a, b, t$ and each of the twelve possible arcs given a capacity in $\{0, 1, 2\}$, $3^{12} = 531441$ networks, the algorithm with breadth-first search stopped with a value equal to the least cut capacity in each, after at most $4$ augmentations, and each flow it returned passed the tests of capacity and conservation.

The set of paths in a flow is the second tool. A flow of the simplest kind is a union of arc-disjoint paths, and the next lemma shows that each such flow comes from some.

**Lemma P8.4.34 (decomposition).** Let $f$ be a flow of a network with $f(a) \in \{0, 1\}$ for each arc, and let $|f| = k$. Then the network has $k$ pairwise arc-disjoint directed paths from $s$ to $t$, each using only arcs with $f(a) = 1$.

Node: none · Lean: not yet stated

*Proof.* Induction on $k$. For $k = 0$ there is nothing to show. Let $k \ge 1$ and let $A$ be the set of arcs with $f(a) = 1$. In $A$ each inner vertex has the same in-degree as out-degree, the vertex $s$ has out-degree minus in-degree $k \ge 1$, and $t$ has in-degree minus out-degree $k$, by the conservation law and since $f$ has value $k$ at $s$ and the total of $f^+ - f^-$ over all vertices is $0$.

Build a trail from $s$: leave $s$ along an arc of $A$ and keep leaving the vertex reached along an arc of $A$ that the trail has not used, as long as there is one. The number of arcs is finite, so the trail stops at a vertex $v$. Suppose $v \ne t$. If $v \ne s$, the trail has entered $v$ one more time than it has left it, so it used $j + 1$ arcs into $v$ and $j$ arcs out of $v$. The vertex $v$ has equally many arcs of $A$ in and out, at least $j + 1$ out, so an unused arc leaves $v$, and the trail does not stop at $v$. If $v = s$, the trail left $s$ as many times as it entered it, counting the start as a leaving, say $j$ times each. The out-degree of $s$ in $A$ exceeds its in-degree by $k$, so it is at least $j + k > j$, and again an unused arc leaves $s$. Both cases contradict the stop, so the trail ends at $t$.

The trail is a walk from $s$ to $t$ that uses each arc at most once. A walk contains a path with the same ends and with arcs among those of the walk: while a vertex repeats, cut out the part of the walk between the two visits. Let $P$ be such a path. Define $f'$ as $f$ with $1$ replaced by $0$ on the arcs of the trail. Each time the trail passes through a vertex $w \ne s, t$ it uses one arc in and one arc out, so the conservation law holds for $f'$ at $w$. At $s$ the trail leaves one more time than it enters, and at $t$ it enters one more time than it leaves, so $|f'| = k - 1$. By induction $f'$ gives $k - 1$ arc-disjoint paths made of arcs of the trail's complement in $A$, and $P$ uses only arcs of the trail, so $P$ with them gives $k$ arc-disjoint paths. $\square$

**Example P8.4.35.** In $N$ with all capacities replaced by $1$, the flow $f(sb) = f(bt) = f(sc) = f(ct) = 1$ has the value $2$, and it splits into the paths $s, b, t$ and $s, c, t$. The flow $f(sc) = f(ca) = f(at) = 1$ has the value $1$ and gives the one path $s, c, a, t$.

The theorem of Menger comes first for arcs, with a unit capacity on every arc.

**Theorem P8.4.36 (Menger, arcs).** Let $D$ be a digraph and $s \ne t$ two vertices. The largest number of pairwise arc-disjoint directed paths from $s$ to $t$ equals the least number of arcs whose removal leaves no directed path from $s$ to $t$.

Node: none · Lean: not yet stated

*Proof.* Delete the loops, which lie on no path. Give each arc capacity $1$. A set $F$ of arcs that meets all paths from $s$ to $t$ and a family of $p$ arc-disjoint paths satisfy $p \le |F|$, since each path has an arc in $F$ and the arcs found for different paths are different. So the largest number of paths is at most the least number of arcs, which is the easy direction.

Let $f$ be the integer flow of the largest value $k$ that the algorithm returns. Its values lie in $\{0, 1\}$ since the capacities are $1$ and it has integers. By the lemma of decomposition the digraph has $k$ arc-disjoint paths. By the theorem of max-flow min-cut there is a cut $S$ with $c(S) = k$, which is the number of arcs from $S$ to outside. After deleting these $k$ arcs no path leads from $s$ to $t$: a path starts in $S$ and ends outside and so has an arc from $S$ to outside. So the least number of arcs is at most $k$, which is at most the largest number of paths. Together with the first inequality, all three are equal. $\square$

**Example P8.4.37.** In the digraph with the arcs $sa, sb, sd, at, ba, ca, ct, da, db, dt$ the source $s$ has three arcs and $t$ has three, but there are only $2$ arc-disjoint paths, for example $s, a, t$ and $s, d, t$. The two arcs $sd$ and $at$ meet all paths from $s$ to $t$, since each path must leave the set $\{s, a, b\}$, and from this set only these arcs lead out. The vertex $c$ has no arc entering it, so it is on no path.

Undirected graphs reduce to the arc version with one arc in each direction for each edge.

**Theorem P8.4.38 (Menger, edges).** Let $G$ be a graph and $x \ne y$ two vertices. The largest number of pairwise edge-disjoint paths between $x$ and $y$ equals the least number of edges whose removal leaves $x$ and $y$ in different components.

Node: none · Lean: not yet stated

*Proof.* Let $D$ have the same vertices as $G$ and the two arcs $uv$ and $vu$ for each edge $uv$, with capacity $1$ for each arc. Run the algorithm on $D$ with $s = x$ and $t = y$ and let $f$ be the integer flow of the largest value $k$. For each edge $uv$ with $f = 1$ on both $uv$ and $vu$, set both to $0$. The change keeps the conservation law, the bounds, and the value, since it removes one unit of flow in and one unit out of both $u$ and $v$. By the lemma of decomposition there are $k$ arc-disjoint paths made of arcs with $f = 1$. They are edge-disjoint paths of $G$: two of them cannot use the same edge in the same direction since they are arc-disjoint, and cannot use it in opposite directions since $f$ is not $1$ on both arcs. A path does not use an edge twice. So $G$ has $k$ edge-disjoint paths.

By the theorem on max-flow min-cut there is a cut $S$ of $D$ with $c(S) = k$. Each edge with exactly one end in $S$ gives exactly one arc that leaves $S$, so $k$ is the number of edges between $S$ and its complement. Removing these edges separates $x$ from $y$, since a path from $x$ to $y$ in $G$ starts in $S$ and ends outside it and so has one of these edges. As in the proof for arcs, each set of edges that separates $x$ from $y$ has at least as many edges as there are edge-disjoint paths. So the three numbers are equal. $\square$

The version for vertices needs one more device: a vertex is turned into an arc, so that a cut of vertices becomes a cut of arcs.

**Theorem P8.4.39 (Menger, vertices).** Let $G$ be a graph and $x, y$ two nonadjacent vertices. The largest number of paths from $x$ to $y$ that have no inner vertex in common equals the least size of a set $W \subseteq V \setminus \{x, y\}$ such that $G - W$ has no path from $x$ to $y$.

Node: none · Lean: not yet stated

*Proof.* Let $n = |V|$. A set $W$ as in the statement exists, for example $V \setminus \{x, y\}$, since $x$ and $y$ are not adjacent. A family of $p$ paths without common inner vertices and a set $W$ give $p \le |W|$, since each path has an inner vertex in $W$ (the path cannot avoid $W$ and has no ends in $W$) and these vertices are different for different paths. So the largest number of paths is at most the least size of $W$.

Build a network $N$ with the source $x$ and the sink $y$. For each vertex $v \ne x, y$ it has two vertices $v^-$ and $v^+$ and the *vertex arc* from $v^-$ to $v^+$ with capacity $1$. Let $x^- = x^+ = x$ and $y^- = y^+ = y$. For each edge $uv$ of $G$ it has the two arcs from $u^+$ to $v^-$ and from $v^+$ to $u^-$, each with capacity $n$. Let $f$ be the integer flow of the largest value $k$ that the algorithm returns.

First, $f$ has only the values $0$ and $1$. Each arc from an edge has at least one end of the form $v^-$ or $v^+$ with $v \ne x, y$, since $x$ and $y$ are not adjacent. The only arc that leaves $v^-$ is the vertex arc of $v$ and the only arc that enters $v^+$ is the same, so the flow on an arc entering $v^-$ or leaving $v^+$ is at most the flow on the vertex arc, at most $1$. By the lemma of decomposition there are $k$ arc-disjoint paths from $x$ to $y$ in $N$. Each such path visits each vertex of $N$ once, and after $v^-$ it must go on along the vertex arc to $v^+$. So the path gives a path $x, v_1, \dots, v_m, y$ of $G$ with each $v_i$ once, and two of the paths have no inner vertex $v$ in common, since otherwise both use the vertex arc of $v$. So $G$ has $k$ paths without common inner vertices.

By the theorem of max-flow min-cut there is a cut $S$ with $c(S) = k$. The set $S_0 = \{x\} \cup \{v^- : v \ne x, y\}$ is a cut. The arcs that start at $x$ end at vertices $v^-$ in $S_0$, since $x$ is not adjacent to $y$, and the only arc that starts at $v^-$ is its vertex arc, which ends at $v^+ \notin S_0$. So exactly the $n - 2$ vertex arcs leave $S_0$, and $c(S_0) = n - 2$. So the least cut has $k \le n - 2 < n$. A cut of capacity below $n$ contains no edge arc. So the arcs that leave $S$ are vertex arcs, those of the $k$ vertices of a set $W$. Suppose that $G - W$ has a path $x, v_1, \dots, v_m, y$. In $N$ it gives the path $x, v_1^-, v_1^+, \dots, v_m^-, v_m^+, y$, which starts in $S$ and ends outside $S$, so it has an arc that leaves $S$. This arc is a vertex arc of a vertex of $W$ and it lies on the path, which contradicts that the $v_i$ are not in $W$. So $W$ meets every path, and the least size of $W$ is at most $k$. So the least size of $W$ is at most $k$, $k$ is at most the largest number of paths, and the largest number of paths is at most the least size of $W$. So they are equal. $\square$

**Example P8.4.40.** Let $G$ have the vertices $x, y, 1, 2, 3, 4$ and the edges $x1, x2, 12, 13, 23, 24, 3y, 4y$. It has $7$ paths from $x$ to $y$. The paths $x, 1, 3, y$ and $x, 2, 4, y$ share no inner vertex, and no three paths can, since each path ends with the edge $3y$ or $4y$. The set $W = \{3, 4\}$ meets every path, so the largest number of paths and the least size of a set $W$ are both $2$. For edges the same two paths are edge-disjoint, and the two edges $3y$ and $4y$ separate $y$, so the number is $2$ again.

**Example P8.4.41.** In $K_{3,3}$ with the sides $\{a_1, a_2, a_3\}$ and $\{b_1, b_2, b_3\}$ the vertices $a_1$ and $a_2$ are not adjacent. The three paths $a_1, b_i, a_2$ for $i = 1, 2, 3$ share no inner vertex, and the set $\{b_1, b_2, b_3\}$ meets all paths, so both numbers are $3$.

These theorems say what $\kappa$ and $\lambda$ count: the least number of vertices or edges that separate two vertices is the largest number of routes between them. The final step takes the least over all pairs of vertices.

**Theorem P8.4.42 (Menger, global form).** Let $G$ be a simple graph with $n \ge k + 1$ vertices, $k \ge 1$. Then $\kappa(G) \ge k$ if and only if each two different vertices of $G$ are joined by $k$ paths without common inner vertices. Let $G$ have $n \ge 2$ vertices. Then $\lambda(G) \ge k$ if and only if each two different vertices are joined by $k$ pairwise edge-disjoint paths.

Node: none · Lean: not yet stated

*Proof.* Vertices, from paths to connectivity. Let $\kappa(G) < k$. There is a set $S$ with $|S| = \kappa(G) \le k - 1$ such that $G - S$ is disconnected or has one vertex. It has one vertex only if $n - 1 \le k - 1$, which contradicts $n \ge k + 1$. So $G - S$ is disconnected, and two vertices $x, y$ lie in different components. They are not adjacent. Each path from $x$ to $y$ has an inner vertex in $S$, so at most $|S| < k$ paths have no common inner vertex.

Vertices, from connectivity to paths. Let $\kappa(G) \ge k$ and let $x \ne y$. If $x$ and $y$ are not adjacent, each set $W$ with no path from $x$ to $y$ in $G - W$ makes $G - W$ disconnected, so $|W| \ge \kappa(G) \ge k$, and the theorem for vertices gives $k$ paths. Let $x$ and $y$ be adjacent and let $G'$ be $G$ without the edge $xy$. Claim: no set $W$ with at most $k - 2$ vertices separates $x$ from $y$ in $G'$. Suppose that one does. The graph $G$ has at least $k + 1$ vertices, so at least $k + 1 - (k - 2) - 2 = 1$ vertex $z$ lies outside $W \cup \{x, y\}$. Let $C_x$ and $C_y$ be the components of $x$ and of $y$ in $G' - W$, which are different. The vertex $z$ is not in both of them. If $z \notin C_y$, then in $G - (W \cup \{x\})$, which equals $G' - (W \cup \{x\})$, the vertex $z$ is not in the component of $y$, so this graph is disconnected and $\kappa(G) \le |W| + 1 \le k - 1$. If $z \notin C_x$, the same holds for $W \cup \{y\}$. Both are contradictions. So at least $k - 1$ vertices separate $x$ from $y$ in $G'$, where they are not adjacent, and the theorem for vertices gives $k - 1$ paths of $G'$ without common inner vertices. With the edge $xy$ as a path without inner vertices, there are $k$ paths in $G$.

Edges. Let $\lambda(G) < k$. A set $F$ with $|F| = \lambda(G) < k$ disconnects $G$, and $x, y$ in different components of $G - F$ have at most $|F|$ edge-disjoint paths, each of which uses an edge of $F$. Conversely let $\lambda(G) \ge k$ and $x \ne y$. Each set $F$ of edges that separates $x$ from $y$ disconnects $G$, so $|F| \ge \lambda(G) \ge k$, and the theorem for edges gives $k$ edge-disjoint paths. $\square$

**Example P8.4.43.** The cycle $C_n$ has $\kappa = \lambda = 2$ and any two vertices are joined by the two arcs of the cycle, which are two paths without common inner vertices. The path $P_3$ has $\kappa = 1$, and its two ends have only one path between them. In $K_4$ the vertices $1$ and $2$ are adjacent, and $\kappa = 3$: the edge $12$, the path $1, 3, 2$ and the path $1, 4, 2$ are three paths.

### Examples

The cost of an augmenting path method depends on the choice of paths. Let $m \ge 1$ and take the network with the arcs $sa$, $sb$, $at$, $bt$ of capacity $m$ and the arc $ab$ of capacity $1$. The largest flow has the value $2m$ and the least cut $\{s\}$ has the capacity $2m$. If the algorithm alternates between the paths $s, a, b, t$ and $s, b, a, t$, the second of which uses $ab$ backward, each augmentation adds $1$, and $2m$ augmentations are needed. If it takes $s, a, t$ and $s, b, t$, two augmentations suffice. For $m = 5$ the run with the bad choices took $10$ augmentations and the run with the good choices took $2$, and both ended with the value $10$.

Menger's theorem was checked on all graphs with at most $6$ vertices, labelled: for each pair of nonadjacent vertices the largest number of paths without common inner vertices equals the least size of a separating set of vertices, which is $251085$ pairs, and the same holds for edges on $502170$ pairs. The global form was checked on the same graphs, $33866$ graphs with $2$ to $6$ vertices: the least over all pairs of the largest number of paths gives $\kappa$ and $\lambda$.

### Exercises

1. [10] Run the algorithm of augmenting paths on the network with the arcs $sa$ ($4$), $sb$ ($2$), $ab$ ($2$), $at$ ($3$), $bt$ ($4$), where the number is the capacity. Give the final flow, its value and a cut of the same capacity.
2. [M15] Let the capacities be real numbers. Show that a flow has the largest value among all flows if and only if it has no augmenting path.
3. [M20] Let $m \ge 1$. In the network with the arcs $sa$, $sb$, $at$, $bt$ of capacity $m$ and the arc $ab$ of capacity $1$, give a sequence of $2m$ augmenting paths that ends with a largest flow, such that each augmentation adds $1$. Show also that two augmentations suffice for another choice.
4. [M25] Let $S$ and $T$ be two cuts of a network. Show that $c(S \cap T) + c(S \cup T) \le c(S) + c(T)$, and deduce that if $S$ and $T$ are both cuts of least capacity, then $S \cap T$ and $S \cup T$ are too.
5. [10] In the digraph with the arcs $sa, sb, sd, at, ba, ca, ct, da, db, dt$, find a largest set of arc-disjoint paths from $s$ to $t$ and a smallest set of arcs that meets all paths from $s$ to $t$.
6. [M20] The cube $Q_3$ has the vertices $000, \dots, 111$ and the edges between words that differ in one place. Find three paths from $000$ to $111$ without common inner vertices, and a set of three vertices that meets every path.
7. [M20] Show that a graph with $n \ge 3$ vertices and $\kappa(G) \ge 2$ has a cycle through any two given vertices. Is the converse true?
8. [M25] Let $G$ have $\kappa(G) \ge k$ and $n \ge k + 1$ vertices, let $x$ be a vertex and $Y$ a set of $k$ other vertices. Show that there are $k$ paths from $x$ to the vertices of $Y$ that have only $x$ in common and each end in a different vertex of $Y$. Hint: add a new vertex adjacent to all vertices of $Y$.

### Lean

Mathlib has neither flows nor Menger's theorem. It defines paths and walks in simple graphs and $k$-edge-connectivity, and it has Hall's marriage theorem, which is the subject of the next section. The network, the residual graph and the augmenting path algorithm would have to be defined first.

### Notes and history

The theorem of Menger from 1927 is the first of the min-max theorems of this kind, and it was proved for graphs by a direct argument on paths. The flow form is due to Ford and Fulkerson, who published the max-flow min-cut theorem and the augmenting path method in 1956, and independently to Elias, Feinstein and Shannon in the same year. Menger's theorem follows from the flow theorem when each arc has capacity $1$, and the proof of the vertex form above uses that. The algorithm may take time that grows with the capacities when the paths are chosen badly, as in the first example of this section, and with irrational capacities it need not stop at all, which was shown by Ford and Fulkerson. Edmonds and Karp proved in 1972 that choosing a shortest augmenting path each time bounds the number of augmentations by a number that depends only on the number of vertices and arcs. TAOCP treats networks and flows in Chapter 7 on combinatorial search, and Section 2.3.4.2 treats the graph structure of networks.
