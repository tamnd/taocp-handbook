# Retrieval on secondary keys

Section 6.5 of TAOCP leaves the search by one primary key. A record has several attributes, and a query asks for the records that have given values of some of them. The section has no single best method. It collects the ideas that work in different settings, and it measures each by how many records or list cells a query must touch.

This chapter has two section files. The first names the kinds of query and treats inverted lists, the Boolean combination of lists, the compound attributes, the grid file, and the geometric trees (k-d trees and quadtrees) for range queries on coordinates. The second treats the bit-string methods: superimposed coding with the false drop probabilities, the Bloom filter, Gustafson's mapping, combinatorial hashing and generalized tries for queries with unspecified bits, a comparison of the methods, and the balanced designs of Steiner triple systems, with the table of the 20 exercises.

Each analysis has a plan of its proof before the proof. Every table of exact values was computed by a program for this chapter. A simulated number is marked as simulated.
