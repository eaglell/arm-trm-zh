##### ​A1.4.8 Conversion between floating-point
and fixed-point values

##### A1.4.8 Conversion between floating-point and fixed-point values

The Arm architecture supports the conversion of a scalar floating-point value to or from a signed or unsigned fixed-point value in a general-purpose register. Conversion instructions take an argument, \#fbits, that specifies the number of fraction bits in the fixed-point number. That is, \#fbits indicates that the general-purpose register holds a fixed-point number with fbits bits after the binary point, where fbits is in the range 1 to 64 for a 64-bit general-purpose register, or 1 to 32 for a 32-bit general-purpose register:

- For a 64-bit register X<sub>d</sub>:

  - The integer part is X<sub>d</sub>\[63:#fbits\].

  - The fractional part is X<sub>d</sub>\[(#fbits-1):0\].

- For a 32-bit register W<sub>d</sub> or R<sub>d</sub>:

  - The integer part is W<sub>d</sub>\[31:#fbits\] or R<sub>d</sub>\[31:#fbits\].

  - The fractional part is W<sub>d</sub>\[(#fbits-1):0\] or R<sub>d</sub>\[(#fbits-1):0\].

<!-- -->

These instructions can cause the following floating-point exceptions:

Invalid Operation  
When the floating-point input is NaN or Infinity or when a numerical value cannot be represented within the destination register.

Inexact  
When the numeric result differs from the input value.

Input Denormal  
When flushing denormalized numbers to zero is enabled and the denormal input is replaced by a zero, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij">Flushing denormalized numbers to zero</a> and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beibhibd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beibhibd">Input Denormal exceptions</a>.

> #### Note
>
> An out of range fixed-point result is saturated to the destination size.

For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag">Floating-point exceptions and exception traps</a>.
