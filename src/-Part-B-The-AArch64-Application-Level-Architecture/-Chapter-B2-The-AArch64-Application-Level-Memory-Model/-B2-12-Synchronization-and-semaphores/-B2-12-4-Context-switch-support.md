##### ​B2.12.4 Context switch support

##### B2.12.4 Context switch support

An exception return clears the local monitor. As a result, performing a `CLREX` instruction as part of a context switch is not required in most situations.

> #### Note
>
> Context switching is not an application level operation. However, this information is included here to complete the description of the exclusive operations.
