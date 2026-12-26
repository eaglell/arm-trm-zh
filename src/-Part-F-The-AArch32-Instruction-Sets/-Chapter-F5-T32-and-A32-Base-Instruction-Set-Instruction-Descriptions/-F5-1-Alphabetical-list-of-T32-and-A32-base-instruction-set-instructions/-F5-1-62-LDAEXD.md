##### ​F5.1.62 LDAEXD

##### F5.1.62 LDAEXD

Load-Acquire Exclusive Doubleword loads a doubleword from memory, writes it to two registers and:

- If the address has the Shared Memory attribute, marks the physical address as exclusive access for the executing PE in a global monitor
- Causes the executing PE to indicate an active exclusive access in the local monitor.

The instruction also acts as a barrier instruction with the ordering requirements described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-3-Definition-of-the-memory-model/-E2-3-5-Memory-barriers?lang=en#aa32chdbdidf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-3-Definition-of-the-memory-model/-E2-3-5-Memory-barriers?lang=en#aa32chdbdidf">Load-Acquire, Store-Release</a>.

For more information about support for shared memory, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-10-Synchronization-and-semaphores?lang=en#cegdaeag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-10-Synchronization-and-semaphores?lang=en#cegdaeag">Synchronization and semaphores</a>. For information about memory accesses, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf">Memory accesses</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-62-LDAEXD?lang=en#isa_ldaexd_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-62-LDAEXD?lang=en#isa_ldaexd_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-62-LDAEXD?lang=en#isa_ldaexd_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-62-LDAEXD?lang=en#isa_ldaexd_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a551?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a551" />

</div>

###### Encoding

<div>

    LDAEXD{<c>}{<q>}  <Rt>, <Rt2>, [<Rn>]

</div>

###### Decode for this encoding

<div>

    let t : integer = UInt(Rt);
    let t2 : integer = t + 1;
    let n : integer = UInt(Rn);
    if Rt[0] == ‘1’ || t2 == 15 || n == 15 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `Rt<0> == '1'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes with the additional decode: t\<0\> = `'0'`.

- The instruction executes with the additional decode: t2 = t.

- The instruction executes as described, with no change to its behavior and no additional side effects.

If `Rt == '1110'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction is handled as described in Using R15.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a1f3?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a1f3" />

</div>

###### Encoding

<div>

    LDAEXD{<c>}{<q>}  <Rt>, <Rt2>, [<Rn>]

</div>

###### Decode for this encoding

<div>

    let t : integer = UInt(Rt);
    let t2 : integer = UInt(Rt2);
    let n : integer = UInt(Rn);
    if t == 15 || t2 == 15 || t == t2 || n == 15 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `t == t2`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The load instruction executes but the destination register takes an <span class="small">UNKNOWN</span> value.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_ldaexd_c__5">​</a> <a href="" id="isa_ldaexd_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_ldaexd_qw_option">​</a> <a href="" id="isa_ldaexd_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rt\>  
<a href="" id="isa_ldaexd_rt__2">​</a>

For the “A1” variant: is the first general-purpose register to be transferred, encoded in the “Rt” field. `<Rt>` must be even-numbered and not R14.

<a href="" id="isa_ldaexd_rt__19">​</a>

For the “T1” variant: is the first general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Rt2\>  
<a href="" id="isa_ldaexd_rt2">​</a>

For the “A1” variant: is the second general-purpose register to be transferred. `<Rt2>` must be `<R(t+1)>`.

<a href="" id="isa_ldaexd_rt2__7">​</a>

For the “T1” variant: is the second general-purpose register to be transferred, encoded in the “Rt2” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_ldaexd_rn__12">​</a>

Is the general-purpose base register, encoded in the “Rn” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let address : bits(32) = R(n);
        AArch32_SetExclusiveMonitors(address, 8);
        let value : bits(64) = MemO{64}(address);
        // Extract words from 64-bit loaded value such that R[t] is
        // loaded from address and R[t2] from address+4.
        R(t)  = if BigEndian(AccessType_GPR) then value[63:32] else value[31:0];
        R(t2) = if BigEndian(AccessType_GPR) then value[31:0]  else value[63:32];
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
