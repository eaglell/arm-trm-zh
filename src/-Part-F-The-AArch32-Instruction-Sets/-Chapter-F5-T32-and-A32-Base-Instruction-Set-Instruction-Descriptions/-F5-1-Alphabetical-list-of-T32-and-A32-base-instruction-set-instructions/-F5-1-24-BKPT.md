##### ​F5.1.24 BKPT

##### F5.1.24 BKPT

Breakpoint causes a Breakpoint Instruction exception.

Breakpoint is always unconditional, even when inside an IT block.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-24-BKPT?lang=en#isa_bkpt_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-24-BKPT?lang=en#isa_bkpt_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-24-BKPT?lang=en#isa_bkpt_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-24-BKPT?lang=en#isa_bkpt_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed899c7?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed899c7" />

</div>

###### Encoding

<div>

    BKPT{<q>}  {#}<imm>

</div>

###### Decode for this encoding

<div>

    let imm16 : bits(16) = imm12::imm4;
    if cond != ‘1110’ then UnpredictableProcedure(); end;  // BKPT must be encoded with AL condition

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `cond != '1110'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes unconditionally.

- The instruction executes conditionally.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a058?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a058" />

</div>

###### Encoding

<div>

    BKPT{<q>}  {#}<imm>

</div>

###### Decode for this encoding

<div>

    let imm16 : bits(16) = ZeroExtend{16}(imm8);

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<q\>  
<a href="" id="isa_bkpt_qw_option__5">​</a> <a href="" id="isa_bkpt_qn_option__3">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. A `BKPT` instruction must be unconditional.

<!-- -->

\<imm\>  
<a href="" id="isa_bkpt_imm12_imm4__2">​</a>

For the “A1” variant: is a 16-bit unsigned immediate, in the range 0 to 65535, encoded in the “imm12:imm4” field. This value:

- Is recorded in the Comment field of ESR_ELx.ISS if the Software Breakpoint Instruction exception is taken to an exception level that is using AArch64.
- Is ignored otherwise.

<a href="" id="isa_bkpt_imm__126">​</a>

For the “T1” variant: is a 8-bit unsigned immediate, in the range 0 to 255, encoded in the “imm8” field. This value:

- Is recorded in the Comment field of ESR_ELx.ISS if the Software Breakpoint Instruction exception is taken to an exception level that is using AArch64.
- Is ignored otherwise.

###### Operation

<div>

    EncodingSpecificOperations();
    AArch32_SoftwareBreakpoint(imm16);

</div>
