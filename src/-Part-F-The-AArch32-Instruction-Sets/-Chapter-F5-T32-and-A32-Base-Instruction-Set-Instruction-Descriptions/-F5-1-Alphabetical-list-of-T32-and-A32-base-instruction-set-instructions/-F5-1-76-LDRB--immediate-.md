##### ​F5.1.76 LDRB (immediate)

##### F5.1.76 LDRB (immediate)

Load Register Byte (immediate) calculates an address from a base register value and an immediate offset, loads a byte from memory, zero-extends it to form a 32-bit word, and writes it to a register. It can use offset, post-indexed, or pre-indexed addressing. For information about memory accesses, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf">Memory accesses</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-76-LDRB--immediate-?lang=en#isa_ldrb_i_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-76-LDRB--immediate-?lang=en#isa_ldrb_i_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-76-LDRB--immediate-?lang=en#isa_ldrb_i_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-76-LDRB--immediate-?lang=en#isa_ldrb_i_iclass_t1">T1</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-76-LDRB--immediate-?lang=en#isa_ldrb_i_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-76-LDRB--immediate-?lang=en#isa_ldrb_i_iclass_t2">T2</a>, and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-76-LDRB--immediate-?lang=en#isa_ldrb_i_iclass_t3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-76-LDRB--immediate-?lang=en#isa_ldrb_i_iclass_t3">T3</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e0c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e0c" />

</div>

###### Encoding for the Offset variant

Applies when `(P == '1' && W == '0')`

<div>

    LDRB{<c>}{<q>}  <Rt>, [<Rn> {, #{+/-}<imm>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(P == '0' && W == '0')`

<div>

    LDRB{<c>}{<q>}  <Rt>, [<Rn>], #{+/-}<imm>

</div>

###### Encoding for the Pre-indexed variant

Applies when `(P == '1' && W == '1')`

<div>

    LDRB{<c>}{<q>}  <Rt>, [<Rn>, #{+/-}<imm>]!

</div>

###### Decode for all variants of this encoding

<div>

    if Rn == ‘1111’ then See(“LDRB (literal)”); end;
    if P == ‘0’ && W == ‘1’ then See(“LDRBT”); end;
    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm12);
    let index : boolean = (P == ‘1’);
    let add : boolean = (U == ‘1’);
    let wback : boolean = (P == ‘0’) || (W == ‘1’);
    if t == 15 || (wback && n == t) then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `wback && n == t`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction performs all of the loads using the specified addressing mode and the content of the register that is written back is <span class="small">UNKNOWN</span>. In addition, if an exception occurs during such an instruction, the base address might be corrupted so that the instruction cannot be repeated.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa1c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa1c" />

</div>

###### Encoding

<div>

    LDRB{<c>}{<q>}  <Rt>, [<Rn> {, #{+}<imm>}]

</div>

###### Decode for this encoding

<div>

    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm5);
    let index : boolean = TRUE;
    let add : boolean = TRUE;
    let wback : boolean = FALSE;

</div>

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa0c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa0c" />

</div>

###### Encoding

<div>

    LDRB{<c>}{<q>}  <Rt>, [<Rn> {, #{+}<imm>}]

</div>

<div>

    LDRB{<c>}.W  <Rt>, [<Rn> {, #{+}<imm>}] // (<Rt>, <Rn>, <imm> can be represented in T1)

</div>

###### Decode for this encoding

<div>

    if Rt == ‘1111’ then See(“PLD”); end;
    if Rn == ‘1111’ then See(“LDRB (literal)”); end;
    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm12);
    let index : boolean = TRUE;
    let add : boolean = TRUE;
    let wback : boolean = FALSE;
    // Armv8-A removes UNPREDICTABLE for R13

</div>

###### T3

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9c3?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9c3" />

</div>

###### Encoding for the Offset variant

Applies when `(Rt != '1111' && P == '1' && U == '0' && W == '0')`

<div>

    LDRB{<c>}{<q>}  <Rt>, [<Rn> {, #-<imm>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(P == '0' && W == '1')`

<div>

    LDRB{<c>}{<q>}  <Rt>, [<Rn>], #{+/-}<imm>

</div>

###### Encoding for the Pre-indexed variant

Applies when `(P == '1' && W == '1')`

<div>

    LDRB{<c>}{<q>}  <Rt>, [<Rn>, #{+/-}<imm>]!

</div>

###### Decode for all variants of this encoding

<div>

    if Rt == ‘1111’ && P == ‘1’ && U == ‘0’ && W == ‘0’ then See(“PLD, PLDW (immediate)”); end;
    if Rn == ‘1111’ then See(“LDRB (literal)”); end;
    if P == ‘1’ && U == ‘1’ && W == ‘0’ then See(“LDRBT”); end;
    if P == ‘0’ && W == ‘0’ then Undefined(); end;
    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm8);
    let index : boolean = (P == ‘1’);
    let add : boolean = (U == ‘1’);
    let wback : boolean = (W == ‘1’);
    if  (t == 15 &&  W == ‘1’) || (wback && n == t) then UnpredictableProcedure(); end;
    // Armv8-A removes UNPREDICTABLE for R13

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `wback && n == t`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction performs all of the loads using the specified addressing mode and the content of the register that is written back is <span class="small">UNKNOWN</span>. In addition, if an exception occurs during such an instruction, the base address might be corrupted so that the instruction cannot be repeated.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_ldrb_i_c__5">​</a> <a href="" id="isa_ldrb_i_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_ldrb_i_qw_option">​</a> <a href="" id="isa_ldrb_i_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rt\>  
<a href="" id="isa_ldrb_i_rt">​</a>

Is the general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_ldrb_i_rn__27">​</a>

For the “A1”, “T2”, and “T3” variants: is the general-purpose base register, encoded in the “Rn” field. For PC use see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-77-LDRB--literal-?lang=en#isa_ldrb_l" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-77-LDRB--literal-?lang=en#isa_ldrb_l">LDRB (literal)</a>.

<a href="" id="isa_ldrb_i_rn__14">​</a>

For the “T1” variant: is the general-purpose base register, encoded in the “Rn” field.

<!-- -->

+/-  
<a href="" id="isa_ldrb_i_plus_or_minus_option">​</a>

Specifies the offset is added to or subtracted from the base register, defaulting to + if omitted and encoded in “U”:

| **U** | **+/-** |
|-------|---------|
| `0`   | `-`     |
| `1`   | `+`     |

<!-- -->

\<imm\>  
<a href="" id="isa_ldrb_i_imm__25">​</a>

For the “A1” variants: is the 12-bit unsigned immediate byte offset, in the range 0 to 4095, defaulting to 0 if omitted, and encoded in the “imm12” field.

<a href="" id="isa_ldrb_i_imm__121">​</a>

For the “T1” variant: is an optional 5-bit unsigned immediate byte offset, in the range 0 to 31, defaulting to 0 and encoded in the “imm5” field.

<a href="" id="isa_ldrb_i_imm__135">​</a>

For the “T2” variants: is an optional 12-bit unsigned immediate byte offset, in the range 0 to 4095, defaulting to 0 and encoded in the “imm12” field.

<a href="" id="isa_ldrb_i_imm__134">​</a>

For the “T3” variants: is an 8-bit unsigned immediate byte offset, in the range 0 to 255, defaulting to 0 if omitted, and encoded in the “imm8” field.

<!-- -->

+  
<a href="" id="isa_ldrb_i_opt_plus__2">​</a>

Specifies the offset is added to the base register.

###### Operation

<div>

    if CurrentInstrSet() == InstrSet_A32 then
        if ConditionPassed() then
            EncodingSpecificOperations();
            let offset_addr : bits(32) = if add then (R(n) + imm32) else (R(n) - imm32);
            let address : bits(32) = if index then offset_addr else R(n);
            R(t) = ZeroExtend{32}(MemU{8}(address));
            if wback then R(n) = offset_addr; end;
        end;
    else
        if ConditionPassed() then
            EncodingSpecificOperations();
            let offset_addr : bits(32) = if add then (R(n) + imm32) else (R(n) - imm32);
            let address : bits(32) = if index then offset_addr else R(n);
            R(t) = ZeroExtend{32}(MemU{8}(address));
            if wback then R(n) = offset_addr; end;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
