# Doubly linked lists

Section 2.2.5 of TAOCP gives each node two links, one to each neighbour. A node can then be deleted when only its address is known, and a node can be inserted on either side of a known node. The section uses these two abilities in a discrete simulation of an elevator, where activities wait in a list sorted by time and some of them are cancelled before they run.

The chapter has one file. It defines the doubly linked list with a list head and shows that deletion and insertion keep the two-way invariant. It then explains the agenda of a simulation as a sorted doubly linked list, the routines on it, the rules of the users, the elevator, and the decision subroutine, and a complete history of one user, computed by a program that keeps the agenda as a real doubly linked list and checks the invariant after each change.

Read Sections 2.2.3 and 2.2.4 first. The exercises of this section have files in X1, and the exercise table links to them.
