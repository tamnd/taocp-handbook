# Linked allocation

Section 2.2.3 of TAOCP gives the second way to store a list: each node holds a link to the next node, and the nodes can be anywhere in memory. The section builds on this idea in four steps. It first shows how a pool of free nodes serves all the lists of a program. It then redoes the stack and the queue with links, so that no list needs a fixed area. It then introduces partial orders, and it ends with Algorithm T, the topological sort, as a large example where many lists are made, read and destroyed together.

The chapter has one file. It explains the free-node stack AVAIL and the pool that grows into free memory, the push and pop of a linked stack with their MIX cost, the linked queue and its empty case, the definition of a partial order and the theorem that every finite partial order sits in a linear order, Algorithm T with its invariant and two hand runs, and Program T with its exact time $32m + 23n + 20$. Each run is a table of states that the reader can check by hand.

Read Section 2.2.2 first, because the chapter compares each linked operation with the sequential one. The exercises of this section have files in X1, and the exercise table links to them.
