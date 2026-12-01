# Path length

Section 2.3.4.5 of TAOCP measures a tree by the sum of the distances from the root. For a binary tree, the tree is first extended: a square external node takes the place of each empty subtree. The internal path length $I$ and the external path length $E$ are the sums of the depths of the two kinds of node. The cost of many algorithms is a path length, so the shape that makes it small is of use.

The chapter has one file. It proves $s = n + 1$ and $E = I + 2n$, and it gives the least value of $I$ with the complete binary tree that reaches it. It carries the same results to $t$-ary trees. Then it turns to weights on the external nodes and gives the method of Huffman for the least weighted path length, in the form with two queues.

A program has counted the binary trees by path length for all sizes up to 12, and it has checked each formula. The run of the Huffman method uses the weights $3, 4, 6, 10, 15, 22$ of my own. The exercises of this section have files in X1, and the exercise table links to them.
