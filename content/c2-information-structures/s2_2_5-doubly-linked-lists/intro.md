# Doubly linked lists

In a singly linked list a program that holds the address of a node can go forward but never back, so to delete that node it must first search for its predecessor. Section 2.2.5 of TAOCP removes the difficulty by giving each node two links, one to each neighbour. A node can then be deleted when only its address is known, and a new node can be inserted on either side of a known node, with no search at all. The section puts these two abilities to work in a discrete simulation of an elevator, where activities wait in a list sorted by time and some of them are cancelled before they run.

The chapter first shows that deletion and insertion preserve the two-way structure of a list with a head. It then uses such a list as the agenda of the simulation, with the routines that act on it, the rules for the users and the elevator, and one complete history of a single user. Sections 2.2.3 and 2.2.4 come first, and the exercises of Section 2.2.5 have their solutions in X1.
