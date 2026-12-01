# Radix conversion

Section 4.4 of TAOCP asks how to turn the digits of a number in one radix into the digits of the same number in another radix. The question is practical on every machine that reads decimal and computes in binary. It has four classical answers: repeated division and repeated multiplication, each done in the old radix or in the new one. Two of them suit integers and two suit fractions, and the choice depends on which arithmetic the machine has.

This chapter follows the section in three files. The first defines the problem, gives the four methods with a hand run each, proves when a fraction has a finite form in the new radix, and shows the trick that converts an integer with the fraction method. The second collects the hand methods: doubling a decimal number held in binary-coded digits, and the pencil-and-paper conversions between octal and decimal for integers and for fractions. The third treats long numbers, floating point numbers, the condition for a binary-decimal-binary round trip to return the same number, and the divide and conquer conversion that costs a logarithmic factor times one product. The table of the nineteen exercises of the section is at the end of the third file.

The chapter reads with Section 4.1 for the notation of positional numbers and with Sections 4.3.1 and 4.3.3 for the long-number operations that the last file uses.
