##### ​F5.1.78 LDRB (register)

##### F5.1.78 LDRB (register)

Load Register Byte (register) calculates an address from a base register value and an offset register value, loads a byte from memory, zero-extends it to form a 32-bit word, and writes it to a register. The offset register value can optionally be shifted. For information about memory accesses, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf">Memory accesses</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-78-LDRB--register-?lang=en#isa_ldrb_r_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-78-LDRB--register-?lang=en#isa_ldrb_r_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-78-LDRB--register-?lang=en#isa_ldrb_r_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-78-LDRB--register-?lang=en#isa_ldrb_r_iclass_t1">T1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-78-LDRB--register-?lang=en#isa_ldrb_r_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-78-LDRB--register-?lang=en#isa_ldrb_r_iclass_t2">T2</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89aea?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89aea" />

</div>

###### Encoding for the Offset variant

Applies when `(P == '1' && W == '0')`

<div>

    LDRB{<c>}{<q>}  <Rt>, [<Rn>, {+/-}<Rm>{, <shift>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(P == '0' && W == '0')`

<div>

    LDRB{<c>}{<q>}  <Rt>, [<Rn>], {+/-}<Rm>{, <shift>}

</div>

###### Encoding for the Pre-indexed variant

Applies when `(P == '1' && W == '1')`

<div>

    LDRB{<c>}{<q>}  <Rt>, [<Rn>, {+/-}<Rm>{, <shift>}]!

</div>

###### Decode for all variants of this encoding

<div>

    if P == ‘0’ && W == ‘1’ then See(“LDRBT”); end;
    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let index : boolean = (P == ‘1’);
    let add : boolean = (U == ‘1’);
    let wback : boolean = (P == ‘0’) || (W == ‘1’);
    let (shift_t, shift_n) : (SRType, integer) = DecodeImmShift(stype, imm5);
    if t == 15 || m == 15 then UnpredictableProcedure(); end;
    if wback && (n == 15 || n == t) then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `wback && n == t`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction performs all of the loads using the specified addressing mode and the content of the register that is written back is <span class="small">UNKNOWN</span>. In addition, if an exception occurs during such as instruction, the base address might be corrupted so that the instruction cannot be repeated.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a94e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a94e" />

</div>

###### Encoding

<div>

    LDRB{<c>}{<q>}  <Rt>, [<Rn>, {+}<Rm>]

</div>

###### Decode for this encoding

<div>

    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let index : boolean = TRUE;
    let add : boolean = TRUE;
    let wback : boolean = FALSE;
    let shift_t : SRType = SRType_LSL;
    let shift_n : integer = 0;

</div>

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e62?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e62" />

</div>

###### Encoding

<div>

    LDRB{<c>}{<q>}  <Rt>, [<Rn>, {+}<Rm>{, LSL #<imm>}]

</div>

<div>

    LDRB{<c>}.W  <Rt>, [<Rn>, {+}<Rm>] // (<Rt>, <Rn>, <Rm> can be represented in T1)

</div>

###### Decode for this encoding

<div>

    if Rt == ‘1111’ then See(“PLD”); end;
    if Rn == ‘1111’ then See(“LDRB (literal)”); end;
    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let index : boolean = TRUE;
    let add : boolean = TRUE;
    let wback : boolean = FALSE;
    let shift_t : SRType = SRType_LSL;
    let shift_n : integer = UInt(imm2);
    // Armv8-A removes UNPREDICTABLE for R13
    if m == 15 then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_ldrb_r_c__5">​</a> <a href="" id="isa_ldrb_r_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_ldrb_r_qw_option">​</a> <a href="" id="isa_ldrb_r_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rt\>  
<a href="" id="isa_ldrb_r_rt">​</a>

Is the general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_ldrb_r_rn__21">​</a>

For the “A1” variants: is the general-purpose base register, encoded in the “Rn” field. The PC can be used in the offset variant.

<a href="" id="isa_ldrb_r_rn__14">​</a>

For the “T1” and “T2” variants: is the general-purpose base register, encoded in the “Rn” field.

<!-- -->

+/-  
<a href="" id="isa_ldrb_r_plus_or_minus_option__3">​</a>

Specifies the index register is added to or subtracted from the base register, defaulting to + if omitted and encoded in “U”:

| **U** | **+/-** |
|-------|---------|
| `0`   | `-`     |
| `1`   | `+`     |

<!-- -->

\<Rm\>  
<a href="" id="isa_ldrb_r_rm__16">​</a>

Is the general-purpose index register, encoded in the “Rm” field.

<!-- -->

\<shift\>  
<a href="" id="isa_ldrb_r_shift_option__8">​</a>

The shift to apply to the value read from `<Rm>`. If absent, no shift is applied. Otherwise, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-4-Shifts-applied-to-a-register?lang=en#chdibjii" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-4-Shifts-applied-to-a-register?lang=en#chdibjii">Shifts applied to a register</a>.

<!-- -->

+  
<a href="" id="isa_ldrb_r_opt_plus">​</a>

Specifies the index register is added to the base register.

<!-- -->

\<imm\>  
<a href="" id="isa_ldrb_r_imm__136">​</a>

If present, the size of the left shift to apply to the value from `<Rm>`, in the range 1-3. `<imm>` is encoded in imm2. If absent, no shift is specified and imm2 is encoded as `'00'`.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let offset : bits(32) = Shift{32}(R(m), shift_t, shift_n, PSTATE.C);
        let offset_addr : bits(32) = if add then (R(n) + offset) else (R(n) - offset);
        let address : bits(32) = if index then offset_addr else R(n);
        R(t) = ZeroExtend{32}(MemU{8}(address));
        if wback then R(n) = offset_addr; end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
