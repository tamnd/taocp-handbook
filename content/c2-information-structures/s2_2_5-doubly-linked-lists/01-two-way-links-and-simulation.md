---
title: Two-way links and a discrete simulation
follows: "2.2.5"
nodes: [2.2.5-(1), 2.2.5-(3), 2.2.5-(4), 2.2.5-(5), 2.2.5-thm-twoway, 2.2.5-(6), 2.2.5-alg-U, 2.2.5-alg-E, 2.2.5-alg-D, 2.2.5-prog-agenda, 2.2.5-anal-profile]
sources: [Knu97]
reads_with: []
requires: [C2.2.4, C1.3.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Two-way links and a discrete simulation

### Overview

A doubly linked list has two links in each node, LLINK to the node on the left and RLINK to the node on the right. The extra link costs space and a few more assignments in each insertion. In return, a program that holds only the address of a node can delete it, and can insert a new node on either side of it, with no search. The reason this matters shows best on a large example, a discrete simulation: many activities wait in one list sorted by time, and an activity can be removed from the list before its time comes. The elevator of Section 2.2.5 is such a system, and following one user through it shows the lists at work.

### The ideas

Begin with what the second link buys. From a node $X$ the node on the right is $\mathrm{RLINK}(X)$ and the node on the left is $\mathrm{LLINK}(X)$, and going right and then left, or left and then right, comes back to $X$. This two-way condition is the invariant of the whole section, and every operation must restore it before the next one reads a link.

A list head makes the operations simple. It is a node that belongs to the list and holds no item; its RLINK is the first item and its LLINK is the last, and the empty list has both links of the head pointing to the head. Since no node then has a missing neighbour, deletion and insertion have no cases for the ends.

Deletion shows the gain. To delete $X$ it is enough to link its two neighbours to each other, and both are known from $X$. In a singly linked list the left neighbour is not known, and the program needs a second pointer that trails the first, as in Algorithm 2.2.4A. Insertion costs more than in the singly linked case, because the program sets two links of the new node and one link in each of the two old neighbours, four assignments where a singly linked insertion makes two.

A simulation is the application that makes the gain worth the cost. It changes its state only at chosen instants, and it keeps its future in a list of activities, each with the time of its next action, sorted by time. The clock jumps to the time of the first activity and the program runs it; an activity that waits for time to pass is put back into the list at its new time. Sometimes an activity must be removed before its time, for example when a user gives up, or when an elevator door that was closing opens again. The program then holds the activity and must delete it from the agenda at once, which is exactly the operation that a doubly linked list does in constant time.

### Definitions, results and proofs

The list structure comes first, since the agenda is built on it.

**Definition C2.2.2.5.1 (a doubly linked list, TAOCP eqs. 2.2.5(1) and (2)).** A node has the link fields LLINK and RLINK. A doubly linked list with a head $H$ and $n$ items has the nodes $H, N_1, \ldots, N_n$ with $\mathrm{RLINK}(H) = N_1$, $\mathrm{RLINK}(N_i) = N_{i+1}$, $\mathrm{RLINK}(N_n) = H$, $\mathrm{LLINK}(H) = N_n$, $\mathrm{LLINK}(N_{i+1}) = N_i$ and $\mathrm{LLINK}(N_1) = H$. The empty list has $\mathrm{RLINK}(H) = \mathrm{LLINK}(H) = H$.

Node: 2.2.5-(1) · Lean: not yet stated

The list is a circle with two directions, and the head takes the place of the pointers LEFT and RIGHT that a list without a head needs for its ends; the general deque built on those two pointers is the subject of Exercise 1. For a concrete case let $H = 40$ and let the items $a, b, c$ be at $60, 80, 90$. Written as pairs (LLINK, RLINK), node $40$ has $(90, 60)$, node $60$ has $(40, 80)$, node $80$ has $(60, 90)$ and node $90$ has $(80, 40)$. Reading to the right from the head gives $a, b, c$ and reading to the left gives $c, b, a$. The empty list is the single node $40$ with the pair $(40, 40)$.

The invariant just described can be stated as an equation on every node.

**Definition C2.2.2.5.2 (the two-way condition, TAOCP eq. 2.2.5(3)).** The links of a list satisfy the two-way condition when $\mathrm{RLINK}(\mathrm{LLINK}(X)) = X$ and $\mathrm{LLINK}(\mathrm{RLINK}(X)) = X$ for every node $X$ of the list, the head included.

Node: 2.2.5-(3) · Lean: not yet stated

In words, each right link is undone by the left link of its target, and the other way round. A list with a head, as defined above, satisfies it. In the list above take $X = 80$: $\mathrm{LLINK}(80) = 60$ and $\mathrm{RLINK}(60) = 80$, and $\mathrm{RLINK}(80) = 90$ and $\mathrm{LLINK}(90) = 80$, and the same holds for the nodes $40$, $60$ and $90$. The deletion and the insertion below keep the condition. In the middle of an operation it is broken for a moment, and the program must restore it before the next operation reads a link.

**Definition C2.2.2.5.3 (delete a node given its address, TAOCP eq. 2.2.5(4)).** To delete the node $X$ from its list: $\mathrm{RLINK}(\mathrm{LLINK}(X)) \leftarrow \mathrm{RLINK}(X)$, $\mathrm{LLINK}(\mathrm{RLINK}(X)) \leftarrow \mathrm{LLINK}(X)$, and return $X$ to AVAIL.

Node: 2.2.5-(4) · Lean: not yet stated

The two assignments make the left and the right neighbour of $X$ point at each other. For a list with a head, $X$ must not be the head, because the head is not an item. If $X$ is the only item, both neighbours are the head, and the result is the empty list. As an example, delete the node $80$ from the list above: its neighbours are $60$ and $90$, so set $\mathrm{RLINK}(60) \leftarrow 90$ and $\mathrm{LLINK}(90) \leftarrow 60$. The pairs are now $(90, 60)$ for node $40$, $(40, 90)$ for node $60$ and $(60, 40)$ for node $90$; the list is $a, c$ and the node $80$ is free.

**Definition C2.2.2.5.4 (insert a node to the right of a node, TAOCP eq. 2.2.5(5)).** To insert a new item to the right of the node $X$: take a node $P$ from AVAIL, $\mathrm{LLINK}(P) \leftarrow X$, $\mathrm{RLINK}(P) \leftarrow \mathrm{RLINK}(X)$, $\mathrm{LLINK}(\mathrm{RLINK}(X)) \leftarrow P$, $\mathrm{RLINK}(X) \leftarrow P$. The insertion to the left of $X$ is the same with left and right exchanged.

Node: 2.2.5-(5) · Lean: not yet stated

The order of the four assignments matters: the third reads $\mathrm{RLINK}(X)$, so it must come before the fourth, which changes it. The insertion works for $X = H$, where it inserts at the left end of the list, and for the last item, where it inserts at the right end. In the list $a, c$, with the node $100$ from AVAIL, insert $d$ to the right of the node $60$: set $\mathrm{LLINK}(100) \leftarrow 60$, $\mathrm{RLINK}(100) \leftarrow \mathrm{RLINK}(60) = 90$, $\mathrm{LLINK}(90) \leftarrow 100$ and $\mathrm{RLINK}(60) \leftarrow 100$, and the list is $a, d, c$. Then insert $e$ to the left of the node $90$, with the node $110$: $\mathrm{RLINK}(110) \leftarrow 90$, $\mathrm{LLINK}(110) \leftarrow \mathrm{LLINK}(90) = 100$, $\mathrm{RLINK}(100) \leftarrow 110$, $\mathrm{LLINK}(90) \leftarrow 110$, and the list is $a, d, e, c$.

Both operations are supposed to keep the two-way condition; the proof only has to follow the links that each one changes.

**Theorem C2.2.2.5.5 (the operations keep the two-way condition).** If a list with a head satisfies the two-way condition, then the deletion of an item $X$ and the insertion of a new node next to a node of the list give a list that satisfies the two-way condition.

Node: 2.2.5-thm-twoway · Lean: not yet stated

*Proof.* The idea is to list the links that change and to check the condition for exactly the nodes at their ends. Let $L = \mathrm{LLINK}(X)$ and $R = \mathrm{RLINK}(X)$ before the deletion. By the condition, $\mathrm{RLINK}(L) = X$ and $\mathrm{LLINK}(R) = X$. The deletion sets $\mathrm{RLINK}(L) \leftarrow R$ and $\mathrm{LLINK}(R) \leftarrow L$. Now $\mathrm{RLINK}(L) = R$ and $\mathrm{LLINK}(R) = L$, so the condition holds for $L$ and for $R$. If $L = R$, as in a list with one item, both assignments act on the head and the head is $(H, H)$. No other node has a link that changed, and no remaining node has a link to $X$, because the only links to $X$ were $\mathrm{RLINK}(L)$ and $\mathrm{LLINK}(R)$.

For the insertion to the right of $X$, let $R = \mathrm{RLINK}(X)$ before the insertion. The new node has $\mathrm{LLINK}(P) = X$ and $\mathrm{RLINK}(P) = R$. After the last two assignments, $\mathrm{LLINK}(R) = P$ and $\mathrm{RLINK}(X) = P$. So $\mathrm{RLINK}(\mathrm{LLINK}(P)) = \mathrm{RLINK}(X) = P$ and $\mathrm{LLINK}(\mathrm{RLINK}(P)) = \mathrm{LLINK}(R) = P$. For $X$ and $R$ the condition holds with $P$ between them, and no other link changed. The case $R = X$, the head of an empty list, works the same way. The insertion to the left is the mirror image. $\square$

The proof also gives the cost: the deletion changes two link fields and the insertion changes four, against two for the singly linked insertion of Section 2.2.3. That difference is the price of access in both directions. A direct check on the examples above confirms the picture: after the deletion of $80$, the insertion of $d$, the insertion of $e$ and the deletion of all four items, the condition holds at every step, and the last list is the head with the pair $(40, 40)$.

With the lists in hand, the simulation needs a node for an activity. A user, for instance, sits in two lists at once, which is why one pair of links is not enough.

**Definition C2.2.2.5.6 (the node of an activity, TAOCP eq. 2.2.5(6)).** An activity of the simulation is a node with the fields NEXTTIME, the time of its next action, and NEXTINST, the place where the action starts. It has two pairs of links: LLINK1 and RLINK1 put it in the agenda WAIT, and LLINK2 and RLINK2 put it in a list QUEUE or ELEVATOR. A user also has the fields IN and OUT, the floors of the start and of the destination.

Node: 2.2.5-(6) · Lean: not yet stated

A user can be in the agenda, waiting for the patience to run out, and in a queue on a floor at the same time, so a user node needs both pairs. The nodes for the actions of the elevator are only in the agenda and need only the first pair. A user who waits at floor $0$ for a destination at floor $2$ has $\mathrm{IN} = 0$, $\mathrm{OUT} = 2$, $\mathrm{NEXTINST} = $ U4 and $\mathrm{NEXTTIME} = 400$ if the user gives up at time $400$, and the node is in WAIT by LLINK1 and RLINK1 and in QUEUE[0] by LLINK2 and RLINK2.

### Algorithms and programs

The agenda is a doubly linked list with a head, sorted by time, and six routines act on it.

**Program C2.2.2.5.7 (the agenda of the simulation, TAOCP Program 2.2.5, the list routines).** The agenda WAIT is a doubly linked list with a head whose NEXTTIME is smaller than any time. The nodes are sorted by NEXTTIME from left to right, and a node that is inserted goes after all nodes with the same time. The routines act on the current node $C$.

Node: 2.2.5-prog-agenda · Lean: not yet stated

The first four routines put $C$ into the agenda, and the last two take the next action. SORTIN scans from the right end, which is a good choice when a new activity is likely to be late, as for a user who waits a long time.

```text
SORTIN(t): NEXTTIME(C) := t
           P := LLINK1(WAIT)                  start at the right end
           while t < NEXTTIME(P): P := LLINK1(P)
           insert C to the right of P         by the rule (5)
IMMED:     NEXTTIME(C) := TIME; insert C to the right of the head WAIT
HOLD(d):   SORTIN(TIME + d)
DELETEW:   delete C from WAIT                 by the rule (4)
CYCLE:     C := RLINK1(WAIT); TIME := NEXTTIME(C)
           DELETEW; continue at NEXTINST(C)
```

At each moment the agenda satisfies the two-way condition, and the times along the links from the head are nondecreasing; among nodes of equal time, the one inserted first is nearer to the head. The head has the time $-1$, which stops the scan of SORTIN at the head. To see that SORTIN keeps the order, note that it stops at the first node $P$ from the right with $\mathrm{NEXTTIME}(P) \le t$, and all nodes to the right of $P$ have times larger than $t$. After the insertion $C$ lies between $P$ and its old right neighbour, so the order is kept, and a node of equal time stays on the left of $C$. The head has a time smaller than every NEXTTIME, so the scan ends. CYCLE takes the first node, which has the smallest time, so the clock never goes back.

The cost of SORTIN is one comparison of $\mathrm{NEXTTIME}(P)$ with $t$ for each node from the right end to the place of $C$, and one more at the stopping node. If $k$ nodes of the agenda have a time larger than $t$, SORTIN makes $k + 1$ comparisons. IMMED and DELETEW take a fixed number of steps, and DELETEW works for a node at any place, which is the reason for the double links. In the history below SORTIN is called $22$ times, counting the insertion of USER1 at time $0$ into the empty agenda, with $62$ comparisons in all, about $2.8$ per call, and a node goes to the front of the agenda $2$ times. The agenda never holds more than $5$ nodes, USER1 included. TAOCP reports the profile of a longer run, in which the loop of the scan is the most frequent part, so the same loop is the first one to improve.

Now the activities themselves. The users come first: a user enters, calls the elevator, waits on a floor, rides, and leaves, with the option of giving up while waiting.

**Algorithm C2.2.2.5.8 (the users, TAOCP Coroutine 2.2.5U).** A user enters, calls the elevator, waits in the queue of the floor, gets in, rides, and leaves. A user can give up while waiting.

Node: 2.2.5-alg-U · Lean: not yet stated

```text
U1: choose IN, OUT, GIVEUP (time of patience), INTER (time to the next user)
    schedule the next user at TIME + INTER
U2: if FLOOR = IN and the elevator is about to close its doors (at E6):
        send the elevator to E3, so that the doors open again; go to U3
    if FLOOR = IN and the doors are open and nobody moves (D3 != 0):
        D3 := 0; D1 := nonzero; restart E4; go to U3
    otherwise: press UP or DOWN on floor IN, by the sign of OUT - IN
        if D2 = 0 or the elevator is at E1: run subroutine D
U3: put the user at the rear of QUEUE[IN]; wait GIVEUP time units
U4: if FLOOR != IN or D1 = 0: the user leaves the queue and the system
    else the user stays and waits for E4
U5: (sent by E4) the user leaves QUEUE[IN] and enters ELEVATOR
    CALLCAR[OUT] := 1
    if STATE = NEUTRAL: STATE := GOINGUP or GOINGDOWN by the sign of OUT - FLOOR
        and E5 is set to run after 25 time units
U6: (sent by E4 at the destination) the user leaves ELEVATOR and the system
```

A user is in exactly one of three places: waiting in a queue, with a pending U4 in the agenda; riding in ELEVATOR; or gone. A user in a queue is also a node of the agenda until E4 sends the user to U5, and then the node is deleted from the agenda at once. That deletion is the cancelling of U4. Each step does a constant amount of work, the user nodes come from AVAIL and return to it, and the number of nodes in use is the number of users in the system.

The elevator is the second coroutine. Its flags tell which part of the cycle it is in, and two of its activities, E5 and E9, run independently of the rest.

**Algorithm C2.2.2.5.9 (the elevator, TAOCP Coroutine 2.2.5E).** The elevator has a floor FLOOR, a state STATE with the values GOINGUP, GOINGDOWN and NEUTRAL, and the flags D1 (people move), D2 (zero when the elevator has been still for 30 seconds or more) and D3 (the doors are open and nobody moves). The call tables are CALLUP, CALLCAR and CALLDOWN, one value for each floor. Times are in tenths of a second.

Node: 2.2.5-alg-E · Lean: not yet stated

```text
E1: wait at floor 2 with the doors closed (the home floor)
E2: if STATE = GOINGUP and no call exists above FLOOR:
        STATE := NEUTRAL if no CALLCAR below FLOOR, else GOINGDOWN
        clear the three calls of FLOOR
    (the same with up and down exchanged for GOINGDOWN)
E3: D1 := D2 := nonzero
    schedule E9 after 300, E5 after 76 (cancel and reset if already scheduled)
    wait 20 (the doors open); go to E4
E4: if a user in ELEVATOR has OUT = FLOOR: send the latest such user to U6
    else if QUEUE[FLOOR] is not empty: send its front user to U5
    in both cases wait 25 and repeat E4
    else D1 := 0; D3 := nonzero; wait for E5 or U2
E5: if D1 != 0: wait 40 and repeat E5
    else D3 := 0; schedule E6 after 20
E6: clear CALLCAR[FLOOR]; clear CALLUP[FLOOR] if STATE != GOINGDOWN
    clear CALLDOWN[FLOOR] if STATE != GOINGUP; run subroutine D
    if STATE = NEUTRAL go to E1
    if D2 != 0 cancel E9
    wait 15, then go to E7 if GOINGUP, to E8 if GOINGDOWN
E7: FLOOR := FLOOR + 1; wait 51
    if CALLCAR[FLOOR] or CALLUP[FLOOR], or
       ((FLOOR = 2 or CALLDOWN[FLOOR]) and no call above FLOOR):
        wait 14; go to E2
    else repeat E7
E8: the same downward, with the waits 61 and 23
E9: D2 := 0; run subroutine D
```

The flags show where the elevator is: D1 $\ne 0$ while people get in or out, D3 $\ne 0$ with open doors and no motion. Because E5 and E9 run independently of the main action, the elevator has at most three nodes in the agenda: the node of E1 to E4 and E6 to E8, the node of E5, and the node of E9. An activity E7 or E8 runs once for each floor passed, the steps E4 repeat once for each person who gets in or out, and the rest is constant for each stop.

Subroutine D is called from three places, and it chooses a direction for a neutral elevator.

**Algorithm C2.2.2.5.10 (the decision, TAOCP Subroutine 2.2.5D).** Subroutine D picks a direction when the elevator is NEUTRAL. It is run by U2, E6 and E9.

Node: 2.2.5-alg-D · Lean: not yet stated

```text
D1: if STATE != NEUTRAL: return
D2: if the elevator is at E1 and a call exists on floor 2:
        schedule E3 after 20; return
D3: j := the smallest floor != FLOOR with a call
    if no such j: if the caller is E6 then j := 2 else return
D4: if FLOOR > j: STATE := GOINGDOWN; if FLOOR < j: STATE := GOINGUP
D5: if the elevator is at E1 and j != 2: schedule E6 after 20
    return
```

After D returns, the state is NEUTRAL only if no floor other than FLOOR has a call, or if FLOOR is the destination $j$; in the second case the elevator stays, or the E6 of the caller sends it to E1. D takes a fixed number of steps, with one scan of the five floors in D3.

To see all of this at work, follow one user. The elevator is at floor $2$ in the state NEUTRAL with the doors closed, at E1, with no call. One user enters at time $0$ on floor $0$ and wants floor $2$, with $400$ time units of patience. Each row of the table shows the activity that runs, its effect, and the agenda after it. The agenda always holds a far node USER1 at time $100000$ for the next user, which is not shown. The activity names carry the time: E8@96 means that the elevator continues at E8 at time $96$. When E4 sends a user to U5 or U6, the node of the user goes to the front of the agenda with the current time, and E4 then waits $25$ units. So the user acts before any other activity, and among activities with equal times the one put in the agenda first acts first.

| Time | Step | Effect | FLOOR, STATE | Agenda after the step |
|---|---|---|---|---|
| 0 | U1, U2, U3 | the user enters at floor 0, presses UP, subroutine D sets GOINGDOWN and schedules E6, the user joins QUEUE[0] | 2, GOINGDOWN | E6@20, U4@400 |
| 20 | E6 | CALLDOWN[2] cleared, the elevator starts down | 2, GOINGDOWN | E8@35, U4@400 |
| 35 | E8 | the car leaves floor 2 and is on floor 1 | 1, GOINGDOWN | E8@96, U4@400 |
| 96 | E8 | no call at floor 1, the car goes on to floor 0 | 0, GOINGDOWN | E8@157, U4@400 |
| 157 | E8 | CALLUP[0] is set and no call is below, so the car stops | 0, GOINGDOWN | E2@180, U4@400 |
| 180 | E2, E3 | STATE becomes NEUTRAL, the calls of floor 0 are cleared, the doors open, E9 is set to 480 and E5 to 256 | 0, NEUTRAL | E4@200, E5@256, U4@400, E9@480 |
| 200 | E4, U5 | E4 sends the user to U5 and waits 25; U5 runs at once: U4 is cancelled, the user gets in, CALLCAR[2] is set, STATE becomes GOINGUP, and E5 moves to 225 | 0, GOINGUP | E4@225, E5@225, E9@480 |
| 225 | E4 | QUEUE[0] is empty, D1 becomes 0 and D3 nonzero | 0, GOINGUP | E5@225, E9@480 |
| 225 | E5 | D1 is zero, the doors close, E6 is set to 245 | 0, GOINGUP | E6@245, E9@480 |
| 245 | E6 | CALLUP[0] cleared, D2 is nonzero, so E9 is cancelled | 0, GOINGUP | E7@260 |
| 260 | E7 | the car leaves floor 0 and is on floor 1 | 1, GOINGUP | E7@311 |
| 311 | E7 | no call at floor 1, the car goes on to floor 2 | 2, GOINGUP | E7@362 |
| 362 | E7 | CALLCAR[2] is set, so the car stops | 2, GOINGUP | E2@376 |
| 376 | E2, E3 | STATE becomes NEUTRAL, the calls of floor 2 are cleared, the doors open, E9 is set to 676 and E5 to 452 | 2, NEUTRAL | E4@396, E5@452, E9@676 |
| 396 | E4, U6 | E4 sends the user to U6 and waits 25; the user leaves | 2, NEUTRAL | E4@421, E5@452, E9@676 |
| 421 | E4 | nobody else, D1 becomes 0 and D3 nonzero | 2, NEUTRAL | E5@452, E9@676 |
| 452 | E5 | D1 is zero, the doors close, E6 is set to 472 | 2, NEUTRAL | E6@472, E9@676 |
| 472 | E6 | subroutine D finds no call and takes $j = 2$, the state stays NEUTRAL, the elevator waits at E1 | 2, NEUTRAL | E9@676 |
| 676 | E9 | D2 becomes 0, subroutine D finds no call and does nothing | 2, NEUTRAL | empty |

The user waits $200$ time units for the doors to open on floor $0$ (20 seconds), gets in, and leaves the car at time $396$. Two things in the table repay a second look. At time $225$ two activities are due: E4 was put in the agenda before U5 moved E5 to $225$, so E4 acts first and sets D1 to $0$, and E5 then closes the doors at once. This is the purpose of the delay of $25$ in U5, since E4 must set D1 before E5 tests it. And the cancellation of U4 at time $200$ is the case in which the doubly linked agenda is needed: the node of the user is somewhere in the middle of the agenda, at the time $400$, and it is deleted by its address. The cancellation of E9 at time $245$ is the same operation.

The history raises a last question, how much each part of the program costs, and the answer is a profile.

**Analysis C2.2.2.5.11 (the counts of a profile, TAOCP Section 2.2.5).** A profile of a run counts how many times each instruction runs, and shows which part of the program needs work. For the simulation, the quantities of interest are the number of calls of SORTIN, the number of comparisons in its loop, and the number of runs of CYCLE.

Node: 2.2.5-anal-profile · Lean: not yet stated

In the history above SORTIN runs $22$ times and makes $62$ comparisons. Each activity that waits for time to pass costs one SORTIN, and each stop of the elevator costs a few. The scan loop is the part that grows with the number of nodes in the agenda, since each comparison passes one node, so in a run with many users it dominates. TAOCP reports this for a run of $10000$ time units with $26$ users, where the loop of SORTIN runs more often than any other. A cheap gain is to write the body of DELETEW in the place of its call in CYCLE.

The choice of the end where the scan starts shows how much depends on the data. If the agenda holds $n$ nodes and a new node is later than $j$ of them, the scan from the right makes $n - j + 1$ comparisons, and a scan from the left would make $j + 1$. In the history the node USER1 at time $100000$ is at the right end, so each scan from the right passes it, and a scan from the left would stop before it.

### The exercises

Exercises 1 and 2 are on the doubly linked list as a deque: the operations at the left end, and the reason why a singly linked list cannot do the same. Do them first, with the definitions above. Exercises 3 to 6 ask about the rules of the elevator: the three kinds of call (3), the use of the activity E9 (4), and two cases in the history in TAOCP (5 and 6). In the history above E9 is set at times $180$ and $376$, and cancelled in the first case only. Exercise 7 is on a bug in the program. Exercises 8 and 9 ask for the code of E8 and of subroutine D, and the pseudocode of this chapter gives their logic. Exercise 10 is an open project, and Exercise 11 is on synchronous simulation. Exercise 12 asks why the lists of the simulation are doubly linked, and the cancellations in the history above are the answer in short form.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.2.5-1 | 21 | | K5 | not yet stated | X1, Exercise 2.2.5-1 |
| 2.2.5-2 | 22 | ▶ | informal | not yet stated | X1, Exercise 2.2.5-2 |
| 2.2.5-3 | 22 | ▶ | informal | not yet stated | X1, Exercise 2.2.5-3 |
| 2.2.5-4 | 24 | | informal | not yet stated | X1, Exercise 2.2.5-4 |
| 2.2.5-5 | 20 | | K1 | not yet stated | X1, Exercise 2.2.5-5 |
| 2.2.5-6 | 23 | | K5 | not yet stated | X1, Exercise 2.2.5-6 |
| 2.2.5-7 | 25 | | informal | not yet stated | X1, Exercise 2.2.5-7 |
| 2.2.5-8 | 21 | | K6 | not yet stated | X1, Exercise 2.2.5-8 |
| 2.2.5-9 | 23 | | K6 | not yet stated | X1, Exercise 2.2.5-9 |
| 2.2.5-10 | 40 | | informal | not yet stated | X1, Exercise 2.2.5-10 |
| 2.2.5-11 | 21 | ▶ | K5 | not yet stated | X1, Exercise 2.2.5-11 |
| 2.2.5-12 | 22 | ▶ | informal | not yet stated | X1, Exercise 2.2.5-12 |

### Lean

Nothing in this section is stated in Lean yet. A model of the doubly linked list would take two maps from addresses to addresses, LLINK and RLINK, defined on the nodes of the list, and the two-way condition would say that they are inverse to each other there. The theorem on deletion and insertion would then be a statement about updating two maps at a few points, and it would prove exactly what the argument above proves, with no appeal to the simulation.

### Notes and history

TAOCP builds the simulation on the elevator of a university mathematics building, and gives a table of one history of the system together with the full program in MIX. This chapter follows a different, short history and gives the rules as pseudocode instead of the program. For each activity the agenda holds the time and the place where it continues, and the section names the double links as the reason for choosing them for the lists of the simulation, which is the question of Exercise 12.
