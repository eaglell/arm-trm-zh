##### ​G1.22.2 Instructions that are
UNPREDICTABLE

##### G1.22.2 Instructions that are <span class="small">UNPREDICTABLE</span>

It is <span class="small">UNPREDICTABLE</span> / <span class="small">CONSTRAINED UNPREDICTABLE</span> whether configurable instruction controls generate an exception when the instruction is <span class="small">UNPREDICTABLE</span> or <span class="small">CONSTRAINED UNPREDICTABLE</span> in the PE state in which the instruction is executed, except in the following cases:

- If the instruction description explicitly states that the configurable instruction control is applied with higher priority than the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, then the configurable instruction control generates an exception.

- For an instruction where one of the <span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors is that a register value becomes <span class="small">UNKNOWN</span>, then either:

  - The configurable instruction controls generate an exception.

  - The instruction executes with one of the <span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors that does not cause a register value to become <span class="small">UNKNOWN</span>.

<span class="small">UNPREDICTABLE</span> and <span class="small">CONSTRAINED UNPREDICTABLE</span> instructions can generate exceptions as a result of configurable instruction controls, but the architecture does not require them to do so.

> #### Note
>
> <span class="small">UNPREDICTABLE</span> and <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior must not perform any function that cannot be performed at the current or lower Exception level using instructions that are not <span class="small">UNPREDICTABLE</span> and are not <span class="small">CONSTRAINED UNPREDICTABLE</span>. This means that disabling or trapping an instruction changes the set of instructions that might be executed in:
>
> - Non-secure state at EL1 or EL0.
>
> - Modes other than Monitor Mode.
>
> This indirectly affects the permitted behavior of <span class="small">UNPREDICTABLE</span> and <span class="small">CONSTRAINED UNPREDICTABLE</span> instructions.
>
> Many <span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors for instructions include an allowance that the <span class="small">CONSTRAINED UNPREDICTABLE</span> instruction behaves the same way as a closely related instruction that is not <span class="small">CONSTRAINED UNPREDICTABLE</span>. In those cases, the instruction enable, disable, or trap control that causes an exception on the closely related instruction will cause the same exception on the <span class="small">CONSTRAINED UNPREDICTABLE</span> instruction.

If no instructions are trapped, the attempted execution of an <span class="small">UNPREDICTABLE</span> instruction in a Non-secure EL1 or EL0 mode must not generate a Hyp Trap exception or Monitor Trap exception.
