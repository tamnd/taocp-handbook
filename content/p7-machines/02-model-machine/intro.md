# A model machine and its instruction cycle

A program means something only on a machine. This chapter defines a machine as a state and a step function, and it shows that every question about a run is a question about this function. The definition is the same for a MIX machine, an MMIX machine and a toy with eight instructions.

Section 1 gives the abstract definition: the state, the step, the halted states and the run. It proves the laws of the run, in particular that two runs in a row are one run. Section 2 builds a small machine, called S8, with one accumulator and sixteen cells, and it runs a program for multiplication by repeated addition, with a trace and a proof of its result. Section 3 adds the clock: the cost of an instruction, the time of a run as a sum, and the count of the executions of each instruction.

The chapter uses P1 (induction and functions). It is the base of chapters 3 and 4, where the model is MIX and MMIX, and of chapter 8, where the model is a language. The Lean parts name `TAOCP.CompMethod` of the project, the method of TAOCP Section 1.1, and the MIX declarations `State.step` and `State.run` that refine it.
