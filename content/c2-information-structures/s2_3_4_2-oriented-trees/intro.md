# Oriented trees

Section 2.3.4.2 of TAOCP gives a direction to the edges of a graph. A directed graph has arcs, and an arc goes from one vertex to another. The section defines the oriented tree, which is a free tree with a root and with all arcs pointing to the root. It shows that every free tree becomes an oriented tree when the reader picks a root. Then it proves two results on the Eulerian trail, a walk that uses each arc once. A balanced and connected directed graph always has such a trail (Good, 1947). Each oriented tree of the graph gives a way to build the trail (van Aardenne-Ehrenfest and de Bruijn, 1951).

The chapter has one file. It uses one directed graph of four vertices and seven arcs for all examples. The count of oriented trees, the count of Eulerian trails, Lemma E and Theorem D are checked by program on this graph. The formula for the number of trails is also checked on 150 random balanced graphs, and the two algorithms of the chapter on thousands of random inputs. The game of clock is checked on 200000 random deals.

Read Section 2.3.4.1 first, for the free tree and the five conditions of Theorem A. The exercises of this section have files in X1, and the exercise table links to them.
