##### ​F5.1.234 STRBT

##### F5.1.234 STRBT

Store Register Byte Unprivileged stores a byte from a register to memory. For information about memory accesses, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf">Memory accesses</a>.

The memory access is restricted as if the PE were running in User mode. This makes no difference if the PE is actually running in User mode.

`STRBT` is <span class="small">UNPREDICTABLE</span> in Hyp mode.

The T32 instruction uses an offset addressing mode, that calculates the address used for the memory access from a base register value and an immediate offset, and leaves the base register unchanged.

The A32 instruction uses a post-indexed addressing mode, that uses a base register value as the address for the memory access, and calculates a new address from a base register value and an offset and writes it back to the base register. The offset can be an immediate value or an optionally-shifted register value.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-234-STRBT?lang=en#isa_strbt_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-234-STRBT?lang=en#isa_strbt_iclass_a1">A1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-234-STRBT?lang=en#isa_strbt_iclass_a2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-234-STRBT?lang=en#isa_strbt_iclass_a2">A2</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-234-STRBT?lang=en#isa_strbt_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-234-STRBT?lang=en#isa_strbt_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b260?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b260" />

</div>

###### Encoding

<div>

    STRBT{<c>}{<q>}  <Rt>, [<Rn>] {, #{+/-}<imm>}

</div>

###### Decode for this encoding

<div>

    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let postindex : boolean = TRUE;
    let add : boolean = (U == ‘1’);
    let register_form : boolean = FALSE;
    let imm32 : bits(32) = ZeroExtend{32}(imm12);
    let m : integer = ARBITRARY : integer;
    let shift_n : integer = ARBITRARY : integer;
    let shift_t : SRType = ARBITRARY : SRType;
    if t == 15 || n == 15 || n == t then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `t == 15`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction performs the store using the specified addressing mode but the value corresponding to R15 is <span class="small">UNKNOWN</span>.

If `n == t`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction executes but the value stored is <span class="small">UNKNOWN</span>.

If `n == 15`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction uses post-indexed addressing with the base register as PC. This is handled as described in Using R15.

- The instruction is treated as if bit\[24\] == 1 and bit\[21\] == 0. The instruction uses immediate offset addressing with the base register as PC, without writeback.

###### A2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0c7?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0c7" />

</div>

###### Encoding

<div>

    STRBT{<c>}{<q>}  <Rt>, [<Rn>], {+/-}<Rm>{, <shift>}

</div>

###### Decode for this encoding

<div>

    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let postindex : boolean = TRUE;
    let add : boolean = (U == ‘1’);
    let register_form : boolean = TRUE;
    let (shift_t, shift_n) : (SRType, integer) = DecodeImmShift(stype, imm5);
    let imm32 : bits(32) = ARBITRARY : bits(32);
    if t == 15 || n == 15 || n == t || m == 15 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `t == 15`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction performs the store using the specified addressing mode but the value corresponding to R15 is <span class="small">UNKNOWN</span>.

If `n == t`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction executes but the value stored is <span class="small">UNKNOWN</span>.

If `n == 15`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction uses post-indexed addressing with the base register as PC. This is handled as described in Using R15.

- The instruction is treated as if bit\[24\] == 1 and bit\[21\] == 0. The instruction uses immediate offset addressing with the base register as PC, without writeback.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b366?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b366" />

</div>

###### Encoding

<div>

    STRBT{<c>}{<q>}  <Rt>, [<Rn> {, #{+}<imm>}]

</div>

###### Decode for this encoding

<div>

    if Rn == ‘1111’ then Undefined(); end;
    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let postindex : boolean = FALSE;
    let add : boolean = TRUE;
    let register_form : boolean = FALSE;
    let imm32 : bits(32) = ZeroExtend{32}(imm8);
    let m : integer = ARBITRARY : integer;
    let shift_n : integer = ARBITRARY : integer;
    let shift_t : SRType = ARBITRARY : SRType;
    // Armv8-A removes UNPREDICTABLE for R13
    if t == 15 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `t == 15`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction performs the store using the specified addressing mode but the value corresponding to R15 is <span class="small">UNKNOWN</span>.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_strbt_c__5">​</a> <a href="" id="isa_strbt_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_strbt_qw_option">​</a> <a href="" id="isa_strbt_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rt\>  
<a href="" id="isa_strbt_rt__6">​</a>

For the “A1” variant: is the general-purpose register to be transferred, encoded in the “Rt” field. The PC can be used, but this is deprecated.

<a href="" id="isa_strbt_rt__8">​</a>

For the “A2” and “T1” variants: is the general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_strbt_rn__12">​</a>

Is the general-purpose base register, encoded in the “Rn” field.

<!-- -->

+/-  
<a href="" id="isa_strbt_plus_or_minus_option__2">​</a>

For the “A1” variant: specifies the offset is added to or subtracted from the base register, defaulting to + if omitted and encoded in “U”:

| **U** | **+/-** |
|-------|---------|
| `0`   | `-`     |
| `1`   | `+`     |

<a href="" id="isa_strbt_plus_or_minus_option__4">​</a>

For the “A2” variant: specifies the index register is added to or subtracted from the base register, defaulting to + if omitted and encoded in “U”:

| **U** | **+/-** |
|-------|---------|
| `0`   | `-`     |
| `1`   | `+`     |

<!-- -->

\<imm\>  
<a href="" id="isa_strbt_imm__25">​</a>

For the “A1” variant: is the 12-bit unsigned immediate byte offset, in the range 0 to 4095, defaulting to 0 if omitted, and encoded in the “imm12” field.

<a href="" id="isa_strbt_imm__137">​</a>

For the “T1” variant: is an optional 8-bit unsigned immediate byte offset, in the range 0 to 255, defaulting to 0 and encoded in the “imm8” field.

<!-- -->

\<Rm\>  
<a href="" id="isa_strbt_rm__16">​</a>

Is the general-purpose index register, encoded in the “Rm” field.

<!-- -->

\<shift\>  
<a href="" id="isa_strbt_shift_option__8">​</a>

The shift to apply to the value read from `<Rm>`. If absent, no shift is applied. Otherwise, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-4-Shifts-applied-to-a-register?lang=en#chdibjii" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-4-Shifts-applied-to-a-register?lang=en#chdibjii">Shifts applied to a register</a>.

<!-- -->

+  
<a href="" id="isa_strbt_opt_plus__2">​</a>

Specifies the offset is added to the base register.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        if PSTATE.EL == EL2 then UnpredictableProcedure(); end;               // Hyp mode
        let offset : bits(32) = (if register_form then Shift{32}(R(m), shift_t, shift_n, PSTATE.C)
                                    else imm32);
        let offset_addr : bits(32) = if add then (R(n) + offset) else (R(n) - offset);
        let address : bits(32) = if postindex then R(n) else offset_addr;
        MemU_unpriv{8}(address) = R(t)[7:0];
        if postindex then R(n) = offset_addr; end;
    end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `PSTATE.EL == EL2`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes as `STRB` (immediate).

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
