#### ​H1.1 Introduction to external debug

#### H1.1 Introduction to external debug

The architecture supports both:

Self-hosted debug  
The PE itself hosts a debugger. That is, developers developing software to run on the PE use debugger software running on the same PE.

External debug  
The debugger is external to the PE. The debugging might be either on-chip, for example in a second PE, or off-chip, for example a JTAG debugger that accesses the chip through a Debug Access Port.

External debug is particularly useful for:

- Hardware bring-up. That is, debugging during development when a system is first powered up and not all of the software functionality is available.

- PEs that are deeply embedded inside systems.

To support external debug, the Arm architecture defines required features that are called *external debug features.*

> #### Note
>
> An external debugger has a potentially high level of control over and visibility into the PE. The system sets this level using debug authentication. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H1-About-External-Debug/-H1-3-Required-debug-authentication?lang=en#chdcffea" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H1-About-External-Debug/-H1-3-Required-debug-authentication?lang=en#chdcffea">Required debug authentication</a>.
>
> If the debug authentication level is set too low, agents may be able to bypass elements of the security and privilege models. This includes both off-chip agents and on-chip agents such as unprivileged or Non-secure software.
