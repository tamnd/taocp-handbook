# Lists and garbage collection

Section 2.3.5 of TAOCP studies Lists, the structures in which a node can be shared by many others and a List can contain itself. In such a structure a program cannot tell by looking at one node whether the node is still in use. The section therefore asks how a system finds the nodes that nobody can reach, and it gives the answer in two parts: a marking phase that finds the nodes in use, and a sweep that returns the others to the pool.

The chapter has one file. It defines a List and the node formats for Lists, it shows why a reference count fails on a List that contains itself, and it runs the five marking algorithms of the section by hand on one small memory of twelve nodes: the pass-by-address method, the stack method, the method with a stack of fixed size, the method that keeps the stack in the list heads, and the method that keeps the stack in the links themselves. It then adds a sweep and a compaction of storage, each with its own run, and the cost model that compares garbage collection with a free of each node.

Read Sections 2.2.3 and 2.2.4 first, for AVAIL and for circular lists with list heads, and Section 2.3.1 for the traversal of a binary tree with a stack. The X1 volume has no file for this section yet, so the exercise table says so.
