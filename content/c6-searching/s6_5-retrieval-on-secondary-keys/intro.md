# Retrieval on secondary keys

Searching by one primary key is a solved problem; a library catalogue is not. A record there has an author, a language, a year and a subject, and a reader asks for all records with some of these values, for instance the Dutch books of the 1990s. No single order of the file serves every such question, so Section 6.5 of TAOCP collects the ideas that work in different settings and measures each one by the number of records or list cells that a query must touch.

The first file of the chapter names the kinds of query and treats inverted lists, the combination of lists for AND, OR and NOT, the compound attributes, the grid file, and the geometric trees (k-d trees and quadtrees) for range queries on coordinates. The second file treats the methods that see a record as a string of bits: superimposed coding and its false drops, the Bloom filter, Gustafson's mapping, combinatorial hashing, generalized tries for queries with unspecified bits, a comparison of the methods, and the balanced designs of Steiner triple systems, followed by the table of the 20 exercises.

The tables give exact values, except where a column is marked as simulated.
