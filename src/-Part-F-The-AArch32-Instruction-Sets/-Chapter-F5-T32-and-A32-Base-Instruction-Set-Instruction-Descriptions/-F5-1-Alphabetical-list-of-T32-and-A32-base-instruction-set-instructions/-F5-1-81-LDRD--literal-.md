##### ​F5.1.81 LDRD (literal)

##### F5.1.81 LDRD (literal)

Load Register Dual (literal) calculates an address from the PC value and an immediate offset, loads two words from memory, and writes them to two registers. For information about memory accesses, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf">Memory accesses</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-81-LDRD--literal-?lang=en#isa_ldrd_l_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-81-LDRD--literal-?lang=en#isa_ldrd_l_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-81-LDRD--literal-?lang=en#isa_ldrd_l_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-81-LDRD--literal-?lang=en#isa_ldrd_l_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa23?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa23" />

</div>

###### Encoding

<div>

    LDRD{<c>}{<q>}  <Rt>, <Rt2>, <label> // (Normal form)

</div>

<div>

    LDRD{<c>}{<q>}  <Rt>, <Rt2>, [PC, #{+/-}<imm>] // (Alternative form)

</div>

###### Decode for this encoding

<div>

    if Rt[0] == ‘1’ then UnpredictableProcedure(); end;
    let t : integer = UInt(Rt);
    let t2 : integer = t + 1;
    let imm32 : bits(32) = ZeroExtend{32}(imm4H::imm4L);
    let add : boolean = (U == ‘1’);
    if t2 == 15 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `Rt<0> == '1'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes with the additional decode: t\<0\> = `'0'`;.

- The instruction executes with the additional decode: t2 = t;.

- The instruction executes as described, with no change to its behavior and no additional side-effects. This does not apply when Rt == `'1111'`.

If `P == '0' || W == '1'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes as if P == 1 and W == 0.’

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f47?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f47" />

</div>

###### Encoding

Applies when `(!(P == '0' && W == '0'))`

<div>

    LDRD{<c>}{<q>}  <Rt>, <Rt2>, <label> // (Normal form)

</div>

<div>

    LDRD{<c>}{<q>}  <Rt>, <Rt2>, [PC, #{+/-}<imm>] // (Alternative form)

</div>

###### Decode for this encoding

<div>

    if P == ‘0’ && W == ‘0’ then See(“Related encodings”); end;
    let t : integer = UInt(Rt);
    let t2 : integer = UInt(Rt2);
    let imm32 : bits(32) = ZeroExtend{32}(imm8::‘00’);
    let add : boolean = (U == ‘1’);
    // Armv8-A removes UNPREDICTABLE for R13
    if t == 15 || t2 == 15 || t == t2 then UnpredictableProcedure(); end;
    if W == ‘1’ then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `t == t2`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The load instruction executes but the destination register takes an <span class="small">UNKNOWN</span> value.

If `W == '1'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes without writeback of the base address.

- The instruction uses post-indexed addressing when P == `'0'` and uses pre-indexed addressing otherwise. The instruction is handled as described in Using R15.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

Related encodings: <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-15-Load-store-dual--load-store-exclusive--load-acquire-store-release--and-table-branch?lang=en#t32_encoding_index_dstd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-15-Load-store-dual--load-store-exclusive--load-acquire-store-release--and-table-branch?lang=en#t32_encoding_index_dstd">Load/Store dual, Load/Store-Exclusive, Load-Acquire/Store-Release, table branch</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_ldrd_l_c__5">​</a> <a href="" id="isa_ldrd_l_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_ldrd_l_qw_option">​</a> <a href="" id="isa_ldrd_l_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rt\>  
<a href="" id="isa_ldrd_l_rt__3">​</a>

For the “A1” variants: is the first general-purpose register to be transferred, encoded in the “Rt” field. This register must be even-numbered and not R14.

<a href="" id="isa_ldrd_l_rt__19">​</a>

For the “T1” variants: is the first general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Rt2\>  
<a href="" id="isa_ldrd_l_rt2__2">​</a>

For the “A1” variants: is the second general-purpose register to be transferred. This register must be `<R(t+1)>`.

<a href="" id="isa_ldrd_l_rt2__7">​</a>

For the “T1” variants: is the second general-purpose register to be transferred, encoded in the “Rt2” field.

<!-- -->

\<label\>  
<a href="" id="isa_ldrd_l_imm4h_imm4l">​</a>

For the “A1” variant: the label of the literal data item that is to be loaded into `<Rt>`. The assembler calculates the required value of the offset from the `Align(PC, 4)` value of the instruction to this label. Any value in the range -255 to 255 is permitted. If the offset is zero or positive, `imm32` is equal to the offset and `add` == `TRUE`, encoded as U == 1. If the offset is negative, `imm32` is equal to minus the offset and `add` == `FALSE`, encoded as U == 0.

<a href="" id="isa_ldrd_l_label__11">​</a>

For the “T1” variant: the label of the literal data item that is to be loaded into `<Rt>`. The assembler calculates the required value of the offset from the `Align(PC, 4)` value of the instruction to this label. Permitted values of the offset are multiples of 4 in the range -1020 to 1020.

If the offset is zero or positive, `imm32` is equal to the offset and `add` == `TRUE`, encoded as U == 1.

If the offset is negative, `imm32` is equal to minus the offset and `add` == `FALSE`, encoded as U == 0.

<!-- -->

+/-  
<a href="" id="isa_ldrd_l_plus_or_minus_option">​</a>

Specifies the offset is added to or subtracted from the base register, defaulting to + if omitted and encoded in “U”:

| **U** | **+/-** |
|-------|---------|
| `0`   | `-`     |
| `1`   | `+`     |

<!-- -->

\<imm\>  
<a href="" id="isa_ldrd_l_imm4h_imm4l__2">​</a>

For the “A1” variant: is the 8-bit unsigned immediate byte offset, in the range 0 to 255, defaulting to 0 if omitted, and encoded in the “imm4H:imm4L” field.

<a href="" id="isa_ldrd_l_imm__130">​</a>

For the “T1” variant: is the optional 8-bit unsigned immediate byte offset, in the range 0 to 255, defaulting to 0 and encoded in the “imm8” field.

The alternative syntax permits the addition or subtraction of the offset and the immediate offset to be specified separately, including permitting a subtraction of 0 that cannot be specified using the normal syntax. For more information, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-2-Unified-Assembler-Language/-F2-2-2-Use-of-labels-in-UAL-instruction-syntax?lang=en#babgciba" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-2-Unified-Assembler-Language/-F2-2-2-Use-of-labels-in-UAL-instruction-syntax?lang=en#babgciba">Use of labels in UAL instruction syntax</a>.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let address : bits(32) = (if add then (AlignDownSize(PC32(),4) + imm32)
                                         else (AlignDownSize(PC32(),4) - imm32));
        if IsAlignedSize(address, 8) then
            let data : bits(64) = MemA{64}(address);
            if BigEndian(AccessType_GPR) then
                R(t)  = data[63:32];
                R(t2) = data[31:0];
            else
                R(t)  = data[31:0];
                R(t2) = data[63:32];
            end;
        else
            let data1 : bits(32) = MemA{32}(address);
            let data2 : bits(32) = MemA{32}(address+4);
            R(t)  = data1;
            R(t2) = data2;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
