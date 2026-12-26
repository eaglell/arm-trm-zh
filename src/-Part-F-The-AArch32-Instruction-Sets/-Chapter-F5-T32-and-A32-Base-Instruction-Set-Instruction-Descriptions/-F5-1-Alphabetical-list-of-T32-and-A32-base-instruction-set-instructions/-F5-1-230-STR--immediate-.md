##### ​F5.1.230 STR (immediate)

##### F5.1.230 STR (immediate)

Store Register (immediate) calculates an address from a base register value and an immediate offset, and stores a word from a register to memory. It can use offset, post-indexed, or pre-indexed addressing. For information about memory accesses, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf">Memory accesses</a>.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-145-PUSH--single-register-?lang=en#isa_push_str_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-145-PUSH--single-register-?lang=en#isa_push_str_i">PUSH (single register)</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-230-STR--immediate-?lang=en#isa_str_i_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-230-STR--immediate-?lang=en#isa_str_i_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-230-STR--immediate-?lang=en#isa_str_i_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-230-STR--immediate-?lang=en#isa_str_i_iclass_t1">T1</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-230-STR--immediate-?lang=en#isa_str_i_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-230-STR--immediate-?lang=en#isa_str_i_iclass_t2">T2</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-230-STR--immediate-?lang=en#isa_str_i_iclass_t3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-230-STR--immediate-?lang=en#isa_str_i_iclass_t3">T3</a>, and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-230-STR--immediate-?lang=en#isa_str_i_iclass_t4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-230-STR--immediate-?lang=en#isa_str_i_iclass_t4">T4</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898d8?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898d8" />

</div>

###### Encoding for the Offset variant

Applies when `(P == '1' && W == '0')`

<div>

    STR{<c>}{<q>}  <Rt>, [<Rn> {, #{+/-}<imm>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(P == '0' && W == '0')`

<div>

    STR{<c>}{<q>}  <Rt>, [<Rn>], #{+/-}<imm>

</div>

###### Encoding for the Pre-indexed variant

Applies when `(P == '1' && W == '1')`

<div>

    STR{<c>}{<q>}  <Rt>, [<Rn>, #{+/-}<imm>]!

</div>

###### Decode for all variants of this encoding

<div>

    if P == ‘0’ && W == ‘1’ then See(“STRT”); end;
    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm12);
    let index : boolean = (P == ‘1’);
    let add : boolean = (U == ‘1’);
    let wback : boolean = (P == ‘0’) || (W == ‘1’);
    if wback && (n == 15 || n == t) then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `wback && n == t`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction executes but the value stored is <span class="small">UNKNOWN</span>.

If `wback && n == 15`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes without writeback of the base address.

- The instruction uses the addressing mode described in the equivalent immediate offset instruction.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a965?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a965" />

</div>

###### Encoding

<div>

    STR{<c>}{<q>}  <Rt>, [<Rn> {, #{+}<imm>}]

</div>

###### Decode for this encoding

<div>

    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm5::‘00’);
    let index : boolean = TRUE;
    let add : boolean = TRUE;
    let wback : boolean = FALSE;

</div>

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a75f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a75f" />

</div>

###### Encoding

<div>

    STR{<c>}{<q>}  <Rt>, [SP{, #{+}<imm>}]

</div>

###### Decode for this encoding

<div>

    let t : integer = UInt(Rt);
    let n : integer = 13;
    let imm32 : bits(32) = ZeroExtend{32}(imm8::‘00’);
    let index : boolean = TRUE;
    let add : boolean = TRUE;
    let wback : boolean = FALSE;

</div>

###### T3

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d8d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d8d" />

</div>

###### Encoding

<div>

    STR{<c>}{<q>}  <Rt>, [<Rn> {, #{+}<imm>}]

</div>

<div>

    STR{<c>}.W  <Rt>, [<Rn> {, #{+}<imm>}] // (<Rt>, <Rn>, <imm> can be represented in T1 or T2)

</div>

###### Decode for this encoding

<div>

    if Rn == ‘1111’ then Undefined(); end;
    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm12);
    let index : boolean = TRUE;
    let add : boolean = TRUE;
    let wback : boolean = FALSE;
    if t == 15 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `t == 15`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction performs the store using the specified addressing mode but the value corresponding to R15 is <span class="small">UNKNOWN</span>.

###### T4

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a0d2?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a0d2" />

</div>

###### Encoding for the Offset variant

Applies when `(P == '1' && U == '0' && W == '0')`

<div>

    STR{<c>}{<q>}  <Rt>, [<Rn> {, #-<imm>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(P == '0' && W == '1')`

<div>

    STR{<c>}{<q>}  <Rt>, [<Rn>], #{+/-}<imm>

</div>

###### Encoding for the Pre-indexed variant

Applies when `(P == '1' && W == '1')`

<div>

    STR{<c>}{<q>}  <Rt>, [<Rn>, #{+/-}<imm>]!

</div>

###### Decode for all variants of this encoding

<div>

    if P == ‘1’ && U == ‘1’ && W == ‘0’ then See(“STRT”); end;
    if Rn == ‘1111’ || (P == ‘0’ && W == ‘0’) then Undefined(); end;
    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm8);
    let index : boolean = (P == ‘1’);
    let add : boolean = (U == ‘1’);
    let wback : boolean = (W == ‘1’);
    if t == 15 || (wback && n == t) then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `wback && n == t`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction executes but the value stored is <span class="small">UNKNOWN</span>.

If `t == 15`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction performs the store using the specified addressing mode but the value corresponding to R15 is <span class="small">UNKNOWN</span>.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_str_i_c__5">​</a> <a href="" id="isa_str_i_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_str_i_qw_option">​</a> <a href="" id="isa_str_i_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rt\>  
<a href="" id="isa_str_i_rt__6">​</a>

For the “A1” variants: is the general-purpose register to be transferred, encoded in the “Rt” field. The PC can be used, but this is deprecated.

<a href="" id="isa_str_i_rt__8">​</a>

For the “T1”, “T2”, “T3”, and “T4” variants: is the general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_str_i_rn__15">​</a>

For the “A1” variants: is the general-purpose base register, encoded in the “Rn” field. The PC can be used in the offset variant, but this is deprecated.

<a href="" id="isa_str_i_rn__14">​</a>

For the “T1”, “T3”, and “T4” variants: is the general-purpose base register, encoded in the “Rn” field.

<!-- -->

+/-  
<a href="" id="isa_str_i_plus_or_minus_option">​</a>

Specifies the offset is added to or subtracted from the base register, defaulting to + if omitted and encoded in “U”:

| **U** | **+/-** |
|-------|---------|
| `0`   | `-`     |
| `1`   | `+`     |

<!-- -->

\<imm\>  
<a href="" id="isa_str_i_imm__25">​</a>

For the “A1” variants: is the 12-bit unsigned immediate byte offset, in the range 0 to 4095, defaulting to 0 if omitted, and encoded in the “imm12” field.

<a href="" id="isa_str_i_imm__120">​</a>

For the “T1” variant: is the optional positive unsigned immediate byte offset, a multiple of 4, in the range 0 to 124, defaulting to 0 and encoded in the “imm5” field as \<imm\>/4.

<a href="" id="isa_str_i_imm__123">​</a>

For the “T2” variant: is the optional positive unsigned immediate byte offset, a multiple of 4, in the range 0 to 1020, defaulting to 0 and encoded in the “imm8” field as \<imm\>/4.

<a href="" id="isa_str_i_imm__135">​</a>

For the “T3” variants: is an optional 12-bit unsigned immediate byte offset, in the range 0 to 4095, defaulting to 0 and encoded in the “imm12” field.

<a href="" id="isa_str_i_imm__134">​</a>

For the “T4” variants: is an 8-bit unsigned immediate byte offset, in the range 0 to 255, defaulting to 0 if omitted, and encoded in the “imm8” field.

<!-- -->

+  
<a href="" id="isa_str_i_opt_plus__2">​</a>

Specifies the offset is added to the base register.

###### Alias Conditions

| **Alias**                | **Of variant**   | **Is preferred when**                                                         |
|--------------------------|------------------|-------------------------------------------------------------------------------|
| `PUSH (single register)` | `A1 Pre-indexed` | `P == '1' && U == '0' && W == '1' && Rn == '1101' && imm12 == '000000000100'` |
| `PUSH (single register)` | `T4 Pre-indexed` | `Rn == '1101' && P == '1' && U == '0' && W == '1' && imm8 == '00000100'`      |

###### Operation

<div>

    if CurrentInstrSet() == InstrSet_A32 then
        if ConditionPassed() then
            EncodingSpecificOperations();
            let offset_addr : bits(32) = if add then (R(n) + imm32) else (R(n) - imm32);
            let address : bits(32) = if index then offset_addr else R(n);
            MemU{32}(address) = if t == 15 then PCStoreValue() else R(t);
            if wback then R(n) = offset_addr; end;
        end;
    else
        if ConditionPassed() then
            EncodingSpecificOperations();
            let offset_addr : bits(32) = if add then (R(n) + imm32) else (R(n) - imm32);
            let address : bits(32) = if index then offset_addr else R(n);
            MemU{32}(address) = R(t);
            if wback then R(n) = offset_addr; end;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
