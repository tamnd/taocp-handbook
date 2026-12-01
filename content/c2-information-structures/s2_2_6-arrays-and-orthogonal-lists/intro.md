# Arrays and orthogonal lists

Section 2.2.6 of TAOCP stores tables that have more than one dimension. A dense table in sequential memory needs an address function, and the section shows that the address of an element is a sum of one term for each index. A table with many zeros, or with a shape that is not a box, is better stored by linked nodes, where each node sits in one list for each of its indices.

The chapter has one file. It shows the address function of a rectangular array of any dimension, with general bounds, then the triangular array and the packing of two triangles in one rectangle. It then shows a node that belongs to several lists, with a query that reads each list once. The last part is the sparse matrix as circular row lists and column lists, and the pivot step on it, run by hand on a 4 by 4 matrix with one insertion and one deletion and checked against dense arithmetic.

Read Sections 2.2.2 and 2.2.4 first. The exercises of this section have files in X1, and the exercise table links to them.
