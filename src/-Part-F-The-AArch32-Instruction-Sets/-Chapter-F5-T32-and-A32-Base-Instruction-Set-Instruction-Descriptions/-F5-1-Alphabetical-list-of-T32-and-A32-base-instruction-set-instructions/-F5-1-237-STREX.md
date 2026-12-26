##### ​F5.1.237 STREX

##### F5.1.237 STREX

Store Register Exclusive calculates an address from a base register value and an immediate offset, stores a word from a register to the calculated address if the PE has exclusive access to the memory at that address, and returns a status value of 0 if the store was successful, or of 1 if no store was performed.

For more information about support for shared memory, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-10-Synchronization-and-semaphores?lang=en#cegdaeag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-10-Synchronization-and-semaphores?lang=en#cegdaeag">Synchronization and semaphores</a>. For information about memory accesses, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf">Memory accesses</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-237-STREX?lang=en#isa_strex_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-237-STREX?lang=en#isa_strex_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-237-STREX?lang=en#isa_strex_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-237-STREX?lang=en#isa_strex_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a03e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a03e" />

</div>

###### Encoding

<div>

    STREX{<c>}{<q>}  <Rd>, <Rt>, [<Rn> {, {#}<imm>}]

</div>

###### Decode for this encoding

<div>

    let d : integer = UInt(Rd);
    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = Zeros{32}; // Zero offset
    if d == 15 || t == 15 || n == 15 then UnpredictableProcedure(); end;
    if d == n || d == t then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `d == t`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction executes but the value stored is <span class="small">UNKNOWN</span>.

If `d == n`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction performs the store to an <span class="small">UNKNOWN</span> address.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e80?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e80" />

</div>

###### Encoding

<div>

    STREX{<c>}{<q>}  <Rd>, <Rt>, [<Rn> {, #<imm>}]

</div>

###### Decode for this encoding

<div>

    let d : integer = UInt(Rd);
    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm8::‘00’);
    // Armv8-A removes UNPREDICTABLE for R13
    if d == 15 || t == 15 || n == 15 then UnpredictableProcedure(); end;
    if d == n || d == t then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `d == t`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction executes but the value stored is <span class="small">UNKNOWN</span>.

If `d == n`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction performs the store to an <span class="small">UNKNOWN</span> address.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_strex_c__5">​</a> <a href="" id="isa_strex_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_strex_qw_option">​</a> <a href="" id="isa_strex_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rd\>  
<a href="" id="isa_strex_rd__19">​</a>

Is the destination general-purpose register into which the status result of the store exclusive is written, encoded in the “Rd” field. The value returned is:

0  
If the operation updates memory.

1  
If the operation fails to update memory.

<!-- -->

\<Rt\>  
<a href="" id="isa_strex_rt">​</a>

Is the general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_strex_rn__12">​</a>

Is the general-purpose base register, encoded in the “Rn” field.

<!-- -->

\<imm\>  
<a href="" id="isa_strex_imm__14">​</a>

For the “A1” variant: the immediate offset added to the value of `<Rn>` to calculate the address. `<imm>` can only be 0 or omitted.

<a href="" id="isa_strex_imm__132">​</a>

For the “T1” variant: the immediate offset added to the value of `<Rn>` to calculate the address. `<imm>` can be omitted, meaning an offset of 0. Values are multiples of 4 in the range 0-1020.

Aborts and alignment

If a synchronous Data Abort exception is generated by the execution of this instruction:

- Memory is not updated.

- `<Rd>` is not updated.

A non word-aligned memory address causes an Alignment fault Data Abort exception to be generated, subject to the following rules:

- If `AArch32.ExclusiveMonitorsPass()` returns `TRUE`, the exception is generated.

- Otherwise, it is <span class="small">IMPLEMENTATION DEFINED</span> whether the exception is generated.

If `AArch32.ExclusiveMonitorsPass()` returns `FALSE` and the memory address, if accessed, would generate a synchronous Data Abort exception, it is <span class="small">IMPLEMENTATION DEFINED</span> whether the exception is generated.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let address : bits(32) = R(n) + imm32;
        if AArch32_ExclusiveMonitorsPass(address,4) then
            MemA{32}(address) = R(t);
            R(d) = ZeroExtend{32}(‘0’);
        else
            R(d) = ZeroExtend{32}(‘1’);
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
