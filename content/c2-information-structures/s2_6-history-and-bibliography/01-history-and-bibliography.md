---
title: History and bibliography
follows: "2.6"
nodes: []
sources: [Knu97]
reads_with: []
requires: [C2.2.1, C2.2.2, C2.2.3, C2.2.5, C2.2.6, C2.3.5]
level: guide
kind: survey
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## History and bibliography

### Overview

The structures of Chapter 2 were found by many people over about fifteen years, from the first stored-program computers to the middle of the 1960s. Most of the early work was not printed. A history of the topic is therefore a list of separate steps, and for many of them the first use is not known. Section 2.6 of TAOCP collects the steps that are documented, names the papers, and then turns to the structures from a wider view. This chapter gives a short guide to the section. Where it names a person, a year or a paper, it follows the section of the book. The chapter has not checked the papers themselves.

The section has no numbered item, so this chapter has no Node line.

### Notes and history

**Lists in consecutive memory.** Linear lists and rectangular arrays in consecutive locations were in use from the first stored-program machines, and the first treatises on programming give the basic algorithms to traverse them. The book cites von Neumann (written in 1946), Wilkes, Wheeler and Gill (1951) and the work of Konrad Zuse, written in 1945, who is said to be the first to develop nontrivial algorithms for lists of changing length. Before index registers, a program changed its own instructions to step through a list, and this need was one of the reasons to let programs and data share one memory. Several lists that share one block of consecutive memory and move back and forth when needed, the subject of Section 2.2.2, came later. The book credits J. Dunlap, before 1963, and the COBOL compiler of IBM at about the same time. Jan Garwick of Norway found the idea again, and his paper of 1964 is the first print of it.

**Links.** The idea of a list in places that are not consecutive seems to come from machines with a rotating drum. After the machine ran the instruction at one place, the drum had already turned past the next place, so the best place for the next instruction was some words farther on. Each instruction then got an address for the next instruction. The book says that Mauchly discussed this "one-plus-one addressing" in 1946, and that it holds the idea of a linked list in a first form, but without the insertion and the deletion of nodes that Chapter 2 uses so often. H. P. Luhn's memorandum of 1953 proposed chaining for search in external memory, a topic of Section 6.4.

**Linked memory as a method.** The real start of linked memory was the work of Newell, Shaw and Simon on programs that solve problems, in 1956 and 1957. They designed the first language for Lists, IPL-II, in the spring of 1956. It had pointers and a list of free space, and its successor IPL-III, of a year later, added the operations of a stack. For some years linked memory was called NSS memory, and it was used mostly for programs that imitate thought. J. W. Carr III published, in 1959, the first article that shows its use for plain programming tasks and says that lists can be handled in an ordinary language without special routines. Around 1959, several groups found that a node may have several words and several links. The first paper on this was by D. T. Ross, in 1961, who then called the node a "plex".

**The notation of a field.** The chapter writes INFO(P), and some authors write P.INFO. The book keeps the first for two reasons: it turns directly into arrays and an index in FORTRAN or COBOL, and it reads as a function of the pointer, like $f(x)$. This volume does the same.

**Stacks, queues and deques.** The book names cost accountants as perhaps the first people to treat last-in first-out and first-in first-out as objects of study, in the pricing of stock. In the middle of the 1940s Turing used a stack that he called reversion storage, for the linkage of subroutines and for local variables, and his names for push and pop were "bury" and "unbury". A stack kept in consecutive memory is so natural that it must have been in use from the start. The stack in linked form first appeared in IPL, and the word "stack" came from IPL, where the official word was "pushdown list". Dijkstra introduced the word on his own in 1960. E. J. Schweppe made the word "deque" in 1966.

**Circular and doubly linked lists.** Their origin is not clear, and many people may have had the idea. They spread because of the general List systems that used them: the Knotted List Structures and the Symmetric List Processor of J. Weizenbaum, in 1962 and 1963. Ivan Sutherland, in his Sketchpad of 1963, was the first to put independent doubly linked lists inside larger nodes.

**Arrays of several dimensions.** Programmers found the ways to address and to traverse them in the first years of computers, and this is another part of unprinted folklore. H. Hellerman printed the first survey in 1962, and J. C. Gower wrote on the same subject in the same year.

**Trees.** Trees in memory first served algebra on formulas. Several early computers had a three-address code for the steps of a formula, which is the same as a binary tree with INFO, LLINK and RLINK. H. G. Kahrimanian, in 1952, wrote algorithms for the derivative of a formula in an extended three-address code. After that, many people used trees in many forms, but the methods for trees (not for general Lists) were seldom printed except as part of one algorithm. The first general survey was a study of all data structures by K. E. Iverson and L. R. Johnson, in reports of 1961 and in Iverson's book of 1962. Threaded trees are due to A. J. Perlis and C. Thornton in 1960, who also introduced the traversal of trees in several orders. The book remarks that the paper was hasty and has many misprints, and that their trees were threaded to the right only. A. W. Holt found, on his own, trees that are threaded in both directions. Z. Pawlak named the postorder and the preorder "normal along order" and "dual along order", and Iverson and Johnson named the preorder "subtree order". The history of trees as objects of mathematics is in Section 2.3.4.6, and the trees of this volume are in the chapters for Sections 2.3 to 2.3.4.6.

**Systems for Lists.** In 1966, when the section was first written, most programmers knew information structures through systems for Lists. The first system in wide use was IPL-V, developed late in 1959, an interpreter with a machine-like language for the operations on Lists. At about the same time H. Gelernter and others made FLPL, a set of FORTRAN subroutines, and J. McCarthy designed LISP in 1959. LISP differed from the others. Its programs are written in the notation of mathematical functions with conditional expressions, and they are then turned into Lists. J. Weizenbaum's SLIP, a set of FORTRAN subroutines for doubly linked Lists, was the most prominent of the many systems of the 1960s. The book says that of all these systems only LISP had what is needed to last for decades. The survey of Bobrow and Raphael of 1964 compares IPL-V, LISP and SLIP, and the articles of the authors of each system are of historical value. String systems also came in the 1960s, mainly COMIT and SNOBOL. They were widely used, but they played a small part in the history of the representation of structures, because their users did not see the internal steps.

**Shared Lists and their erasure.** IPL-V and FLPL did not count references and did not collect garbage. Each List had one owner, and the others only borrowed it. A List was erased when its owner allowed it to go, and the programmer had to see that no other List still borrowed it. G. E. Collins introduced the reference counter in 1960, and he explained it further in 1966. The book says that garbage collection was first described by McCarthy in his article of 1960. Weizenbaum wrote on it in 1964, and Cohen and Trilling in 1967. This is the topic of Section 2.3.5, which the chapter for that section covers, with a run of the marking algorithms and the reference counter on one memory of twelve nodes.

**Links in programming languages.** After 1965 the algebraic languages began to give the programmer a choice of data forms with links, so that the programmer no longer needed assembly language, and no longer paid for completely general Lists. The book names, among the steps of this change, the work of Wirth and Weber, of Lawson, of Hoare, of Dahl and Nygaard (the language SIMULA), of the group that made ALGOL 68, and of Ritchie.

**Storage allocation.** The algorithms of Section 2.5 were in use for years before they were printed. W. T. Comfort wrote a readable account in 1961, printed in 1964. The book says that the author designed the method of boundary tags in 1962 for an operating system of the Burroughs B5000, that H. Markowitz first used the buddy system in 1963 in the SIMSCRIPT system, and that K. Knowlton found it again and printed it in 1965. The book lists more early papers, by Iliffe and Jodeit, by Bailey, Barnett and Burleson, by Berztiss and by Ross.

**Where to read more.** The book recommends the survey of Mary d'Imperio of 1969, which analyzes the structures of twelve systems for Lists and strings. It also names two symposia, of 1960 and 1966, in the Communications of the ACM, and the annotated bibliography of Jean E. Sammet of 1966 on symbol manipulation. For the view from above, it recommends four papers: Mealy, Earley, Hoare and Engles.

### The forest and the trees

The last pages of the section take stock. The book starts from the node as an element of data. Chapter 2 showed structure kept implicitly, by the order of nodes in memory, and structure kept explicitly, by links in the nodes. The right amount of structure to keep in a table depends on the operations that the program needs on the nodes. For teaching, the chapter put the structure and its machine form side by side, and a deeper study can split them into layers that can be studied apart.

Three subjects are not in Chapter 2. The first is search for a node with a given value, which often changes the form of the table, and which the book treats in Chapter 6. The second is the form of structure in input and output, and the translation between strings of characters and structures, which are the subject of Chapters 9 and 10. The third is the structure in slower memory such as disk and tape, where nodes that link to each other should lie near each other, and which depends on the machine. Chapters 5 and 6 treat some of these problems.

The book then states a conclusion beyond computing. A set of nodes with fields, some of which point to other nodes, is a good model of structure of all kinds, and the algorithms to handle it can be designed in a natural way. So it asks for more theory of linked sets of nodes.

### A machine for linked structures

The book starts such a theory with an automaton for linked structures. The automaton has $k$ link fields and $r$ information fields in each node, and $l$ link registers and $s$ information registers. A link is $\Lambda$ or points to a node. The machine can make a new node, test two symbols or two links for equality, and copy symbols or links between registers and nodes. Only nodes that a link register points to are within reach.

A related model is due to A. N. Kolmogorov, of 1952. His machine works on a graph with a start vertex $v_0$. At each step the machine looks at the part of the graph within a fixed distance $n$ of $v_0$ and replaces that part by another graph that has the start vertex and the vertices at distance exactly $n$, and perhaps new vertices. A finite alphabet labels the vertices, and no two vertices with one label may be next to a common vertex. A linking automaton can simulate a graph machine with a bounded number of steps for each step of the graph machine. The other direction is unlikely, unless the graphs are directed, because the vertices of the graph machine have bounded degree.

The book notes that the linking model is close to what a programmer can do on a real machine and the graph model is not. Good questions for such machines are how fast they solve a problem, and how many nodes they need. At the time of writing, the results of this kind were for Turing machines with several tapes, a model far from practice. The linking automaton also has a flaw: a real machine has link fields of a fixed size and so a bound on the number of nodes. Yet the book prefers the linking model for the theory of the cost of algorithms, because it is more likely to be of use at the sizes that arise. It says that relevance is more important than realism. In a later note, the book says that the theory has progressed since, and the machines are now called pointer machines.

### How to use this chapter

Use this chapter for two tasks. One is to find the section of Chapter 2 that treats a topic, which the notes above state by name. The other is to find the papers by which to check a claim. The claims name a paper only as the section of the book gives it, and the claims about the first use of an idea are of the book and are not checked here. Where the book writes that the origin is not known, this chapter does the same.
