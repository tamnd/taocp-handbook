# A model machine and its instruction cycle

A program means something only on a machine. This chapter defines a machine as a state and a step function, so that every question about a run becomes a question about that function. The definition fits a MIX machine, an MMIX machine and a toy with eight instructions alike. Its first consequences are the laws of the run, above all that two runs in a row are one run.

The toy machine S8, with one accumulator and sixteen cells, shows the definition at work: it runs a program for multiplication by repeated addition, with a trace and a proof of its result. A clock then turns a run into a cost, the time of a run being a sum over the instructions, and the count of executions of each instruction gives that sum a convenient form.

The chapter uses P1 (induction and functions). It is the base of chapters 3 and 4, where the model is MIX and MMIX, and of chapter 8, where the model is a language. The Lean parts rest on the structure of the project that states the method of TAOCP Section 1.1, and on the step and run of the MIX machine that refine it.
