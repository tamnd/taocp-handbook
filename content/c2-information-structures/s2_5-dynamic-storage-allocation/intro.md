# Dynamic storage allocation

Section 2.5 of TAOCP asks how a program reserves and frees blocks of memory of different sizes, in any order. The nodes of the earlier sections had one size, so any free node was as good as any other. Here a request needs a number of words side by side, and the free words can lie in many pieces. The section gives the free list with the first-fit and best-fit rules, a liberation that joins free neighbours, the boundary tags that remove the search, the buddy system that uses sizes of the form $2^k$, and the fifty percent rule for the length of the free list.

This chapter has files that follow the section. The first file covers the free list, Algorithm A for first fit, the best-fit rule, and Algorithm B for the liberation with a list sorted by address. It runs both on a pool of 32 words with a table of states after each request, and it gives two request sequences, one for each rule, in which one rule serves all the requests and the other fails. A program checked each table.

Read Sections 2.2.3 and 2.2.5 first, for the linked lists, and Section 2.3.5 for the other way to return storage, the garbage collection. The X1 volume has solutions for all 44 exercises of this section. The exercise table of each file names the ones that belong to it.
