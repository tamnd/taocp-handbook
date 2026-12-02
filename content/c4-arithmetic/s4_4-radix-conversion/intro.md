# Radix conversion

A machine that reads decimal and computes in binary must turn the digits of a number in one radix into the digits of the same number in another. Section 4.4 of TAOCP gives four classical ways: repeated division and repeated multiplication, each done in the old radix or in the new one. Two of them suit integers and two suit fractions, and the choice depends on which arithmetic the machine has.

Behind these routines lie several questions. Which fractions have a finite form in the new radix? How can a doubling of a decimal number held four bits per digit be done by a handful of word operations? When does a trip from binary to decimal and back return the same number? And how fast can a number of $n$ digits be converted when fast multiplication is available? The answers lead to pencil-and-paper conversions between octal and decimal, to conversion of long and floating point numbers, and to a divide and conquer scheme that costs a logarithmic factor times one product.
