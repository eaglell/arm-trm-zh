##### ​D7.2.1 Virtual address space
overflow

##### D7.2.1 Virtual address space overflow

When a PE performs a <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babfdijc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babfdijc">Simple sequential execution</a> of instructions, it calculates:

        address_of_next_instruction = address_of_current_instruction + size_of_executed_instruction

This calculation is performed after each instruction to determine which instruction to execute next.

If the address calculation performed after executing an instruction overflows `0xFFFF_FFFF_FFFF_FFFF`, the program counter becomes <span class="small">UNKNOWN</span>. Similarly, if the address calculation based on the program counter for the value of the link register or exception link register overflows `0xFFFF_FFFF_FFFF_FFFF`, then those registers also become <span class="small">UNKNOWN</span>.

> #### Note
>
> Address tags are not propagated to the program counter, so the tag does not affect the address calculation.

Where an instruction accesses a sequential set of bytes that crosses the `0xFFFF_FFFF_FFFF_FFFF` boundary when tagged addresses are not used, or the `0xXXFF_FFFF_FFFF_FFFF` boundary when tagged addresses are used, then the virtual address accessed for the bytes above this boundary is <span class="small">UNKNOWN</span>.

The <span class="small">UNKNOWN</span> virtual address behavior also applies to the set of bytes addressed by SVE and SME predicated, contiguous loads and stores that cross the `0xFFFF_FFFF_FFFF_FFFF` boundary, even if all of the virtual addresses below the boundary correspond to Inactive elements. Conversely, for SVE gather loads and scatter stores, the <span class="small">UNKNOWN</span> address behavior applies only to accesses corresponding to an individual Active element that crosses the boundary.

When tagged addresses are used, the value of the tag associated with the address also becomes <span class="small">UNKNOWN</span>.

> #### Note
>
> The behaviors described in this section apply only for the upper bound of the upper VA range, in translation regimes that have two VA ranges. They do not apply for address calculations relating to the top of the lower VA range.
