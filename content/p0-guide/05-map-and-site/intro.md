# The map and the site

The project keeps one central record of TAOCP: the map. The map has one node for each item of the book, and an edge from each node to the nodes that it uses. Each node has a status that a program computes from the Lean files and the checks. The site shows the map, and the handbook prints its status lines from it.

Section 5.1 explains the nodes and their ids. Section 5.2 explains the statuses and what each one tells a reader. Section 5.3 explains the edges. Section 5.4 explains the fidelity battery, the checks that test whether a Lean statement says what the book says. Section 5.5 shows how to find things on the site. Section 5.6 explains the status table of the learner kit.

At release v0.0.1, the edition `c97f505` of the map has 5,668 nodes: 5,372 exercises, 288 numbered equations, 5 theorems and 3 algorithms. None of them has a Lean statement yet, so every node is `unstated`. The edition `4b8e3d4`, pinned after the release, adds four nodes of Section 1.1: Algorithm 1.1E and the equations 1.1-(1) to 1.1-(3). So the map at that edition has 5,672 nodes: 5,372 exercises, 291 equations, 5 theorems and 4 algorithms. The examples of this chapter use real nodes where they can. Where an example needs a later status, it uses invented values and says so.
