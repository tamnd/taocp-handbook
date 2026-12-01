---
title: One-tape sorting and the elevator problem
follows: "5.4.8"
nodes: [5.4.8-def-elevator, 5.4.8-lem-up-down, 5.4.8-thm-lower-bound, 5.4.8-alg-elevator, 5.4.8-thm-karp, 5.4.8-thm-disconnected, 5.4.8-thm-demuth]
sources: [Knu98]
reads_with: []
requires: [P3, P4, C5.5.4.8]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## One-tape sorting and the elevator problem

### Overview

A sort with one tape can not copy a file to another tape. It must move records along the tape itself, and a record can only be moved by the memory, which carries a few records from block to block. The best possible tape motion for this task is known exactly, and the proof is a nice puzzle about an elevator. The records are people, the blocks of the tape are floors, the memory is the elevator, and the time is the number of floors the elevator travels.

This part of the chapter defines the puzzle, proves a lower bound on the time, and gives a schedule of Karp that reaches the bound if every gap between two floors has to be crossed. It states the bound for the case that some gap need not be crossed. The last result is a statement of the argument of Demuth that any one-tape sort needs time proportional to the square of the file size.

### The ideas

**People and floors.** A building has $n$ floors with room for $b$ people on each floor, and $bn$ people, exactly $b$ of whom want to end on each floor. The elevator holds $m$ people, and it moves one floor in one unit of time. It starts and ends on floor 1.

**Counting crossings.** Between floors $k$ and $k+1$ some people must go up and some down. Each trip carries at most $m$ people, so the number of trips is at least the number of people divided by $m$, rounded up. A schedule that reaches this bound for each gap is the best possible.

**Misfits go along.** The elevator may carry a person away from the destination of that person, if this is a part of a trip that is needed for other people. A person who is carried away is on a floor of a different kind later, and the schedule has to bring that person back.

### Definitions, results and proofs

**Definition C5.5.4.8.10 (the elevator problem).** Fix $n\ge2$, $b\ge1$ and $m\ge1$. A state has the floors $1,\ldots,n$, each with $b$ people, and each person has a destination in $\{1,\ldots,n\}$, so that exactly $b$ people have each destination. The car is on a floor and carries at most $m$ people. In one unit of time it moves to a neighbouring floor, and on each floor it can exchange any of its passengers with people of that floor, in any way. A schedule starts and ends with the elevator empty on floor 1, and it ends with every person on the destination floor. For a state with the elevator empty define, for $1\le k\le n$, $u_k=\#\{\text{people on floors}\le k\text{ with destination}>k\},\qquad d_k=\#\{\text{people on floors}\ge k\text{ with destination}<k\}.$ So $u_n=d_1=0$.

Node: 5.4.8-def-elevator · Lean: not yet stated

*Explanation.* The number $u_k$ is the number of people who must cross the gap between floors $k$ and $k+1$ upward, and $d_{k+1}$ is the number who must cross it downward. A person may be carried across a gap more than once, but not fewer times.

*Example 1.* $n=4$, $b=1$, and the people on floors $1,2,3,4$ have the destinations $2,3,4,1$. Then $u_1=1$ (the person on floor 1 wants floor 2), $u_2=1$, $u_3=1$, and $d_2=d_3=d_4=1$ (the person on floor 4 wants floor 1). The destinations are a cycle, so every gap is crossed in both directions by one person.

*Example 2.* $n=5$, $b=2$, and the destinations on the floors $1,\ldots,5$ are $(3,5),(1,4),(5,2),(1,3),(4,2)$. Then $(u_1,u_2,u_3,u_4)=(2,3,3,2)$ and $(d_2,d_3,d_4,d_5)=(2,3,3,2)$. For example $u_2=3$: the people on floors 1 and 2 with destination above 2 are the destinations $3,5,4$.

**Lemma C5.5.4.8.11 (up equals down).** In a state with the elevator empty, $u_k=d_{k+1}$ for $1\le k<n$.

Node: 5.4.8-lem-up-down · Lean: not yet stated

*Plan.* Count the people with destination at most $k$.

*Proof.* The floors $1,\ldots,k$ hold $bk$ people, and the number of people with destination at most $k$ is $bk$. Among the people on floors $\le k$, $u_k$ have destination $>k$, so $bk-u_k$ have destination $\le k$. The other $u_k$ people with destination $\le k$ are on floors $>k$. That number is $d_{k+1}$, the people on floors $\ge k+1$ with destination $<k+1$. $\square$

*Example 1.* In Example 2 above, $u_2=3=d_3$. Both are the people crossing the gap between floors 2 and 3.

*Example 2.* For any state with $n=2$, $u_1=d_2$: the people on floor 1 who want floor 2 are as many as the people on floor 2 who want floor 1.

**Theorem C5.5.4.8.12 (the lower bound on the time).** Every schedule takes at least $\sum_{k=1}^{n-1}\Big(\Big\lceil\frac{u_k}m\Big\rceil+\Big\lceil\frac{d_{k+1}}m\Big\rceil\Big)=2\sum_{k=1}^{n-1}\Big\lceil\frac{u_k}m\Big\rceil$ units of time.

Node: 5.4.8-thm-lower-bound · Lean: not yet stated

*Proof.* A person on a floor $\le k$ with destination $>k$ is in the elevator during at least one move from $k$ to $k+1$. There are $u_k$ such people and each move carries at most $m$, so there are at least $\lceil u_k/m\rceil$ moves up from $k$ to $k+1$. In the same way there are at least $\lceil d_{k+1}/m\rceil$ moves down from $k+1$ to $k$. Each unit of time is a move over exactly one gap in one direction, so the sum over the gaps is a lower bound. The equality of the two sides is Lemma C5.5.4.8.11. $\square$

*Example 1.* $n=4$, $b=1$, $m=1$, the cycle of Example 1 above: $2(1+1+1)=6$. With $m=4$ the bound is the same, since $\lceil1/4\rceil=1$.

*Example 2.* $n=5$, $b=2$, $m=2$ and $u=(2,3,3,2)$: $2(1+2+2+1)=12$. With $m=1$ the bound is $2(2+3+3+2)=20$.

**Theorem C5.5.4.8.13 (Karp).** If $u_k>0$ for $1\le k<n$, then the schedule of Algorithm C5.5.4.8.16 delivers every person to the destination floor, ends with the car on floor 1 with the $m$ imaginary people, and takes exactly $2\sum_{k=1}^{n-1}\lceil u_k/m\rceil$ units of time, which is the least possible.

Node: 5.4.8-thm-karp · Lean: not yet stated

*Plan.* Prove two identities by counting. Follow an up run and a down run to get three facts about the exchanges. Then count the moves and check the delivery.

*Proof.* Identities. With the imaginary people there are $bk+m$ people with destination at most $k$, for each $0\le k\le n$ (the $m$ imaginary people have destination 0). Put the passengers on the floor of the car, which is $k$. For $l\ge k$ the floors $\le l$ hold $bl+m$ people, of whom $u_l$ have destination $>l$, so $bl+m-u_l$ have destination $\le l$, and the other $u_l$ of the $bl+m$ people with destination $\le l$ are on floors $>l$. Their number is $d_{l+1}$. So $u_l=d_{l+1}$. For $l<k$ the floors $\le l$ hold $bl$ people, of whom $bl-u_l$ have destination $\le l$, so $m+u_l$ people with destination $\le l$ are on floors $>l$, and $d_{l+1}=u_l+m$.

An exchange moves people between the car and floor $k$, which are counted on the same floor, so it changes no $u_l$. A move from $k$ to $k+1$ or back changes only $u_k$, by the number of passengers with destination above $k$.

(P1) The up runs. An up run starts on a floor $s$ with $s=1$ or $u_{s-1}=0$ (the test that ends a down run), so no person on a floor below $s$ has a destination above $s-1$. An up exchange keeps the $m$ highest destinations of the car and the floor, so the least destination in the car never falls during the run, and each person left on a floor of the run has a destination at most the least destination of the car when the car leaves that floor. Take the exchange at floor $k$, and let $w$ be the number of people in the car and on floor $k$ with destination above $k$. If $w\ge m$, the car leaves with $m$ such people, and $u_k\ge w\ge m$. If $w<m$, the car came to floor $k$ with a person of destination at most $k$ (or $k=s$), so the people left on the floors $s,\ldots,k-1$ have destinations at most $k$. Then $u_k=w$, and the car leaves with all $w$ of them. In both cases the car leaves floor $k$ with $\min(m,u_k)$ people of destination above $k$.

(P2) The down runs. A down run starts on the floor $t$ where an up run stopped, with $u_t=0$. So $d_{t+1}=u_t=0$, and nobody above floor $t$ has a destination at most $t$. A down exchange keeps the $m$ lowest destinations, so the largest destination in the car never rises during the run, and each person left on a floor of the run has a destination at least the largest destination of the car when the car leaves that floor. Take the exchange at floor $k$, and let $w'$ be the number of people in the car and on floor $k$ with destination below $k$. The identity for $l=k-1<k$ gives $d_k=u_{k-1}+m\ge m$. If $w'<m$, the car came to floor $k$ with a person of destination at least $k$ (or $k=t$), so the people left on the floors $k+1,\ldots,t$ have destinations at least $k$, and $d_k=w'<m$, which is false. So $w'\ge m$, and the car leaves floor $k$ with $m$ people of destination below $k$.

(P3) At every moment, if $l\ge k$ and $u_l=0$, then $u_{l+1}=0$. At the start every $u_l$ with $l<n$ is positive, and $u_n=0$. An up move changes $u_k$ and then removes $l=k$ from the range $l\ge k$, so the other cases stay true. A down move from $k$ to $k-1$ changes no $u_l$, by (P2), and adds $l=k-1$ to the range. The algorithm makes this move at the top floor $t$ of an up run, where $u_k=u_t=0$, or after the tests of the down run found $u_{k-1}>0$, or found $u_{k-1}=0$ and $u_k=0$. In each case the new instance holds.

The count. By (P1) an up move over the gap $k$ lowers $u_k$ by $\min(m,u_k)$, so it lowers $\lceil u_k/m\rceil$ by exactly 1, and by (P2) a down move changes no $u_l$. The algorithm makes an up move from floor $k$ only when $u_k>0$: the first up run starts with $u_1>0$, a later one starts after the test $u(k)>0$, and an up run goes on only after the test $u(k)\ne0$. So the up moves over the gap $k$ are at most $\lceil u_k/m\rceil$ for the first value of $u_k$. An up run stops by floor $n$, since $u_n=0$, and a down run stops by floor 1, so the run is finite. It stops only at $k=1$ with $u_1=0$, and then (P3) gives $u_l=0$ for all $l$. So the number of up moves over the gap $k$ is exactly $\lceil u_k/m\rceil$ for the first value of $u_k$. The car starts and ends on floor 1, so it crosses each gap as often downward as upward. The time is the number of moves, $2\sum_k\lceil u_k/m\rceil$, which equals the lower bound, so the schedule is optimal.

The delivery. At the end all $u_l=0$ and $k=1$, so the identity gives $d_{l+1}=u_l=0$ for all $l$. A person on floor $f$ with destination $e>f$ would be counted in $u_f$. A person on floor $f$ with destination $e<f$ would be counted in $d_{e+1}$. Neither is possible, so every person is on the destination floor, and the car holds the $m$ imaginary people. $\square$

*Example 1.* The worked run of Algorithm C5.5.4.8.16: $u=(2,3,3,2)$, and the up exchanges at the floors $1,2,3,4$ happen $1,2,2,1$ times, as $\lceil u_k/2\rceil$ says. The down exchanges at the floors $2,3,4,5$ happen $1,2,2,1$ times.

*Example 2.* $n=4$, $b=1$, $m=1$, destinations $2,3,4,1$ (the cycle). $u=(1,1,1)$ and the bound is 6. The car holds one imaginary person 0. The up exchange at floor 1 takes the person for 2, at floor 2 it swaps that person for the person for 3, and at floor 3 it swaps for the person for 4. The floors are now $0;2;3;1$ and the car holds 4. The exchange at floor 4 leaves the person for 4 and takes the person for 1. The car goes down and swaps at floors 3 and 2 with no change, since it holds the lowest destination, and at floor 1 it leaves the person for 1 and takes the imaginary person back. There are 3 moves up and 3 moves down.

**Theorem C5.5.4.8.14 (the disconnected case).** If $u_{n-1}>0$ and some $u_k$ with $k<n$ is 0, then every schedule takes at least $2\sum_{k=1}^{n-1}\max(1,\lceil u_k/m\rceil)$ units of time.

Node: 5.4.8-thm-disconnected · Lean: not yet stated

*Proof.* Theorem C5.5.4.8.12 gives $2\lceil u_k/m\rceil$ moves over the gap $k$. Since $u_{n-1}>0$, somebody must go to floor $n$, so the car reaches floor $n$, and it crosses each gap upward at least once. Since it ends on floor 1, it crosses each gap downward at least once. So each gap is crossed at least $2\max(1,\lceil u_k/m\rceil)$ times. $\square$

*Example 1.* $n=4$, $b=1$, $m=1$ and the destinations $2,1,4,3$ have $u=(1,0,1)$. The bound is $2(1+1+1)=6$. The gap 2 has $u_2=0$, but the car must cross it to reach floors 3 and 4.

*Example 2.* $n=3$, $b=2$, $m=2$ and the destinations $(1,1),(2,2),(3,3)$ give $u=(0,0)$ and $u_{n-1}=0$, so Theorem C5.5.4.8.14 does not apply. The state is already sorted, and time 0 is the least.

The existence of a schedule that reaches this bound is Exercise 5.4.8-4.

**Theorem C5.5.4.8.15 (Demuth: one tape needs time proportional to $N^2$).** Statement and the idea of the proof. Let a computer with a bounded memory sort $N$ records on one tape. If it moves the head over a distance $D$ of the tape in some time, it can change the number of inversions of the file by at most $cD$, for a constant $c$ that depends on the memory size. A random file has about $N^2/4$ inversions, and a sorted file has none. So on the average the head travels at least $dN^2$, where the constant $d>0$ depends only on the machine. The result is in the thesis of Demuth (Stanford, 1956). The proof of the bound of $c$ is not given here.

Node: 5.4.8-thm-demuth · Lean: not yet stated

### Algorithms and programs

**Algorithm C5.5.4.8.16 (the elevator schedule of Karp).** Input: a state with $u_k>0$ for $1\le k<n$, and $m$. Output: a schedule of the least possible time.

Node: 5.4.8-alg-elevator · Lean: not yet stated

*The idea.* Put $m$ imaginary people with destination 0 in the elevator at the start. Going up, at each floor keep the $m$ people of the highest destinations among the elevator and the floor. Going down, keep the $m$ with the lowest. Go up while somebody below must still cross the next gap upward, and go down while somebody must still cross the next gap below. The count $u(j)$ below counts the people of floors $\le j$ with destination $>j$, and counts the passengers of the elevator as being on the floor where it is.

*The steps.*

```text
procedure ElevatorSchedule(n, b, m):
    car <- m imaginary people, destination 0;  k <- 1
    loop:
        repeat:                                  # the up run
            exchange-high(k)                     # the car keeps the m highest destinations
            k <- k + 1                           # one unit of time
        until u(k) = 0
        repeat:                                  # the down run
            exchange-low(k)                      # the car keeps the m lowest destinations
            k <- k - 1                           # one unit of time
            if k = 1 and u(1) = 0:
                exchange-low(1);  return         # the car now holds the m imaginary people
            if k > 1 and u(k-1) > 0:  continue   # keep going down
            if u(k) > 0:  break                  # turn: start an up run
```

*A worked run.* $n=5$, $b=2$, $m=2$, the destinations of Example 2 of Definition C5.5.4.8.10. The table shows the car and the floors after each exchange, with the time as the number of moves made. The floors are written as $f_1;f_2;f_3;f_4;f_5$.

| step | action | car | floors after the exchange | moves |
|---|---|---|---|---|
| 0 | start on floor 1 | 0 0 | 3 5 ; 1 4 ; 5 2 ; 1 3 ; 4 2 | 0 |
| 1 | up exchange at 1 | 5 3 | 0 0 ; 1 4 ; 5 2 ; 1 3 ; 4 2 | 1 |
| 2 | up exchange at 2 | 5 4 | 0 0 ; 3 1 ; 5 2 ; 1 3 ; 4 2 | 2 |
| 3 | up exchange at 3 | 5 5 | 0 0 ; 3 1 ; 4 2 ; 1 3 ; 4 2 | 3 |
| 4 | up exchange at 4 | 5 5 | 0 0 ; 3 1 ; 4 2 ; 3 1 ; 4 2 | 4 |
| 5 | down exchange at 5 | 2 4 | 0 0 ; 3 1 ; 4 2 ; 3 1 ; 5 5 | 5 |
| 6 | down exchange at 4 | 1 2 | 0 0 ; 3 1 ; 4 2 ; 3 4 ; 5 5 | 6 |
| 7 | down exchange at 3 | 1 2 | 0 0 ; 3 1 ; 2 4 ; 3 4 ; 5 5 | 7 |
| 8 | up exchange at 2 | 3 2 | 0 0 ; 1 1 ; 2 4 ; 3 4 ; 5 5 | 8 |
| 9 | up exchange at 3 | 4 3 | 0 0 ; 1 1 ; 2 2 ; 3 4 ; 5 5 | 9 |
| 10 | down exchange at 4 | 3 3 | 0 0 ; 1 1 ; 2 2 ; 4 4 ; 5 5 | 10 |
| 11 | down exchange at 3 | 2 2 | 0 0 ; 1 1 ; 3 3 ; 4 4 ; 5 5 | 11 |
| 12 | down exchange at 2 | 1 1 | 0 0 ; 2 2 ; 3 3 ; 4 4 ; 5 5 | 12 |
| 13 | exchange at 1 | 0 0 | 1 1 ; 2 2 ; 3 3 ; 4 4 ; 5 5 | 12 |

The moves are $1\to2\to3\to4\to5\to4\to3\to2\to3\to4\to3\to2\to1$, 12 moves, equal to the bound of Example 2 of Theorem C5.5.4.8.12. The two imaginary people stay on floor 1 from step 1 to step 13. At step 4 the car holds the two people for floor 5, and at step 5 it leaves them there and takes down the two lowest destinations on that floor, which are 2 and 4.

*Correctness.* Invariant: at every moment, with the passengers counted as being on the floor of the car,
$$u_l=d_{l+1}\ (l\ge k),\qquad u_l=d_{l+1}-m\ (l<k),$$
where $u_l$ and $d_l$ are defined as in Definition C5.5.4.8.10 with this convention. This is a count (see the proof of Theorem C5.5.4.8.13). The invariant holds with $k=1$ at the start. Each exchange moves people between the car and the floor $k$, which are counted on the same floor, and so changes no count. A move up or down changes the floor of the $m$ passengers. The facts (P1) to (P3) and the delivery are proved in Theorem C5.5.4.8.13.

*Cost.* Each exchange is followed by one unit of time, except the last. The number of moves is the number of exchanges minus one. Theorem C5.5.4.8.13 shows that this equals the lower bound.

### Tables

#### Table 1: the schedule against the lower bound

The schedule of the algorithm was run on states generated by this program: `random.seed(7)`, then 3000 times: $n$ uniform in $2..7$, $b$ in $1..3$, $m$ in $1..4$, the list of $b$ copies of each floor number shuffled with `random.shuffle` and cut into floors of $b$ people. States with some $u_k=0$ for $k<n$ were skipped (532 of the 3000). In each of the other 2468 states the schedule delivered everybody, ended with the car on floor 1 holding the imaginary people, and the number of moves was equal to $2\sum\lceil u_k/m\rceil$. The first seven of these states:

| $n$ | $b$ | $m$ | floors (destinations) | $u_1,\ldots,u_{n-1}$ | bound | moves |
|---|---|---|---|---|---|---|
| 4 | 1 | 4 | 2 ; 3 ; 4 ; 1 | 1 1 1 | 6 | 6 |
| 4 | 3 | 1 | 3 2 1 ; 2 4 4 ; 4 3 1 ; 1 2 3 | 2 3 3 | 16 | 16 |
| 2 | 3 | 1 | 2 2 1 ; 1 2 1 | 2 | 4 | 4 |
| 2 | 1 | 1 | 2 ; 1 | 1 | 2 | 2 |
| 4 | 2 | 2 | 2 3 ; 1 4 ; 4 2 ; 3 1 | 2 2 2 | 6 | 6 |
| 4 | 1 | 1 | 2 ; 4 ; 3 ; 1 | 1 1 1 | 6 | 6 |
| 5 | 3 | 4 | 4 3 1 ; 1 4 1 ; 3 2 2 ; 5 5 4 ; 3 2 5 | 2 3 2 2 | 8 | 8 |

### The exercises

See the table of the exercises of Section 5.4.8 in the previous file of this chapter. This file uses the exercises 4 to 9 of that table, which are about the elevator problem.

### Lean

A search of the `TAOCP` folder of the Lean project for elevator and one-tape finds no file on this topic. These results, and the elevator problem itself, are not in Lean yet.

### Notes and history

Karp's treatment of the elevator problem, with the schedule above, is in the book edited by Rustin, Combinatorial Algorithms (1972). Demuth's thesis is from 1956.
