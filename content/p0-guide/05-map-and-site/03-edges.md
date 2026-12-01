---
title: The edges of the map
sources: [Knu97]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-opus-5-5
reviewed_by: []
---
## The edges of the map

An edge of the map goes from one node to another, and it means "uses". If the proof of node $A$ uses node $B$, the map has an edge from $A$ to $B$. The edges are in the `uses` field of each node file.

The map has no cycles: if $A$ uses $B$, then $B$ does not use $A$, directly or through other nodes. A graph with this property is a directed acyclic graph. So every chain of uses ends, and every node rests on nodes that do not use anything from the map.

### What the edges do

The edges carry status. A node is `proved` only when every node that it uses is `proved` or `defined`. When a node that it uses is only `stated`, the node is `proved-mod`, and its page names the missing node. So one missing proof shows up in every node that rests on it. A reader sees at once what a result depends on.

**Example P0.5.9.** Suppose that the map has three nodes with invented links: a K3 exercise of Section 1.2.6 uses equation 1.2.6(21), and that equation uses the definition of the binomial coefficient. If the definition is `defined` and the equation is `proved`, the exercise can be `proved`. If the equation is only `stated`, the exercise is at most `proved-mod`, even with a complete proof of its own.

**Example P0.5.10.** Take four nodes $A$, $B$, $C$ and $D$ with the edges $A \to B$, $A \to C$, $B \to D$ and $C \to D$. Then $D$ is used by all others. If $D$ loses its proof, then $B$, $C$ and $A$ all become `proved-mod`. When $D$ is proved again, all three return to `proved`, and nobody has to touch their files.

### How the site draws the edges

Each node page on the site has two lists: "uses" and "used by". The first list shows what the result needs. The second shows what needs the result. Both lists link to the node pages, so you can walk the map in either direction.

The page `/map/` draws the map as a graph. You can filter it by volume, by section, by kind or by status. A filter by status shows at once where the gaps are: the nodes that are `stated` but used by many proved nodes are the most useful ones to prove next.

**Example P0.5.11.** In the edition `4b8e3d4` of the map, the node of Algorithm 1.1E has five edges into it. Exercises 1.1-3, 1.1-5, 1.1-7, 1.1-8 and 1.1-9 each list it under "uses". So the list "used by" on the page of Algorithm 1.1E shows these five exercises. Exercise 1.1-8 also uses equation 1.1-(3), and exercise 1.1-9 also uses equation 1.1-(2). Later, the theorems about the number of steps of Euclid's algorithm in Section 4.5.3 will be in the same list. Those theorems are far from Section 1.1 in the book, but the edge shows the link.

**Example P0.5.12.** The list "uses" of a node in Volume 3 may include a node of Section 1.2. That edge tells a reader which part of Volume 1 to read first. The reading paths of Section 3.2 follow the same idea at the level of chapters.
