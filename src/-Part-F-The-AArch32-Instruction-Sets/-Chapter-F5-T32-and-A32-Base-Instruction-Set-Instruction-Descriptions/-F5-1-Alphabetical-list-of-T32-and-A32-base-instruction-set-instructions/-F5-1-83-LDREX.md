##### ​F5.1.83 LDREX

##### F5.1.83 LDREX

Load Register Exclusive calculates an address from a base register value and an immediate offset, loads a word from memory, writes it to a register and:

- If the address has the Shared Memory attribute, marks the physical address as exclusive access for the executing PE in a global monitor.
- Causes the executing PE to indicate an active exclusive access in the local monitor.

For more information about support for shared memory, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-10-Synchronization-and-semaphores?lang=en#cegdaeag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-10-Synchronization-and-semaphores?lang=en#cegdaeag">Synchronization and semaphores</a>. For information about memory accesses, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf">Memory accesses</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-83-LDREX?lang=en#isa_ldrex_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-83-LDREX?lang=en#isa_ldrex_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-83-LDREX?lang=en#isa_ldrex_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-83-LDREX?lang=en#isa_ldrex_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a300?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a300" />

</div>

###### Encoding

<div>

    LDREX{<c>}{<q>}  <Rt>, [<Rn> {, {#}<imm>}]

</div>

###### Decode for this encoding

<div>

    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = Zeros{32}; // Zero offset
    if t == 15 || n == 15 then UnpredictableProcedure(); end;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a80c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a80c" />

</div>

###### Encoding

<div>

    LDREX{<c>}{<q>}  <Rt>, [<Rn> {, #<imm>}]

</div>

###### Decode for this encoding

<div>

    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm8::‘00’);
    // Armv8-A removes UNPREDICTABLE for R13
    if t == 15 || n == 15 then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_ldrex_c__5">​</a> <a href="" id="isa_ldrex_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_ldrex_qw_option">​</a> <a href="" id="isa_ldrex_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rt\>  
<a href="" id="isa_ldrex_rt">​</a>

Is the general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_ldrex_rn__12">​</a>

Is the general-purpose base register, encoded in the “Rn” field.

<!-- -->

\<imm\>  
<a href="" id="isa_ldrex_imm__14">​</a>

For the “A1” variant: the immediate offset added to the value of `<Rn>` to calculate the address. `<imm>` can only be 0 or omitted.

<a href="" id="isa_ldrex_imm__132">​</a>

For the “T1” variant: the immediate offset added to the value of `<Rn>` to calculate the address. `<imm>` can be omitted, meaning an offset of 0. Values are multiples of 4 in the range 0-1020.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let address : bits(32) = R(n) + imm32;
        AArch32_SetExclusiveMonitors(address,4);
        R(t) = MemA{32}(address);
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
