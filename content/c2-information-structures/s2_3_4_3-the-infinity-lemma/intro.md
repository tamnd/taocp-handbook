# The infinity lemma

Section 2.3.4.3 of TAOCP leaves the finite trees and asks what an infinite oriented tree can look like. The answer is the infinity lemma of Kőnig: an infinite oriented tree in which each vertex has finitely many children has an infinite path up to the root. The proof is a short choice of one child after another. The section then gives two uses. The first is the contrapositive for algorithms: if an algorithm splits into finitely many parts at each step, and each chain of parts ends, the whole algorithm ends. The second is the tiling of the plane by tetrads of Wang: if all squares can be tiled, the plane can be tiled.

The chapter has one file. It checks the lemma on trees that the reader can draw, and it shows why the condition of finite degree is needed. The tiling part uses two small sets of tiles of my own. A program counts the tilings of squares of up to 8 by 8 cells, and a second program, the level search of Algorithm W, gives the same counts and stops for the set that has no tiling of the plane.

Read Section 2.3.4.2 first, for the oriented tree. The exercises of this section have files in X1, and the exercise table links to them.
