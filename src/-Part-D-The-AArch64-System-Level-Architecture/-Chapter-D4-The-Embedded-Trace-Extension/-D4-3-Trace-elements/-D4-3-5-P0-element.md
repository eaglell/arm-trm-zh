##### ​D4.3.5 P0 element

##### D4.3.5 P0 element

<div class="documents-inline-definition-list">

I <sub>LLDBJ</sub>  
<div id="lldbj">

P0 elements imply the execution of instructions.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XPZXL</sub>  
<div id="xpzxl">

P0 elements are generated speculatively and must be either committed or canceled. For more information on speculation elements, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-8-Speculation-Resolution-Elements?lang=en#mdsec_speculationelements" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-8-Speculation-Resolution-Elements?lang=en#mdsec_speculationelements">Speculation Resolution Elements</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XVHWG</sub>  
<div id="xvhwg">

P0 elements must be generated in sequential execution order.

</div>

</div>

###### D4.3.5.1 Atom element

<div class="documents-inline-definition-list">

I <sub>XPFJG</sub>  
<div id="xpfjg">

An *Atom element* implies that one or more instructions have been executed, up to and including the next *P0 instruction*. Only certain instructions generate an *Atom element*. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-4-Instruction-and-exception-classification?lang=en#mdsec_ete_instruction_exception_classification" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-4-Instruction-and-exception-classification?lang=en#mdsec_ete_instruction_exception_classification">Instruction and exception classification</a> for more information on these instructions.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PRNZH</sub>  
<div id="prnzh">

The *Atom element* is one of the following types:

- E Atom.

- N Atom.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CYMYM</sub>  
<div id="cymym">

The meaning of the type of an *Atom element* depends on the instruction it is encoding. For example, branch instructions are represented as an E *Atom element* if the branch was taken and an N *Atom element* if not taken.

</div>

</div>

###### D4.3.5.2 Exception element

<div class="documents-inline-definition-list">

I <sub>YVMSC</sub>  
<div id="yvmsc">

An *Exception element* indicates a change in program flow which cannot be calculated by the analysis of the program image, or which is caused by an instruction which is not a *P0 instruction*. Such a change in program flow is described as an Exceptional occurrence.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MKPFJ</sub>  
<div id="mkpfj">

An Exceptional occurrence consists of the following:

- PE Architectural exceptions.

- ETE defined exceptions.

- <span class="small">IMPLEMENTATION DEFINED</span> exceptions.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JLZPY</sub>  
<div id="jlzpy">

An *Exception element* indicates:

- That an Exceptional occurrence has occurred.

- The type of Exceptional occurrence.

- The virtual address where the Exceptional occurrence was taken from, also known as the preferred exception return address.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DXJBQ</sub>  
<div id="dxjbq">

The instruction set for the preferred exception return address for an *Exception element* is one of the following:

- AArch64 A64.

- AArch32 A32.

- AArch32 T32.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YPPRH</sub>  
<div id="ypprh">

An *Exception element* is a *P0 element*.

</div>

</div>

**D4.3.5.2.1 PE Architectural exceptions**

<div class="documents-inline-definition-list">

R <sub>PZRFL</sub>  
<div id="pzrfl">

The following exception types are used to indicate PE Architectural exceptions:

- IRQ.

- FIQ.

- Trap.

- Call.

- Inst fault.

- Data fault.

- Inst debug.

- Data debug.

- Alignment.

- System Error.

- Debug halt.

See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-4-Instruction-and-exception-classification?lang=en#mdsec_ete_instruction_exception_classification" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-4-Instruction-and-exception-classification?lang=en#mdsec_ete_instruction_exception_classification">Instruction and exception classification</a> for information on the mapping between the PE Architectural exceptions and these exception types.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SFYMW</sub>  
<div id="sfymw">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-5-P0-element?lang=en#tbl_mdtbl_perarch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-5-P0-element?lang=en#tbl_mdtbl_perarch">Table D4-4</a> defines the preferred exception return address for each exception type for PE Architectural exceptions.

<div>

| Exception type | Preferred exception return address                                                                                                                                                                                                                                                    |
|----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| IRQ            | Instruction after the last executed instruction                                                                                                                                                                                                                                       |
| FIQ            | Instruction after the last executed instruction                                                                                                                                                                                                                                       |
| Trap           | For a trapped instruction or <span class="small">UNDEFINED</span> instruction, the preferred exception return address is the address of the instruction. For a trapped exception, the preferred exception return address is the address of the instruction that caused the exception. |
| Call           | Instruction after the call instruction                                                                                                                                                                                                                                                |
| Inst fault     | Instruction that caused the exception                                                                                                                                                                                                                                                 |
| Data fault     | Instruction that caused the exception                                                                                                                                                                                                                                                 |
| Inst debug     | Instruction that caused the exception                                                                                                                                                                                                                                                 |
| Data debug     | Instruction that caused the exception                                                                                                                                                                                                                                                 |
| Alignment      | Instruction that caused the alignment exception                                                                                                                                                                                                                                       |
| System Error   | Instruction after the last executed instruction                                                                                                                                                                                                                                       |
| Debug halt     | The instruction after the last executed instruction, that is, the value loaded into the DLR register.                                                                                                                                                                                 |

Table D4-4 Preferred exception return address for PE Architectural exceptions

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GZKGC</sub>  
<div id="gzkgc">

The nature of System Error means that execution might not complete up to the preferred exception return address, or it might perform some operations after the preferred exception return address. This behavior is <span class="small">IMPLEMENTATION DEFINED</span> and might vary depending on the cause of the exception.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GFJZF</sub>  
<div id="gfjzf">

When an imprecise System Error exception occurs, the preferred exception return address is the address stored in the relevant ELR when the exception is taken.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>GKMTH</sub>  
<div id="gkmth">

When a System Error exception occurs, the trace analyzer must be aware that the preferred exception return address might not indicate the exact point at which program execution was interrupted. The trace analyzer should not rely on the preferred exception return address for inferring exactly which instructions were executed. This behavior only occurs for imprecise System Error exceptions.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LBLWT</sub>  
<div id="lblwt">

When an imprecise Debug halt exception occurs, the preferred exception return address is the address stored in DLR or DLR_EL0 when the exception is taken.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>RDJXM</sub>  
<div id="rdjxm">

When an imprecise Debug halt exception occurs, the trace analyzer must be aware that the preferred exception return address might not indicate the exact point at which program execution was interrupted. The trace analyzer should not rely on the preferred exception return address for inferring exactly which instructions were executed. An imprecise Debug halt exception can only occur under direct control of a debugger, usually by controlling EDRCR.CBRRQ.

</div>

</div>

**D4.3.5.2.2 ETE defined exceptions**

<div class="documents-inline-definition-list">

R <sub>MZJTJ</sub>  
<div id="mzjtj">

In addition to the Arm Architectural exceptions, the ETE specifies the following Exceptional occurrences that are traced using *Exception elements*:

- PE Reset, which indicates that a PE Warm reset has occurred.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NRJGC</sub>  
<div id="nrjgc">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-5-P0-element?lang=en#tbl_mdtbl_perete" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-5-P0-element?lang=en#tbl_mdtbl_perete">Table D4-5</a> defines the preferred exception return address for each exception type for ETE defined exceptions.

<div>

| Exception type | Preferred exception return address |
|----------------|------------------------------------|
| PE Reset       | <span class="small">UNKNOWN</span> |

Table D4-5 Preferred exception return address for ETE defined exceptions

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JRNYF</sub>  
<div id="jrnyf">

When a PE Reset occurs, the preferred exception return address and context are <span class="small">UNKNOWN</span>. Therefore for an *Exception element* indicating a PE Reset the preferred exception return address and context are <span class="small">UNKNOWN</span>. No instruction execution is indicated between the previous *P0 element* and the *Exception element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QJYYZ</sub>  
<div id="qjyyz">

When an *Exception element* indicating a PE Reset occurs:

- The target address and target context of the previous *P0 element* might be <span class="small">UNKNOWN</span>.

- If there are no *P0 elements* between a *Trace On element* and the *Exception element*, then the initial address and context after the previous *Trace On element* might be <span class="small">UNKNOWN</span>.

</div>

</div>

**D4.3.5.2.3 <span class="small">IMPLEMENTATION DEFINED</span> exceptions**

<div class="documents-inline-definition-list">

R <sub>ZVYQW</sub>  
<div id="zvyqw">

ETE defines some exception types which are <span class="small">IMPLEMENTATION DEFINED</span>, including but not limited to:

- ECC error correction.

- Generic replay of program execution.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XHFLL</sub>  
<div id="xhfll">

The use of the <span class="small">IMPLEMENTATION DEFINED</span> exceptions is optional and <span class="small">IMPLEMENTATION DEFINED</span>. <span class="small">IMPLEMENTATION DEFINED</span> exceptions are not required to be traced but are intended to be used to simplify tracing of certain microarchitectural situations.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DFLDJ</sub>  
<div id="dfldj">

In general, the preferred exception return address is the address of the instruction after the last executed instruction, before the exception occurs.

</div>

</div>

###### D4.3.5.3 Source Address element

<div class="documents-inline-definition-list">

I <sub>DJTGL</sub>  
<div id="djtgl">

The *Source Address element* indicates execution up to and including a provided *P0 instruction* address, and indicates the *P0 instruction* is taken. All *P0 instructions* except the final *P0 instruction* are not taken, which means that explicit N *Atom elements* are not required to be traced for those *P0 instructions*. A *Source Address element* indicates both of the following for the final *P0 instruction*:

- The instruction set.

- The virtual address of the instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HVVRK</sub>  
<div id="hvvrk">

The instruction set for a *Source Address element* is one of the following:

- AArch64 A64.

- AArch32 A32.

- AArch32 T32.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WTRBB</sub>  
<div id="wtrbb">

A *Source Address element* is a *P0 element*.

</div>

</div>

###### D4.3.5.4 Q element

<div class="documents-inline-definition-list">

R <sub>JRFYT</sub>  
<div id="jrfyt">

A *Q element* belongs to the *P0 element* group in the instruction trace element stream, and must be explicitly resolved or canceled.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XPNWS</sub>  
<div id="xpnws">

A *Q element* can optionally include a number, M. The number is a count of the instructions that are executed since the most recent *P0 element*, which might be a *Q element*. If it does not include a count of instructions, then the number of instructions that are executed since the most recent *P0 element* is <span class="small">UNKNOWN</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XWBMW</sub>  
<div id="xwbmw">

The trace unit generates *Q elements* in the program order in which they occur, and the trace protocol encode and decode process maintains this order.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JBYXC</sub>  
<div id="jbyxc">

A *Q element* does not imply Exceptional occurrences.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KPNGG</sub>  
<div id="kpngg">

When a *Q element* implies an Exception return instruction which is taken, that instruction is the last instruction that is implied by the *Q element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YRLJR</sub>  
<div id="yrljr">

When a *Q element* implies an executed `ISB` instruction, this is the last instruction implied by the *Q element* if execution continues from a new context after the `ISB`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LZLDH</sub>  
<div id="lzldh">

When execution continues from a new context after a *Q element* is generated, the trace unit generates a *Context element* after the *Q element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BTNZC</sub>  
<div id="btnzc">

The *Context element* might be generated before or after the *Target Address element* that is also required after the *Q element*.

If a context change occurs at a point that is not a Context synchronization event, then the last instruction that is implied by a *Q element* must be the last instruction that is executed with the old context. The trace unit can then generate a *Context element* after the *Q element* to indicate the new context.

</div>

</div>
