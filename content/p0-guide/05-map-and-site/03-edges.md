---
title: The edges of the map
sources: [Knu97]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The edges of the map

An edge of the map goes from one node to another and means "uses": if the proof of node $A$ uses node $B$, the map has an edge from $A$ to $B$. The edges are recorded in the `uses` field of each node file.

The map has no cycles. If $A$ uses $B$, then $B$ does not use $A$, either directly or through other nodes; a graph with this property is a directed acyclic graph. Hence every chain of uses ends, and every node rests finally on nodes that use nothing from the map.

### What the edges do

The edges carry status from node to node. A node is `proved` only when every node that it uses is `proved` or `defined`. When a node that it uses is merely `stated`, the node is `proved-mod`, and its page names the missing node. One missing proof therefore shows up in every node that rests on it, and a reader sees at once what a result depends on.

**Example P0.5.9.** Take three nodes with invented links: a K3 exercise of Section 1.2.6 uses equation 1.2.6(21), and that equation uses the definition of the binomial coefficient. If the definition is `defined` and the equation is `proved`, the exercise can be `proved`. If the equation is only `stated`, the exercise is at most `proved-mod`, even with a complete proof of its own.

**Example P0.5.10.** Take four nodes $A$, $B$, $C$ and $D$ with the edges $A \to B$, $A \to C$, $B \to D$ and $C \to D$. Every other node depends on $D$, directly or not. If $D$ loses its proof, then $B$, $C$ and $A$ all become `proved-mod`; when $D$ is proved again, all three return to `proved`, and nobody has to touch their files.

### How the site draws the edges

Each node page on the site has two lists, "uses" and "used by". The first shows what the result needs and the second shows what needs the result. Both link to the node pages, so you can walk the map in either direction.

The page `/map/` draws the map as a graph, which you can filter by volume, by section, by kind or by status. A filter by status shows where the gaps are: the nodes that are `stated` but used by many proved nodes are the most useful ones to prove next.

**Example P0.5.11.** In the edition `4b8e3d4` of the map, the node of Algorithm 1.1E has five edges into it: exercises 1.1-3, 1.1-5, 1.1-7, 1.1-8 and 1.1-9 each list it under "uses", so the list "used by" on the page of Algorithm 1.1E shows these five exercises. Exercise 1.1-8 also uses equation 1.1-(3), and exercise 1.1-9 also uses equation 1.1-(2). Later, the theorems about the number of steps of Euclid's algorithm in Section 4.5.3 will join the same list. Those theorems are far from Section 1.1 in the book, but the edge shows the link.

**Example P0.5.12.** The list "uses" of a node in Volume 3 may include a node of Section 1.2. That edge tells a reader which part of Volume 1 to read first, and the reading paths of Section 3.2 follow the same idea at the level of chapters.
