##### ​D4.5.10
Element Generation

##### D4.5.10 Element Generation

###### D4.5.10.1 Trace Info element generation

<div class="documents-inline-definition-list">

R <sub>TFQRM</sub>  
<div id="tfqrm">

When a trace protocol synchronization request is serviced, the trace unit generates a *Trace Info element* to indicate where program execution trace analysis can start. A *Trace Info element* is not required to indicate where *Event element* and *Instrumentation element* analysis can start.

> #### Note
>
> There is no requirement to generate a new *Trace Info element* every time that ViewInst becomes active. This is because, despite the discontinuity in the trace that is caused by the filtering, the programming of the trace remains the same.

</div>

</div>

###### D4.5.10.2 Atom element

<div class="documents-inline-definition-list">

R <sub>XCJGD</sub>  
<div id="xcjgd">

When a *P0 instruction* is taken, the trace unit generates one of the following:

- An E *Atom element*.

- A *Source Address element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SRYKV</sub>  
<div id="srykv">

When a *P0 instruction* is not taken, the trace unit generates one of the following:

- An N *Atom element*.

- Nothing.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TZZRH</sub>  
<div id="tzzrh">

When a *P0 instruction* is not taken and the trace unit does not generate an N *Atom element*, for all future not taken *P0 instructions* until the next taken *P0 instruction* or Exceptional occurrence, the trace unit does not generate an N *Atom element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NZTGQ</sub>  
<div id="nztgq">

When a *P0 instruction* is not taken and the trace unit does not generate an N *Atom element*, when an Exceptional occurrence occurs before the next taken *P0 instruction*, the trace unit generates an *Exception element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FWCQR</sub>  
<div id="fwcqr">

When a *P0 instruction* is not taken and the trace unit does not generate an N *Atom element*, when no Exceptional occurrence occurs before the next taken *P0 instruction*, the trace unit generates a *Source Address element* for the next taken *P0 instruction*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NTMMM</sub>  
<div id="ntmmm">

When a *P0 instruction* is not taken and the trace unit does not generate an N *Atom element*, and the *P0 instruction* is subsequently mispredicted, the trace unit generates a *Source Address element* and does not generate a *Mispredict element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZRYPK</sub>  
<div id="zrypk">

The trace unit generates *Atom elements* in the program order in which they occur, and the trace protocol encode and decode process maintains this order.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TGQNB</sub>  
<div id="tgqnb">

For conditional branch instructions, an E *Atom element* indicates that the instruction passed its condition code check, and an N *Atom element* indicates that the instruction failed its condition code check, although a trace unit might use a *Mispredict element* to modify the *Atom element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BXBNQ</sub>  
<div id="bxbnq">

The trace unit might trace unconditional *P0 instructions* using an E *Atom element* or an N *Atom element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RNYNV</sub>  
<div id="rnynv">

When an unconditional *P0 instruction* is traced using an N *Atom element*, the trace unit generates either a *Mispredict element* or a *Cancel element* to correct the N *Atom element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LMDZV</sub>  
<div id="lmdzv">

When an `ISB` instruction does not pass the condition code check, and the `ISB` instruction does not perform a Context synchronization event, the trace unit treats the `ISB` instruction as a not taken instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NZPLB</sub>  
<div id="nzplb">

When an `ISB` instruction does not pass the condition code check, and the `ISB` instruction performs a Context synchronization event, the trace unit treats the `ISB` instruction as a taken instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CPFBS</sub>  
<div id="cpfbs">

When an `ISB` instruction passes the condition code check, the trace unit treats the `ISB` instruction as a taken instruction.

> #### Note
>
> For an `ISB` instruction, a trace analyzer must not infer the value of the PSTATE condition flags from an *Atom element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QBGXJ</sub>  
<div id="qbgxj">

It is <span class="small">IMPLEMENTATION DEFINED</span> whether the trace unit classifies `WFI`, `WFIT`, `WFE`, and `WFET` instructions as *P0 instructions*. When `WFI`, `WFIT`, `WFE`, and `WFET` are classified as *P0 instructions*, execution of these instructions generates an *Atom element*. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-2-System-behaviors?lang=en#mdsec_pe_low_power" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-2-System-behaviors?lang=en#mdsec_pe_low_power">Low-power state</a> and TRCIDR2.WFXMODE.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HJHHV</sub>  
<div id="hjhhv">

When `WFI`, `WFIT`, `WFE`, and `WFET` instructions are classified as *P0 instructions* and a conditional `WFE` or `WFI` instruction is executed, if the instruction passes its condition code check then an E *Atom element* is generated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BMXDT</sub>  
<div id="bmxdt">

When `WFI`, `WFIT`, `WFE`, and `WFET` instructions are classified as *P0 instructions* and a conditional `WFE` or `WFI` instruction is executed, if the instruction fails its condition code check then either an E *Atom element* or an N *Atom element* is generated.

> #### Note
>
> For a `WFI`, `WFIT`, `WFE`, or `WFET` instruction which is classified as a *P0 instruction*, a trace analyzer must not infer the value of the PSTATE condition flags from an E *Atom element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PZRCT</sub>  
<div id="pzrct">

*P0 instructions* that fail or are predicted to fail their condition code check either generate an Undefined Instruction exception or are executed as a NOP, if the instruction is also <span class="small">UNDEFINED</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YCRVD</sub>  
<div id="ycrvd">

When a *P0 instruction* fails or is predicted to fail its condition code check, and the *P0 instruction* is executed as a NOP, the trace unit generates an N *Atom element* for the *P0 instruction*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TSQGH</sub>  
<div id="tsqgh">

When a *P0 instruction* fails or is predicted to fail its condition code check, and the *P0 instruction* generates an Undefined Instruction exception, the trace unit does not generate an *Atom element* for the instruction and generates an *Exception element* instead. The preferred exception return address for the generated *Exception element* is the <span class="small">UNDEFINED</span> instruction, which indicates that the instruction did not execute.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NQPPX</sub>  
<div id="nqppx">

The trace unit generates all *Atom elements* speculatively, and explicitly resolves or cancels each *Atom element* by generating *Commit elements* or *Cancel elements*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NGJYB</sub>  
<div id="ngjyb">

A trace analyzer can infer execution from an *Atom element*, but only after the *Atom element* has been resolved by a *Commit element*.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>MFDNZ</sub>  
<div id="mfdnz">

For taken direct *P0 instructions*, a trace analyzer must infer the target address and instruction set of the instruction from the opcode in the program image.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>TJSRY</sub>  
<div id="tjsry">

If a taken direct *P0 instruction* is from a branch broadcasting region, the trace analyzer does not need to infer the target address and instruction set because this is explicitly traced using a *Target Address element*.

</div>

</div>

###### D4.5.10.3 Exception element

<div class="documents-inline-definition-list">

R <sub>QHRVX</sub>  
<div id="qhrvx">

When an Exceptional occurrence occurs, if the Exceptional occurrence is required to be traced, the trace unit generates an *Exception element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LYYMG</sub>  
<div id="lyymg">

The trace unit generates *Exception elements* in program order relative to other *P0 elements*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PCMYT</sub>  
<div id="pcmyt">

To be consistent with the rules for generating *Target Address elements*, under the following scenarios the trace unit must generate a *Target Address element* before an *Exception element*, unless the *Target Address element* would be removed due to a return stack match:

- The Exceptional occurrence is taken from the target of a taken indirect *P0 instruction*.

- The Exceptional occurrence is taken from the target of a taken direct *P0 instruction* in a branch broadcasting region.

- The Exceptional occurrence is taken from the target of another *Exception element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XGXKK</sub>  
<div id="xgxkk">

When an Exceptional occurrence occurs, if the *Context information* changes at the target of the *P0 element* preceding the Exceptional occurrence, then the trace unit generates a *Context element* before the *Exception element*. The *Context element* provides *Context information* about the address and context where the Exceptional occurrence was taken from.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CMRCN</sub>  
<div id="cmrcn">

An invalid address is one where bits \[63:P\] are not all zeros or all ones, where P is defined as one of the following:

- When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3">FEAT_LVA3</a> is implemented, 56.

- When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva">FEAT_LVA</a> is implemented, 52.

- Otherwise, 48.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RJCBT</sub>  
<div id="rjcbt">

When the PE attempts to execute an instruction at an invalid address and the trace unit generates an *Exception element*, the preferred exception return address in the *Exception element* indicates one of the following:

- The full 64-bit invalid address.

- Any other invalid address, with address bits \[P-1:0\] the same as the full invalid address.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GYJKB</sub>  
<div id="gyjkb">

When a branch to an invalid address occurs and an *Exception element* is generated for an exception taken from that invalid address, Arm recommends that the preferred exception return address in the *Exception element* is the same as the invalid address indicated by the *Target Address* element for the branch.

</div>

</div>

###### D4.5.10.4 Source address element

<div class="documents-inline-definition-list">

R <sub>DCHPQ</sub>  
<div id="dchpq">

When a *P0 instruction* which must be traced is not taken and the trace unit does not generate an N *Atom element*, then when a subsequent *P0 instruction* is taken, the trace unit generates a *Source Address element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KDTRV</sub>  
<div id="kdtrv">

A trace unit can generate a *Source Address element* to imply that at least one instruction has been executed, including a taken *P0 instruction*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WVBQW</sub>  
<div id="wvbqw">

When the trace unit generates a *Source Address element* to imply that a taken *P0 instruction* has been executed, the address associated with the *Source Address element* is the virtual address of the taken *P0 instruction*.

</div>

</div>

###### D4.5.10.5 Q element

<div class="documents-inline-definition-list">

R <sub>FZTZP</sub>  
<div id="fztzp">

A trace unit can generate a *Q element* to imply that at least one instruction has been executed, possibly including *P0 instructions*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WHLPS</sub>  
<div id="whlps">

When a *Q element* is generated, the trace unit generates a *Target Address element* that indicates where execution is to continue after all the instructions that are implied by the *Q element* have been executed.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MNWCK</sub>  
<div id="mnwck">

When a *Q element* is generated and the last instruction implied by the *Q element* is a *P0 instruction*, the trace unit generates a *Target Address element* that indicates the target of the *P0 instruction*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BJLRS</sub>  
<div id="bjlrs">

When a *Q element* is generated and the last instruction implied by the *Q element* is not a *P0 instruction*, the trace unit generates a *Target Address element* that indicates the instruction address immediately following the last instruction that is implied by the *Q element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FPHFM</sub>  
<div id="fphfm">

When the PE leaves a region where *Q elements* are permitted, either by a *P0 instruction* or by sequential execution out of the region, and a *Q element* implies the execution of the last instruction in the region, the *Q element* does not imply any more instructions after the last instruction in the region.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DTWYZ</sub>  
<div id="dtwyz">

When the PE enters a region where *Q elements* are permitted, either by a *P0 instruction* or by an Exceptional occurrence, the trace unit traces the *P0 instruction* or Exceptional occurrence using elements other than *Q elements*.

> #### Note
>
> Although the trace unit does not trace with *Q elements* a *P0 instruction* or Exceptional occurrence that causes the PE to enter a region where *Q elements* are permitted, any subsequent instructions in the region where *Q elements* are permitted might be traced using *Q elements*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YRZWY</sub>  
<div id="yrzwy">

When the PE enters by sequential execution a region where *Q elements* are permitted, any instructions that are executed since the last *P0 element* outside the permitted region might be traced using a *Q element*. These instructions can always be inferred unambiguously from the *Q element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SJSGX</sub>  
<div id="sjsgx">

When the PE enters by sequential execution a region where *Q elements* are permitted, and *P0 instructions* executed since the last *P0 element* outside the permitted region are traced by a *Q element*, the *Q element* does not indicate execution of any *P0 instructions* outside the permitted region.

</div>

</div>

###### D4.5.10.6 Event element

<div class="documents-inline-definition-list">

R <sub>WJPTB</sub>  
<div id="wjptb">

The trace unit generates *Event elements* independently of ViewInst.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KKLYB</sub>  
<div id="kklyb">

While TRCEVENTCTL1R.INSTEN\<n\> is 1 and the resource event selected by TRCEVENTCTL0R.EVENT\<n\> is active, while trace generation is operative, the trace unit generates an *Event element* \<n\> on each PE clock cycle.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SPYTT</sub>  
<div id="spytt">

When an *Event element* is generated between two *P0 elements* or at the same time as a *P0 element* that follows another, the trace unit inserts the *Event element* after the first *P0 element* but before the *P0 element* that is an <span class="small">IMPLEMENTATION DEFINED</span> number of *P0 elements* after the first *P0 element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XLJKP</sub>  
<div id="xljkp">

Arm recommends that the <span class="small">IMPLEMENTATION DEFINED</span> number of *P0 elements* is less than or equal to the number of *P0 elements* the PE can process simultaneously.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SHYMY</sub>  
<div id="shymy">

While trace generation is inoperative due to a trace unit buffer overflow, when a programmed *ETEEvent* \<n\> occurs, the trace unit generates at least one *Event element* \<n\> before it generates the *Overflow element* corresponding to the trace unit buffer overflow.

</div>

</div>

###### D4.5.10.7 Cancel element generation

<div class="documents-inline-definition-list">

R <sub>HYCXR</sub>  
<div id="hycxr">

When one or more *P0 elements* are canceled, the trace unit generates a *Cancel element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GKDYR</sub>  
<div id="gkdyr">

The trace unit generates *Cancel elements* in execution order relative to *P0 elements*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KDTVX</sub>  
<div id="kdtvx">

When a *Cancel element* causes execution to return to a point in the program flow that is not adjacent to a *P0 instruction*, the trace unit generates an *Exception element* that indicates which instructions were executed up to that point in the program flow before it generates any *P0 elements*.

</div>

</div>

###### D4.5.10.8 Commit element generation

<div class="documents-inline-definition-list">

R <sub>QNLYJ</sub>  
<div id="qnlyj">

When one or more traced *P0 elements* are resolved for execution, the trace unit generates a *Commit element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MDSCN</sub>  
<div id="mdscn">

An *Atom element* might be corrected using a *Mispredict element* after it has been resolved.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MNXTW</sub>  
<div id="mnxtw">

The trace unit never generates more speculative *P0 elements* than the maximum speculation depth of the trace unit.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XXFBC</sub>  
<div id="xxfbc">

When trace generation becomes inoperative due to the trace unit being disabled, the trace unit outputs any *Commit elements* which have not been output.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BNLZT</sub>  
<div id="bnlzt">

If cycle counting is enabled some *Commit elements* have *Cycle Count elements* associated with them, that provide counts of processor clock cycles. The cycle count values given in *Cycle Count elements* can be used to obtain a cumulative count.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZHWDD</sub>  
<div id="zhwdd">

*Commit elements* with associated *Cycle Count elements* cannot be merged with later *Commit elements*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PSFTD</sub>  
<div id="psftd">

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-7-Temporal-elements?lang=en#mdsec_cycle_count_element_link" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-7-Temporal-elements?lang=en#mdsec_cycle_count_element_link">Cycle Count element</a>.

</div>

</div>

###### D4.5.10.9 Context element

<div class="documents-inline-definition-list">

R <sub>BDFDQ</sub>  
<div id="bdfdq">

The trace unit generates a *Context element* in the following situations:

- While tracing is active, when any of the *Context information* changes, before any *P0 element* which indicates execution from the new context.

- After a *Trace Info element* is generated due to a non-periodic trace protocol synchronization request, and before any *P0 element*.

- After a *Trace Info element* is generated due to a periodic trace protocol synchronization request.

- When mis-speculation results in an incorrect *Context element* being output, before any *P0 element* which indicates execution from the correct context.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JNXJT</sub>  
<div id="jnxjt">

While Virtual context identifier tracing is enabled and TRFCR_EL2.CX disallows the tracing of the Virtual context identifier, when the trace unit generates a *Context element*, the Virtual context identifier in the *Context element* has the value `0x0`.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TBJPL</sub>  
<div id="tbjpl">

A *Context element* might also be output at other points, which might include after all Context synchronization events, or at any other point at which the *Context information* changes.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MKKZN</sub>  
<div id="mkkzn">

If the highest implemented Exception level is using AArch64, the Context identifier value is the value of CONTEXTIDR_EL1.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WXVHT</sub>  
<div id="wxvht">

Some of the *Context information* might change at points other than at Context synchronization events. These changes occur when system instructions are used to change a piece of *Context information*, including:

- Writes to the current CONTEXTIDR_EL1.

- Writes to the CONTEXTIDR_EL2.

- Changes from a higher Security state to a lower Security state without using an exception return.

- Changes in Exception level other than due to an exception or an exception return.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HXNXF</sub>  
<div id="hxnxf">

When a System instruction writes to a System register and the *Context information* changes, the trace unit generates a *Context element* containing the new context value, after the *P0 element* prior to the System instruction but before the *P0 element* following a Context synchronization event after the System instruction.

> #### Note
>
> If the *Context element* is output before the first *P0 element* after the System instruction, this might imply that some instructions before the System instruction were executed with the new context. This is acceptable because the code which changes the context is usually executed in a state where it does not matter whether the old or new context values are used.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WTSTB</sub>  
<div id="wtstb">

If the PE takes an exception after performing a write to a System register that changes the context, but a *P0 element* has not been generated since the write, then a *Context element* indicating the new context is not required to be output before the *Exception element*. This is because no instructions or Exceptional occurrences are indicated to have been executed from the new context. A *Context element* indicating the new context must be generated after the *Exception element* if the Exceptional occurrence is a Context synchronization event. If the Exceptional occurrence changes the context, then the *Context element* must indicate the new context. This might happen if, for example, the Security state changes.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HTYGF</sub>  
<div id="htygf">

When a PE reset occurs, until the relevant PE registers are updated, the trace unit traces the Context identifier and Virtual context identifier as zero.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KTPVJ</sub>  
<div id="ktpvj">

A trace unit is not required to generate a *Context element* if tracing becomes inactive before any instructions are executed in the new context.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QWSVJ</sub>  
<div id="qwsvj">

Additional *Context elements* might be output by a trace unit in some scenarios, but these must only be output where they do not affect the analysis of the trace element stream. Such a scenario might include when a change in the *Context information* is incorrectly speculated and a subsequent *Context element* corrects the value of a previous incorrect *Context element*. Arm recommends that the generation of additional unnecessary *Context elements* is minimized to ensure trace bandwidth is minimized.

</div>

</div>

###### D4.5.10.10 Target Address element

<div class="documents-inline-definition-list">

R <sub>HLRZJ</sub>  
<div id="hlrzj">

When the trace analyzer cannot infer the address or instruction set from the trace, the trace unit generates a *Target Address element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FRTGM</sub>  
<div id="frtgm">

Occasions when the trace analyzer might not be able to infer the address or instruction set from previous trace include:

- At the target of an indirect *P0 instruction* which is taken.

- At the target of a direct *P0 instruction* which is taken in a branch broadcasting region, see TRCBBCTLR for more information.

- At the target of an Exceptional occurrence.

- When mis-speculation occurs and the address cannot be inferred.

- After a *Q element* is generated.

<!-- -->

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZRYSN</sub>  
<div id="zrysn">

When the trace analyzer cannot infer the address or instruction set from the trace, the trace unit generates the resulting *Target Address element* before the next *P0 element*, unless any of the following are true:

- The *Target Address element* can be omitted because of a return stack match.

- Tracing is inactive at the target of the *P0 instruction* or Exceptional occurrence.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RGPTK</sub>  
<div id="rgptk">

When non-periodic trace protocol synchronization occurs, the trace unit generates a *Target Address element* after the *Trace Info element* and *Trace On element* corresponding to the non-periodic trace protocol synchronization, and before the next *P0 element* is generated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MDTYL</sub>  
<div id="mdtyl">

When periodic trace protocol synchronization occurs, after the corresponding *Trace Info element* has been generated, the trace unit generates a *Target Address element* containing the address of the target of the most recent *P0 element* before the *Target Address element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YMLXQ</sub>  
<div id="ymlxq">

When non-periodic trace protocol synchronization occurs, the *Target Address element* does not need to indicate the target of the most recent *P0 element*, since tracing might not become active at the target of a *P0 element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GBMWG</sub>  
<div id="gbmwg">

When periodic trace protocol synchronization occurs, the *Target Address element* needs to indicate the target of the most recent *P0 element*, since tracing is continuing from that *P0 element*. Furthermore, the *Target Address element* might indicate the target of a *P0 element* from before the *Trace Info element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QCSJJ</sub>  
<div id="qcsjj">

When a *Trace On element* is generated, the trace unit generates a *Target Address element* before the next *P0 element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DTQDH</sub>  
<div id="dtqdh">

Typically, a *Target Address element* is required after an *Exception element* to indicate the target of the Exceptional occurrence, since a trace analyzer is not usually able to infer the target of an Exceptional occurrence.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YHQGL</sub>  
<div id="yhqgl">

In some scenarios, an *Exception element* might be generated in the trace where the Exceptional occurrence target address is the next sequential instruction from the last instruction before the Exceptional occurrence. This behavior depends on many factors and might only occur for <span class="small">IMPLEMENTATION DEFINED</span> Exceptional occurrences. If an Exceptional occurrence is taken to the next sequential instruction, the trace unit is not required to output a *Target Address element* indicating the target address of the Exceptional occurrence because this can be inferred from the previous execution.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GVZJZ</sub>  
<div id="gvzjz">

A trace analyzer needs both a *Target Address element* and a *Context element* before it can determine the instruction set in use, because the *Target Address element* provides the instruction set and the *Context element* provides information on which Execution state the PE is in.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RHDMW</sub>  
<div id="rhdmw">

When a change of instruction set occurs that switches between AArch32 state and AArch64 state, the trace unit generates a *Context element* indicating the new state.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KZXQW</sub>  
<div id="kzxqw">

An invalid address is one where bits \[63:P\] are not all zeros or all ones, where P is defined as one of the following:

- When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3">FEAT_LVA3</a> is implemented, 56.

- When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva">FEAT_LVA</a> is implemented, 52.

- Otherwise, 48.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VWVWR</sub>  
<div id="vwvwr">

When the PE attempts to execute an instruction at an invalid address and the trace unit generates a *Target Address element*, the *Target Address element* indicates one of the following:

- The full 64-bit invalid address.

- Any other invalid address, with address bits \[P-1:0\] the same as the full invalid address.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YJYFM</sub>  
<div id="yjyfm">

When a branch to an invalid address occurs and an *Exception element* is generated for an exception taken from that invalid address, Arm recommends that the preferred exception return address in the *Exception element* is the same as the invalid address indicated by the *Target Address* element for the branch.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SBCPK</sub>  
<div id="sbcpk">

While tagged addresses are in use, the virtual address in the trace element stream does not include the tag and is the PC value, that is, depending on the state of the PE at the address, bits\[63:56\] are one of the following:

- The sign-extension of bit\[55\].

- Zero.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YGGGK</sub>  
<div id="ygggk">

The Translation Control Registers, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>, contain the TBI field for controlling whether to ignore the top byte of an address. If the current TBI field is changed from 0 to 1, and before the next Context synchronization event the PE takes an exception because of an invalid top address byte, the branch target address to the invalid address or the preferred exception return address of the *Exception element* might not contain the full invalid address and might contain the address with the top byte masked. Furthermore, the branch target address might be the invalid address and therefore might be different from the preferred exception return address. Trace analysis tools must be aware that if a branch target address is substantially different from a preferred exception return address which follows, then there might have been a change in the TBI field which caused this large change in address.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HHKGB</sub>  
<div id="hhkgb">

When a pointer authentication check fails and an exception is taken from the resulting invalid address, the preferred exception return address is one of the following:

- The full 64-bit invalid address.

- Any other invalid address, with address bits \[P-1:0\] the same as the full invalid address.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CRSTX</sub>  
<div id="crstx">

Arm recommends that when a pointer authentication check fails and an exception is taken from the resulting invalid address, the preferred exception return address is the full 64-bit invalid address.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FSWRC</sub>  
<div id="fswrc">

The bottom bits of an address are ignored, in the following way:

- Bits\[1:0\] of addresses that are used in A64 or A32 instructions are always traced as zero.

- Bit\[0\] of addresses that are used in T32 instructions is always traced as zero.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MDZJL</sub>  
<div id="mdzjl">

Additional *Target Address elements* might be output by a trace unit in some scenarios, but these must only be output where they do not affect the analysis of the trace element stream. These scenarios include, but are not limited to:

- When an instruction address is incorrectly speculated, and a subsequent *Target Address element* corrects the value of a previous incorrect *Target Address element*.

- When an instruction address can be inferred by the trace analyzer, for example for the target of a direct *P0 instruction*, but a *Target Address element* is output anyway with the same address.

Arm recommends that the generation of additional unnecessary *Target Address elements* is minimized to ensure trace bandwidth is minimized.

</div>

</div>

###### D4.5.10.11 Mispredict element

<div class="documents-inline-definition-list">

R <sub>YJCNT</sub>  
<div id="yjcnt">

When the status of the last non-canceled *Atom element* has been changed by the PE, the trace unit generates a *Mispredict element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SCKBZ</sub>  
<div id="sckbz">

The trace unit only generates a *Mispredict element* to change the status of an *Atom element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XYDNP</sub>  
<div id="xydnp">

A trace unit might generate multiple *Mispredict elements* for the same *Atom element*. A trace analyzer must use each *Mispredict element* to determine the final status of the *Atom element*. For example, if an E *Atom element* has two *Mispredict elements*, the first *Mispredict element* indicates the *Atom element* is an N *Atom element* and the second *Mispredict element* indicates it is an E *Atom element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HVWCN</sub>  
<div id="hvwcn">

If a PE mispredicts only the target address of a *P0 element*, then it does not generate a *Mispredict element*.

The trace unit uses a *Target Address element* to correct the mispredicted target address. When analyzing a *Mispredict element*, any *Target Address elements* between the mispredicted *Atom element* and the *Mispredict element* must be discarded.

</div>

</div>

###### D4.5.10.12 Overflow element

<div class="documents-inline-definition-list">

R <sub>HRYKY</sub>  
<div id="hryky">

When a trace unit buffer overflow occurs, after all trace elements that were generated prior to the trace unit buffer overflow are output, the trace unit outputs an *Overflow element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RPSPH</sub>  
<div id="rpsph">

When a trace unit buffer overflow occurs, and the trace unit is disabled after recovering from the trace unit buffer overflow, the trace unit outputs the corresponding *Overflow element* before the trace unit becomes idle.

</div>

</div>

###### D4.5.10.13 Timestamp element

<div class="documents-inline-definition-list">

R <sub>YYWTR</sub>  
<div id="yywtr">

While TRCCONFIGR.TS is 1 and any of the following occur, a timestamp request occurs:

- The timestamp resource event occurs, as controlled by TRCTSCTLR.

- The trace unit generates a *Trace Info element*.

- The trace unit recovers from a trace unit buffer overflow.

- When not in a Trace Prohibited region and a Context synchronization event is caused by any of the following:

  - The PE takes an exception.

  - The PE returns from an exception.

  - An `ISB` instruction is executed.

- A trace unit flush is requested.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CKNFV</sub>  
<div id="cknfv">

While TRCCONFIGR.TS is 1 and when not in a Trace Prohibited region, a timestamp request might occur when any of the following occur but do not cause a Context synchronization event:

- The PE takes an exception.

- The PE returns from an exception.

- An `ISB` instruction is executed.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NGXNQ</sub>  
<div id="ngxnq">

The state of the ViewInst function does not affect whether a timestamp request occurs.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HZSYP</sub>  
<div id="hzsyp">

When a timestamp request occurs and ViewInst is inactive, the timestamp request is permitted to be delayed until after the first of the following occurs:

- A *P0 element* is generated.

- An *Event element* is generated.

- An *Instrumentation element* is generated.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WFXVV</sub>  
<div id="wfxvv">

There is no requirement for a *Timestamp element* to be generated in the trace element stream on each occasion that ViewInst becomes active.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RMSVV</sub>  
<div id="rmsvv">

When a timestamp request occurs and is not ignored, the trace unit generates a *Timestamp element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DWCYP</sub>  
<div id="dwcyp">

When a timestamp request occurs but the trace unit does not have the capacity to generate the *Timestamp element* immediately, then the generation of the *Timestamp element* is delayed until there is capacity.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TQDHQ</sub>  
<div id="tqdhq">

A trace unit might not have the capacity to generate a *Timestamp element* for multiple reasons, including avoiding a trace unit buffer overflow. A delayed *Timestamp element* means that a timestamp value might not be the exact time of the incident that resulted in the timestamp request. A timestamp is only a time indicator inserted in the trace element stream somewhere near the time of the request.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XMJGY</sub>  
<div id="xmjgy">

When a timestamp request occurs while in a Trace Prohibited region, then the generation of the *Timestamp element* is delayed until the PE leaves the Trace Prohibited region.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CWHHW</sub>  
<div id="cwhhw">

When the first timestamp request occurs after trace generation becomes operative, the trace unit delays generation of the corresponding *Timestamp element* until after the trace unit has generated either a *P0 element*, an *Event element*, or an *Instrumentation element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SDPZZ</sub>  
<div id="sdpzz">

This is so that the timestamp value can correspond to the most recent of these elements.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SZNMB</sub>  
<div id="sznmb">

A timestamp request is permitted to be ignored if a previous timestamp request has not yet generated a *Timestamp element*, due to a delay in the generation.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DWFTT</sub>  
<div id="dwftt">

A trace unit might ignore the second request of two successive timestamp requests if all of the following are true:

- The second request is not caused as a result of a trace protocol synchronization request.

- No *P0 elements*, *Event elements*, or *Instrumentation elements* have been generated between the two requests.

- The timestamp value would be the same in both *Timestamp elements*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZMQLT</sub>  
<div id="zmqlt">

While TRCCONFIGR.CCI is 1, each *Timestamp element* contains a cycle count that indicates the number of cycles between the element with which the Timestamp is associated and the most recent *Cycle Count element* before that element.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MWJHD</sub>  
<div id="mwjhd">

The cycle count associated with a *Timestamp element* is different from the *Cycle Count element* in the following ways:

- The cycle count does not affect the cumulative cycle count.

- The cycle count value can be zero.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HTGCM</sub>  
<div id="htgcm">

When the cycle count associated with a *Timestamp element* is zero, this indicates that no cycles passed between the previous *Cycle Count element* and the element with which the *Timestamp element* is associated.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TYVDN</sub>  
<div id="tyvdn">

The cycle count associated with a *Timestamp element* is not a *Cycle Count element*, and therefore has no effect on the cycle counter.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JNSWW</sub>  
<div id="jnsww">

When the trace unit is first enabled, while cycle counting is enabled, when a *Timestamp element* is generated before any *Cycle Count elements*, the *Timestamp element* reports the cycle count as <span class="small">UNKNOWN</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NPYKS</sub>  
<div id="npyks">

When a *Timestamp element* is generated and the cycle counter has exceeded the maximum supported value, the *Timestamp element* reports the cycle count as <span class="small">UNKNOWN</span>.

</div>

</div>

###### D4.5.10.14 Trace On element

<div class="documents-inline-definition-list">

R <sub>LMLSN</sub>  
<div id="lmlsn">

When an instruction block is traced immediately after an instruction block was not traced or a trace unit buffer overflow occurred, the trace unit generates a Trace On element.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GPQZW</sub>  
<div id="gpqzw">

When an *Exception element* indicating a PE reset is traced, the preferred exception return address is <span class="small">UNKNOWN</span>. Any instructions since the most recent unresolved *P0 element* are not traced. If ViewInst was active for these instructions, this is not considered a gap in the trace element stream and a *Trace On element* is not required.

In some scenarios where mis-speculation occurs or instructions are canceled, after *Cancel elements* have been processed there might be *Trace On elements* in the trace element stream even though no trace discontinuity occurred in the architecturally-executed instruction trace. This typically only occurs when the trace is filtered using the ViewInst function, which causes the *Trace On element* to be inserted.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MHFJB</sub>  
<div id="mhfjb">

Trace analyzers must be aware that these additional *Trace On elements* might be traced.

</div>

</div>

###### D4.5.10.15 Cycle Count element

<div class="documents-inline-definition-list">

R <sub>TYNZR</sub>  
<div id="tynzr">

The cycle counter has an <span class="small">IMPLEMENTATION DEFINED</span> size of between 12 and 20 bits, as indicated by TRCIDR2.CCSIZE. The cycle counter therefore supports values from 1 to 2<sup>20</sup>-1.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GWQGS</sub>  
<div id="gwqgs">

While TRCCONFIGR.CCI is 1 and the cycle count is equal to or greater than the value of TRCCCCTLR.THRESHOLD, when a Commit element is generated, a *Cycle Count element* request occurs.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KJXDK</sub>  
<div id="kjxdk">

While TRCCCCTLR.THRESHOLD is programmed with a value less than TRCIDR3.CCITMIN, the generation of *Cycle Count elements* is <span class="small">CONSTRAINED UNPREDICTABLE</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GDTBW</sub>  
<div id="gdtbw">

When a request for a *Cycle Count element* occurs, one of the following occurs:

- The trace unit generates a *Cycle Count element* immediately and before any future *Commit element*.

- The trace unit delays generation of the *Cycle Count element* until after one or more further *Commit elements* have been generated.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TCFRL</sub>  
<div id="tcfrl">

Arm recommends that when a request for a Cycle Count element occurs, the *Cycle Count element* is generated immediately, and that *Cycle Count element* generation is only delayed in rare and non-repetitive circumstances.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BMVKB</sub>  
<div id="bmvkb">

When a *Cycle Count element* is generated, the *Cycle Count element* contains the value of the cycle counter at the time the most recent *Commit element* was generated, and the cycle counter is reset to the number of cycles since the most recent *Commit element* was generated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PFZXK</sub>  
<div id="pfzxk">

A value of 0 indicates that the cycle count value is <span class="small">UNKNOWN</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YVWJW</sub>  
<div id="yvwjw">

When the cycle counter exceeds the maximum supported value, the cycle count value is <span class="small">UNKNOWN</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YFMWB</sub>  
<div id="yfmwb">

When the trace unit becomes enabled, an <span class="small">UNKNOWN</span> cycle count value occurs for the first *Cycle Count element* generated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HQKWH</sub>  
<div id="hqkwh">

When a trace unit buffer overflow occurs, an <span class="small">UNKNOWN</span> cycle count value occurs for the first *Cycle Count element* generated.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PDBDY</sub>  
<div id="pdbdy">

The first *Cycle Count element* after the PE clock has been restarted should have an <span class="small">UNKNOWN</span> cycle count.

</div>

</div>

###### D4.5.10.16 Discard element

<div class="documents-inline-definition-list">

R <sub>WDWGV</sub>  
<div id="wdwgv">

When trace generation becomes inoperative after *P0 elements* have been generated but the trace unit is unable to output the resolution of those *P0 elements*, the trace unit generates a *Discard element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FHQDX</sub>  
<div id="fhqdx">

When trace generation becomes inoperative due to the trace unit becoming disabled, and a *Discard element* is generated, the trace unit outputs the *Discard element* after all other elements.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NSMJF</sub>  
<div id="nsmjf">

When a PE reset occurs after *P0 elements* have been generated but the trace unit is unable to output the resolution of those *P0 elements*, the trace unit generates a *Discard element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SKJSP</sub>  
<div id="skjsp">

A trace unit might not generate a *Discard element* if no *P0 elements* are speculative.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TGXKV</sub>  
<div id="tgxkv">

A trace unit might generate a *Discard element* even if no *P0 elements* are speculative.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CTYFK</sub>  
<div id="ctyfk">

When a *Discard element* is generated, all uncommitted *P0 elements* are discarded, that is, the current speculation depth is set to zero.

</div>

</div>

###### D4.5.10.17 Instrumentation element

<div class="documents-inline-definition-list">

R <sub>STQSN</sub>  
<div id="stqsn">

The Instrumentation element for a first <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys"><code>TRCIT</code></a> instruction is generated before the Instrumentation element for any <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys"><code>TRCIT</code></a> instruction in program order after that first <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys"><code>TRCIT</code></a> instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WYYPN</sub>  
<div id="wyypn">

The Instrumentation element contains the following information:

- The doubleword contained in the `Xt` register parameter of the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys"><code>TRCIT</code></a> instruction.

- The Exception level at which the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys"><code>TRCIT</code></a> instruction was executed.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XWZNW</sub>  
<div id="xwznw">

If Instrumentation tracing is prohibited and tracing is not prohibited, then Arm recommends that the behavior of the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys"><code>TRCIT</code></a> instruction is unaffected by the state of the trace unit.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KGBZX</sub>  
<div id="kgbzx">

The <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys"><code>TRCIT</code></a> instruction is added to the list of instructions that support concurrent modification and execution, to allow live patching of the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys"><code>TRCIT</code></a> instruction. A <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys"><code>TRCIT</code></a> instruction is only permitted to be modified to be a `NOP` instruction or another encoding of the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys"><code>TRCIT</code></a> instruction. Only a `NOP` instruction or a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys"><code>TRCIT</code></a> instruction is permitted to be modified to be a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys"><code>TRCIT</code></a> instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SRSGF</sub>  
<div id="srsgf">

The architecture guarantees that for `NOP` and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-487-TRCIT?lang=en#isa_trcit_sys"><code>TRCIT</code></a> instructions, after modification of the instruction, behavior is consistent with execution of either:

- The instruction originally fetched.

- A fetch of the modified instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LGWQF</sub>  
<div id="lgwqf">

Each Instrumentation element generates an Instrumentation packet.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BXHZM</sub>  
<div id="bxhzm">

When non-periodic trace protocol synchronization occurs, the trace unit generates an Alignment Synchronization packet before any Instrumentation packet. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-2-Trace-protocol-synchronization?lang=en#ttljc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-2-Trace-protocol-synchronization?lang=en#ttljc">R<sub>TTLJC</sub></a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YWJZW</sub>  
<div id="ywjzw">

There are no requirements on the order between Instrumentation packets and other ETE packets, except for the requirements around an Alignment Synchronization packet and the requirements for ordering Timestamp packets and Timestamp Marker packets.

</div>

</div>
