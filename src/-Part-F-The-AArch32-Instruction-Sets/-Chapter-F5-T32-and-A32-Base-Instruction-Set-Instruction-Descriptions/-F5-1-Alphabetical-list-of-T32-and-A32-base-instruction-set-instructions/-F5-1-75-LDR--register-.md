##### ​F5.1.75 LDR (register)

##### F5.1.75 LDR (register)

Load Register (register) calculates an address from a base register value and an offset register value, loads a word from memory, and writes it to a register. The offset register value can optionally be shifted. For information about memory accesses, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf">Memory accesses</a>.

The T32 form of `LDR` (register) does not support register writeback.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-75-LDR--register-?lang=en#isa_ldr_r_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-75-LDR--register-?lang=en#isa_ldr_r_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-75-LDR--register-?lang=en#isa_ldr_r_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-75-LDR--register-?lang=en#isa_ldr_r_iclass_t1">T1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-75-LDR--register-?lang=en#isa_ldr_r_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-75-LDR--register-?lang=en#isa_ldr_r_iclass_t2">T2</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8990b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8990b" />

</div>

###### Encoding for the Offset variant

Applies when `(P == '1' && W == '0')`

<div>

    LDR{<c>}{<q>}  <Rt>, [<Rn>, {+/-}<Rm>{, <shift>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(P == '0' && W == '0')`

<div>

    LDR{<c>}{<q>}  <Rt>, [<Rn>], {+/-}<Rm>{, <shift>}

</div>

###### Encoding for the Pre-indexed variant

Applies when `(P == '1' && W == '1')`

<div>

    LDR{<c>}{<q>}  <Rt>, [<Rn>, {+/-}<Rm>{, <shift>}]!

</div>

###### Decode for all variants of this encoding

<div>

    if P == ‘0’ && W == ‘1’ then See(“LDRT”); end;
    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let index : boolean = (P == ‘1’);
    let add : boolean = (U == ‘1’);
    let wback : boolean = (P == ‘0’) || (W == ‘1’);
    let (shift_t, shift_n) : (SRType, integer) = DecodeImmShift(stype, imm5);
    if m == 15 then UnpredictableProcedure(); end;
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

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a6a4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a6a4" />

</div>

###### Encoding

<div>

    LDR{<c>}{<q>}  <Rt>, [<Rn>, {+}<Rm>]

</div>

###### Decode for this encoding

<div>

    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let shift_t : SRType  = SRType_LSL;
    let shift_n : integer = 0;
    let index : boolean = TRUE;
    let add : boolean = TRUE;
    let wback : boolean = FALSE;

</div>

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed899e6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed899e6" />

</div>

###### Encoding

<div>

    LDR{<c>}{<q>}  <Rt>, [<Rn>, {+}<Rm>{, LSL #<imm>}]

</div>

<div>

    LDR{<c>}.W  <Rt>, [<Rn>, {+}<Rm>] // (<Rt>, <Rn>, <Rm> can be represented in T1)

</div>

###### Decode for this encoding

<div>

    if Rn == ‘1111’ then See(“LDR (literal)”); end;
    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let shift_t : SRType = SRType_LSL;
    let shift_n : integer = UInt(imm2);
    // Armv8-A removes UNPREDICTABLE for R13
    if m == 15 then UnpredictableProcedure(); end;
    if t == 15 && InITBlock() && !LastInITBlock() then UnpredictableProcedure(); end;
    let index : boolean = TRUE;
    let add : boolean = TRUE;
    let wback : boolean = FALSE;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_ldr_r_c__5">​</a> <a href="" id="isa_ldr_r_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_ldr_r_qw_option">​</a> <a href="" id="isa_ldr_r_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rt\>  
<a href="" id="isa_ldr_r_rt__7">​</a>

For the “A1” variants: is the general-purpose register to be transferred, encoded in the “Rt” field. The PC can be used. If the PC is used, the instruction branches to the address (data) loaded to the PC. This branch is an interworking branch, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh">Pseudocode description of operations on the AArch32 general-purpose registers and the PC</a>.

<a href="" id="isa_ldr_r_rt__8">​</a>

For the “T1” variant: is the general-purpose register to be transferred, encoded in the “Rt” field.

<a href="" id="isa_ldr_r_rt__21">​</a>

For the “T2” variants: is the general-purpose register to be transferred, encoded in the “Rt” field. The PC can be used, provided the instruction is either outside an IT block or the last instruction of an IT block. If the PC is used, the instruction branches to the address (data) loaded to the PC. This is an interworking branch, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh">Pseudocode description of operations on the AArch32 general-purpose registers and the PC</a>.

<!-- -->

\<Rn\>  
<a href="" id="isa_ldr_r_rn__21">​</a>

For the “A1” variants: is the general-purpose base register, encoded in the “Rn” field. The PC can be used in the offset variant.

<a href="" id="isa_ldr_r_rn__14">​</a>

For the “T1” and “T2” variants: is the general-purpose base register, encoded in the “Rn” field.

<!-- -->

+/-  
<a href="" id="isa_ldr_r_plus_or_minus_option__3">​</a>

Specifies the index register is added to or subtracted from the base register, defaulting to + if omitted and encoded in “U”:

| **U** | **+/-** |
|-------|---------|
| `0`   | `-`     |
| `1`   | `+`     |

<!-- -->

\<Rm\>  
<a href="" id="isa_ldr_r_rm__16">​</a>

Is the general-purpose index register, encoded in the “Rm” field.

<!-- -->

\<shift\>  
<a href="" id="isa_ldr_r_shift_option__8">​</a>

The shift to apply to the value read from `<Rm>`. If absent, no shift is applied. Otherwise, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-4-Shifts-applied-to-a-register?lang=en#chdibjii" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-4-Shifts-applied-to-a-register?lang=en#chdibjii">Shifts applied to a register</a>.

<!-- -->

+  
<a href="" id="isa_ldr_r_opt_plus">​</a>

Specifies the index register is added to the base register.

<!-- -->

\<imm\>  
<a href="" id="isa_ldr_r_imm__136">​</a>

If present, the size of the left shift to apply to the value from `<Rm>`, in the range 1-3. `<imm>` is encoded in imm2. If absent, no shift is specified and imm2 is encoded as `'00'`.

###### Operation

<div>

    if CurrentInstrSet() == InstrSet_A32 then
        if ConditionPassed() then
            EncodingSpecificOperations();
            let offset : bits(32) = Shift{32}(R(m), shift_t, shift_n, PSTATE.C);
            let offset_addr : bits(32) = if add then (R(n) + offset) else (R(n) - offset);
            let address : bits(32) = if index then offset_addr else R(n);
            let data : bits(32) = MemU{32}(address);
            if wback then R(n) = offset_addr; end;
            if t == 15 then
                if address[1:0] == ‘00’ then
                    LoadWritePC(data);
                else
                    UnpredictableProcedure();
                end;
            else
                R(t) = data;
            end;
        end;
    else
        if ConditionPassed() then
            EncodingSpecificOperations();
            let offset : bits(32) = Shift{32}(R(m), shift_t, shift_n, PSTATE.C);
            let offset_addr : bits(32) = (R(n) + offset);
            let address : bits(32) = offset_addr;
            let data : bits(32) = MemU{32}(address);
            if t == 15 then
                if address[1:0] == ‘00’ then
                    LoadWritePC(data);
                else
                    UnpredictableProcedure();
                end;
            else
                R(t) = data;
            end;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
