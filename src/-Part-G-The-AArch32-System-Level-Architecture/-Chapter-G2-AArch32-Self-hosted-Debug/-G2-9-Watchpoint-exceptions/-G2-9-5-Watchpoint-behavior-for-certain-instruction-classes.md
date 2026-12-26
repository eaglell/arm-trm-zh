##### ​G2.9.5 Watchpoint behavior for certain
instruction classes

##### G2.9.5 Watchpoint behavior for certain instruction classes

Under normal operating conditions, the following do not generate Watchpoint exceptions:

- Instruction cache maintenance instructions.

- Address translation instructions.

- TLB maintenance instructions.

- Prefetch instructions.

- All data cache maintenance instructions except `DCIMVAC`.

However, the debug architecture allows for <span class="small">IMPLEMENTATION DEFINED</span> controls, such as those in ACTLR registers, to enable watchpoints on an <span class="small">IMPLEMENTATION DEFINED</span> subset of these instructions. Whether a watchpoint treats the instruction as a load or a store, and the access size of instruction cache maintenance, address translation, and TLB maintenance instructions are <span class="small">IMPLEMENTATION DEFINED</span>.

The access size of the <span class="small">IMPLEMENTATION DEFINED</span> instruction cache maintenance, address translation, and TLB maintenance instructions that generate Watchpoint exceptions are <span class="small">IMPLEMENTATION DEFINED</span>.

See also:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-5-Watchpoint-behavior-for-certain-instruction-classes?lang=en#g3bcgjgafi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-5-Watchpoint-behavior-for-certain-instruction-classes?lang=en#g3bcgjgafi">Watchpoint behavior on accesses by Store-Exclusive instructions</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-5-Watchpoint-behavior-for-certain-instruction-classes?lang=en#g3bcgggfdg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-5-Watchpoint-behavior-for-certain-instruction-classes?lang=en#g3bcgggfdg">Watchpoint behavior on accesses by DCIMVAC instructions</a>.

###### G2.9.5.1 Watchpoint behavior on accesses by Store-Exclusive instructions

If a watchpoint matches on a data access caused by a Store-Exclusive instruction, then:

- If the store fails because an Exclusives monitor does not permit it, it is <span class="small">IMPLEMENTATION DEFINED</span> whether the watchpoint generates a Watchpoint exception.

- Otherwise, the watchpoint generates a Watchpoint exception.

###### G2.9.5.2 Watchpoint behavior on accesses by DCIMVAC instructions

It is <span class="small">IMPLEMENTATION DEFINED</span> whether `DCIMVAC` operations can generate Watchpoint exceptions. If they can, they are treated as data stores. This means that for a watchpoint to match on an access caused by a `DCIMVAC` instruction, the debugger must program <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-26-DBGWCR-n---Debug-Watchpoint-Control-Registers--n---0---15?lang=en#reg_aarch32_dbgwcrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-26-DBGWCR-n---Debug-Watchpoint-Control-Registers--n---0---15?lang=en#reg_aarch32_dbgwcrn">DBGWCR&lt;n&gt;</a>.LSC to be one of the following:

10  
Match on data stores only.

11  
Match on data stores and data loads.

> #### Note
>
> For the size of data accesses performed by `DCIMVAC` instructions, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-4-Watchpoint-data-address-comparisons?lang=en#g3bcgfghff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-4-Watchpoint-data-address-comparisons?lang=en#g3bcgfghff">Watchpoint data address comparisons</a>. The size of all data accesses must be considered because watchpoints can be programmed to match on individual bytes.
