##### ​D4.5.7 Visibility of the PE
operation

##### D4.5.7 Visibility of the PE operation

<div class="documents-inline-definition-list">

I <sub>BMPFH</sub>  
<div id="bmpfh">

This section describes the ability of the trace unit to trace the execution of the operation of the PE.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QCFMC</sub>  
<div id="qcfmc">

When the trace unit performs indirect reads of PE System registers, the trace unit complies with the rules associated with Context synchronization events.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QHTYC</sub>  
<div id="qhtyc">

When the trace unit performs indirect reads of PE System registers, the trace unit complies with the rules associated with the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb"><code>TSB CSYNC</code></a> instruction as defined in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension?lang=en#trbe_specification" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension?lang=en#trbe_specification">The Trace Buffer Extension</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QCFSS</sub>  
<div id="qcfss">

When instructions are executed outside of any Trace Prohibited region, the trace unit observes the execution.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CDNKX</sub>  
<div id="cdnkx">

When observable instructions are executed, the trace unit observes all execution before a PE Context synchronization event occurs, as defined in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension?lang=en#trbe_specification" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension?lang=en#trbe_specification">The Trace Buffer Extension</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QMBKJ</sub>  
<div id="qmbkj">

When an Exceptional occurrence occurs outside of any Trace Prohibited region, the trace unit observes the *Exceptional occurrence*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XBJFP</sub>  
<div id="xbjfp">

Executing a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb"><code>TSB CSYNC</code></a> instruction generates a Trace synchronization event as defined in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension?lang=en#trbe_specification" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension?lang=en#trbe_specification">The Trace Buffer Extension</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FCBLJ</sub>  
<div id="fcblj">

When a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb"><code>TSB CSYNC</code></a> instruction is executed in a Trace Prohibited region, the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb"><code>TSB CSYNC</code></a> instruction does not become microarchitecturally-finished until the resources are in the Paused state or the trace unit is in the Idle or Stable state.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JYJDZ</sub>  
<div id="jyjdz">

After a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb"><code>TSB CSYNC</code></a> instruction executed inside a Trace Prohibited region generates a Trace synchronization event, the Trace synchronization event is microarchitecturally-finished when the *trace operation* has microarchitecturally-finished for every instruction before the Context synchronization event before the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb"><code>TSB CSYNC</code></a> instruction that generated the Trace synchronization event.

For more details on the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb"><code>TSB CSYNC</code></a> instruction, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-1-Trace-Synchronization-event?lang=en#mrvpt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-1-Trace-Synchronization-event?lang=en#mrvpt">R<sub>MRVPT</sub></a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XLVQM</sub>  
<div id="xlvqm">

When a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb"><code>TSB CSYNC</code></a> instruction executed in a Trace Prohibited region becomes microarchitecturally-finished, the trace unit generates no more trace until the PE leaves the Trace Prohibited region.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CZLXW</sub>  
<div id="czlxw">

When a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb"><code>TSB CSYNC</code></a> is executed in a Trace Prohibited region, the rules around generation of a trace flush and requiring no more trace to be generated in the Trace Prohibited region mean that only whole trace packets are output, and the last byte output is the end of a packet.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GSXJJ</sub>  
<div id="gsxjj">

These rules ensure that no new trace is generated and allows various System registers to be changed, such as those controlling the Trace Buffer Extension, without the risk of any trace being generated while those registers are being changed.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XRWPV</sub>  
<div id="xrwpv">

When the trace unit becomes enabled in a Trace Prohibited region, the trace unit generates no trace until the PE leaves the Trace Prohibited region.

> #### Note
>
> This ensures that no trace is generated until the PE leaves the Trace Prohibited region, and therefore allows various System registers to be changed, such as those controlling the Trace Buffer Extension, without the risk of any trace being generated while those registers are being changed.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KXDDS</sub>  
<div id="kxdds">

The trace operation as defined in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension?lang=en#trbe_specification" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension?lang=en#trbe_specification">The Trace Buffer Extension</a> can be split into operations that are performed by one of the following:

- The PE.

- The ETE trace unit.

- The trace buffer.

The operation of the trace unit is defined by the *ETE trace operation*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RFJQN</sub>  
<div id="rfjqn">

If the Trace Buffer Unit is implemented and enabled, when a Trace synchronization event occurs, and after all of the trace byte stream generated by the trace unit is flushed to the trace buffer, the Trace synchronization event completes.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CNJYL</sub>  
<div id="cnjyl">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-7-Visibility-of-the-PE-operation?lang=en#tbl_mdtbl_order_labels" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-7-Visibility-of-the-PE-operation?lang=en#tbl_mdtbl_order_labels">Table D4-22</a> describes the labels used in the ordering diagrams present in this Chapter.

<div>

| Notation | Name                        | Description                                                                                                                                                                            |
|----------|-----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| po       | program-order               | *head* is in program order after *tail*.                                                                                                                                               |
| rf       | Reads-from                  | *tail* Reads-from *head*.                                                                                                                                                              |
| co       | Coherence-after             | *head* is Coherence-after *tail*.                                                                                                                                                      |
| fr       | from-read                   | As *co*, except that the operation at *head* is a read.                                                                                                                                |
| ob       | Observed-by                 | *tail* is Observed-by *head*. Only applies for different Observers.                                                                                                                    |
| tb       | traced-by                   | *head* is the *trace operation* for the instruction at *tail*.                                                                                                                         |
| gb       | generated by                | *head* is an operation generated by the instruction at *tail*.                                                                                                                         |
| seo      | speculative execution-order | The PE speculated that the instruction at *head* was executed after *tail*, but the instruction was later Canceled. An *seo* arrow might be paired with a *can* arrow that shows this. |
| can      | canceled                    | The instruction at *tail* was Canceled when the instruction at *head* was resolved.                                                                                                    |

Table D4-22 Labels for ordering diagrams

</div>

</div>

</div>

###### D4.5.7.1 ETE trace operation

<div class="documents-inline-definition-list">

R <sub>YCJXC</sub>  
<div id="ycjxc">

Each instruction has all of the following state information:

- PC.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.T.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.EL.

- The Security state.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-33-CONTEXTIDR-EL1--Context-ID-Register--EL1-?lang=en#reg_aarch64_contextidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-33-CONTEXTIDR-EL1--Context-ID-Register--EL1-?lang=en#reg_aarch64_contextidr_el1">CONTEXTIDR_EL1</a>.PROCID.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2">CONTEXTIDR_EL2</a>.PROCID.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-73-TRFCR-EL1--Trace-Filter-Control-Register--EL1-?lang=en#reg_aarch64_trfcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-73-TRFCR-EL1--Trace-Filter-Control-Register--EL1-?lang=en#reg_aarch64_trfcr_el1">TRFCR_EL1</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-74-TRFCR-EL2--Trace-Filter-Control-Register--EL2-?lang=en#reg_aarch64_trfcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-74-TRFCR-EL2--Trace-Filter-Control-Register--EL2-?lang=en#reg_aarch64_trfcr_el2">TRFCR_EL2</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3">MDCR_EL3</a>.STE.

- TxNestingLevel.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GCLMS</sub>  
<div id="gclms">

The trace information generated contains *Address information* in *Target Address elements*, *Source Address elements*, *Exception elements*, and *Q elements*. The *Address information* contains:

- The virtual address of an instruction.

- The instruction set, known as the sub_isa.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JTLPL</sub>  
<div id="jtlpl">

The trace information generated contains *Context information* in *Context elements*. The *Context information* contains:

- The current Security state.

- The current Exception level.

- The current Execution state.

- The current Context identifier, as stored in CONTEXTIDR_EL1.PROCID.

- The current Virtual context identifier, as stored in CONTEXTIDR_EL2.PROCID.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WBCRN</sub>  
<div id="wbcrn">

When an instruction is executed and all the trace elements for the instruction have been generated, the trace operation for the instruction is complete.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WXNXB</sub>  
<div id="wxnxb">

Trace elements generated for an instruction might include:

- Global timestamp elements.

- Cycle count elements.

- Speculation resolution elements.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FKTKY</sub>  
<div id="fktky">

For example, the tracing of PE execution is where:

- Resolved instruction A is executed in program order before a Resolved instruction B.

- t<sub>A</sub> is all the trace elements that are generated due to the tracing of instruction A.

- t<sub>B</sub> is all the trace elements that are generated due to the tracing of instruction B.

- The trace elements for t<sub>A</sub> must be observed before t<sub>B</sub>.

This is shown in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-7-Visibility-of-the-PE-operation?lang=en#fig_mdfig_trace_operation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-7-Visibility-of-the-PE-operation?lang=en#fig_mdfig_trace_operation">Figure D4-11</a>.

<div id="fig_mdfig_trace_operation" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-11 Trace operation</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ff9?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ff9" alt="Trace operation" />

</div>

</div>

</div>

###### D4.5.7.2 Impact on PE behavior

<div class="documents-inline-definition-list">

I <sub>LLKFT</sub>  
<div id="llkft">

The ETE architecture places no requirements on the impact that trace generation has on the functional performance of a PE. Arm expects that trace unit implementations are designed according to the market requirements of the PEs being traced, and according to the trace requirements for those PEs. For some markets and trace requirements, the trace solution might always have some performance impact on the PE and the ETE architecture does not prohibit this.

</div>

</div>

###### D4.5.7.3 Behavior on a PE Warm reset

<div class="documents-inline-definition-list">

R <sub>YYHBF</sub>  
<div id="yyhbf">

A PE Warm reset does not cause a Trace unit reset.

> #### Note
>
> This ensures that tracing is possible through a PE Warm reset.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QBSCX</sub>  
<div id="qbscx">

A PE Warm reset might occur at the same time as a Trace unit reset, however, these are asynchronous and unrelated events.

</div>

</div>

###### D4.5.7.4 Instruction block

<div class="documents-inline-definition-list">

I <sub>TYXHR</sub>  
<div id="tyxhr">

How instructions are executed can vary significantly between PE designs. To allow for these variations the ETE architecture allows some flexibility within the filtering model. Rather than applying the filtering model to individual instructions it is applied to blocks of instructions.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BQTBL</sub>  
<div id="bqtbl">

An instruction block contains one or more instructions.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GDZBX</sub>  
<div id="gdzbx">

An instruction block can contain zero or one *P0 instruction*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CVJQH</sub>  
<div id="cvjqh">

When an instruction block is generated which contains a *P0 instruction*, the instruction block has the *P0 instruction* as the last instruction in the block.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HPJTP</sub>  
<div id="hpjtp">

*Exceptional occurrences* do not occur between instructions in an instruction block.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LDJXZ</sub>  
<div id="ldjxz">

The addresses of the instructions within an instruction block are sequential.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JCQHC</sub>  
<div id="jcqhc">

The number of instructions in a block can vary from block to block and can vary each time the same sequence of instructions are executed.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HRBJG</sub>  
<div id="hrbjg">

For example, the tracing of an instruction block is where:

- Resolved instruction A is executed in program order before a Resolved instruction B.

- t<sub>A</sub> is all the trace elements that are generated due to the tracing of instruction A.

- t<sub>A</sub> is all the trace elements that are generated due to the tracing of instruction B.

This is shown in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-7-Visibility-of-the-PE-operation?lang=en#fig_mdfig_instruction_block_trace_operation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-7-Visibility-of-the-PE-operation?lang=en#fig_mdfig_instruction_block_trace_operation">Figure D4-12</a>.

<div id="fig_mdfig_instruction_block_trace_operation" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-12 Instruction block trace operation</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abcf?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abcf" alt="Instruction block trace operation" />

</div>

</div>

</div>

###### D4.5.7.5 Exposing speculation

<div class="documents-inline-definition-list">

I <sub>DCDNQ</sub>  
<div id="dcdnq">

For some PE microarchitectures, the tracing of execution-order only might not be achievable. The ETE architecture provides the ability to trace speculatively executed instructions.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TRVLX</sub>  
<div id="trvlx">

When speculative instructions are observed, the trace unit indicates whether each instruction is resolved or canceled with a resolve operation or a cancel operation.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PPJSK</sub>  
<div id="ppjsk">

A resolve operation indicates that one or more instructions have, or will be, architecturally executed.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WZBLY</sub>  
<div id="wzbly">

A cancel operation indicates that one or more instructions, although observed by the trace unit, did not architecturally execute.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KQYZB</sub>  
<div id="kqyzb">

There is no requirement to expose any speculation to the trace unit.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DKDHD</sub>  
<div id="dkdhd">

For example, the tracing of speculation execution is where:

- S is executed in speculative execution-order after a Resolved instruction A.

- A is executed in program order before a Resolved instruction B.

- S is not in speculative execution-order after B.

- Q is executed in speculative execution-order after a Resolved instruction B.

This is shown in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-7-Visibility-of-the-PE-operation?lang=en#fig_mdfig_speculation_trace" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-7-Visibility-of-the-PE-operation?lang=en#fig_mdfig_speculation_trace">Figure D4-13</a>.

<div id="fig_mdfig_speculation_trace" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-13 Observation of Speculative Trace operation</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a126?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a126" alt="Observation of Speculative Trace operation" />

</div>

</div>

</div>

###### D4.5.7.6 Trace Prohibited Regions

<div class="documents-inline-definition-list">

I <sub>THCBC</sub>  
<div id="thcbc">

Trace Prohibited regions are instruction address regions or periods of execution by the PE that are not to be traced. Instructions and Exceptional occurrences which are not prohibited are not necessarily traced because the trace unit has a number of trace filtering functions to limit the amount of trace generated to the sections or periods of interest.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RJYNL</sub>  
<div id="rjynl">

An executable program might contain regions of code that are prohibited to trace. These regions might be associated with another Security state, or with the PE entering a privileged mode so that it can execute the instructions that are contained within them.

Tracing might be prohibited while the PE is operating in certain states or modes. For example:

- Non-invasive debug might be prohibited while the PE is in Secure, Realm, or Root state.

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_trf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_trf">FEAT_TRF</a> might prohibit tracing.

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe">FEAT_TRBE</a> might prohibit tracing.

Trace might also become prohibited if, while tracing program execution, an authentication interface changes the currently permitted level of non-invasive debug. For example, if trace is permitted and active while the PE is operating in Secure state, and then the permitted level of non-invasive debug changes from being permitted for Secure state, to not permitted, then trace becomes prohibited.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZPXRJ</sub>  
<div id="zpxrj">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension?lang=en#trbe_specification" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension?lang=en#trbe_specification">The Trace Buffer Extension</a> describes when <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe">FEAT_TRBE</a> prohibits tracing.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HYZLQ</sub>  
<div id="hyzlq">

If an optional authentication interface is implemented, while non-invasive debug is disabled in a Security state other than Non-secure state according to that optional authentication interface and while self-hosted trace is <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D3-AArch64-Self-hosted-Trace/-D3-1-About-self-hosted-trace/-D3-1-2-Register-controls-to-enable-self-hosted-trace?lang=en#sh_trace_disabled" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D3-AArch64-Self-hosted-Trace/-D3-1-About-self-hosted-trace/-D3-1-2-Register-controls-to-enable-self-hosted-trace?lang=en#sh_trace_disabled">disabled</a>, then for execution in that Security state, the PE executes in a Trace Prohibited region.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NVSDD</sub>  
<div id="nvsdd">

An example of an optional authentication interface is the CoreSight Authentication interface. For more information, see the Arm<sup>®</sup> CoreSight™ Architecture Specification (ARM IHI 0029).

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FFVYM</sub>  
<div id="ffvym">

While the PE is executing code from a Trace Prohibited region, the trace unit does not trace instructions or Exceptional occurrences, including PE Resets.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KTMLZ</sub>  
<div id="ktmlz">

While the PE is executing code from a Trace Prohibited region, instruction Address Comparators do not match on any instructions in the Trace Prohibited region.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SZRZR</sub>  
<div id="szrzr">

While cycle counting is enabled and the PE is executing code from a Trace Prohibited region, the cycle counter continues to count.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MCCBH</sub>  
<div id="mccbh">

When the PE leaves a Trace Prohibited region and tracing restarts, the cycle counter includes cycles spent in the Trace Prohibited region in the cycle count.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SDSGK</sub>  
<div id="sdsgk">

The behavior of the resources when entering a Trace Prohibited region is defined in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-3-Behavior-of-the-resources-while-in-the-Paused-state?lang=en#mdsec_pausing_resources" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-3-Behavior-of-the-resources-while-in-the-Paused-state?lang=en#mdsec_pausing_resources">Behavior of the resources while in the Paused state</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VHRGM</sub>  
<div id="vhrgm">

While the PE is executing code from a Trace Prohibited region, the trace unit does not output any trace that might provide information about the execution in the Trace Prohibited region.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JSKLD</sub>  
<div id="jskld">

Examples of information about execution in a Trace Prohibited region that trace might provide are the context of execution, instruction addresses, and the address of the first instruction in the Trace Prohibited region.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MKQWS</sub>  
<div id="mkqws">

The most common cause of an entry into a Trace Prohibited region is an *Exceptional occurrence* or Context synchronization event.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>THBVD</sub>  
<div id="thbvd">

When an *Exceptional occurrence* that must be traced causes the PE to enter a Trace Prohibited region, the trace unit generates an *Exception element* that indicates the exception type.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CKZMR</sub>  
<div id="ckzmr">

When the PE enters a Trace Prohibited region and there are unresolved speculative *P0 elements* remaining in the trace byte stream, when the resolution of the speculative elements is known the trace unit generates the appropriate *Commit elements* or *Cancel elements*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RXMJF</sub>  
<div id="rxmjf">

When the PE leaves a Trace Prohibited region and ViewInst is active, that is, any filtering applied dictates that ViewInst is active, the trace unit generates a *Trace On element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QGFJF</sub>  
<div id="qgfjf">

The purpose of the trace unit generating a *Trace On element* when the PE exits a Trace Prohibited region and ViewInst is active is to indicate to the trace analyzer that there has been a discontinuity in the trace element stream.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JBFTB</sub>  
<div id="jbftb">

If the PE leaves a Trace Prohibited region other than when a Context synchronization event occurs, the Trace Prohibited region is permitted to extend up to the next Context synchronization event. Typically, a PE leaves a Trace Prohibited region through a Context synchronization event, but a PE might leave a Trace Prohibited region when the authentication interface changes, or when moving from a higher Security state to a lower Security state without an exception return.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DMXPF</sub>  
<div id="dmxpf">

If an *Exceptional occurrence* occurs between the PE exiting a Trace Prohibited region and the PE executing the first instruction, the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-54-TRCRSR--Trace-Resources-Status-Register?lang=en#reg_aarch64_trcrsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-54-TRCRSR--Trace-Resources-Status-Register?lang=en#reg_aarch64_trcrsr">TRCRSR</a>.TA is used to determine if the *Exceptional occurrence* is traced.

</div>

</div>

###### D4.5.7.7 Multi-threaded processor

<div class="documents-inline-definition-list">

R <sub>KBZTZ</sub>  
<div id="kbztz">

Processors with multiple threads or PEs have a trace unit for each thread or PE.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KHSWQ</sub>  
<div id="khswq">

The processor might support enabling and disabling of threads, either at PE Reset time or dynamically. The trace units for the threads that are disabled might behave in one of the following ways:

- The trace unit Core power domain is powered down.

- The trace unit Core power domain is held in the trace unit reset state.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RFSNL</sub>  
<div id="rfsnl">

Arm recommends that the trace units for threads that are permanently disabled are not visible: either they are not included, or they are marked as not present in any ROM tables that describe the system.

</div>

</div>

###### D4.5.7.8 Sharing between multiple PEs

<div class="documents-inline-definition-list">

I <sub>TSWXS</sub>  
<div id="tswxs">

Previous Trace architectures have allowed the trace unit to be shared between multiple PEs.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TLJSQ</sub>  
<div id="tljsq">

A trace unit only traces a single PE, that is, it cannot be shared between multiple PEs.

</div>

</div>
