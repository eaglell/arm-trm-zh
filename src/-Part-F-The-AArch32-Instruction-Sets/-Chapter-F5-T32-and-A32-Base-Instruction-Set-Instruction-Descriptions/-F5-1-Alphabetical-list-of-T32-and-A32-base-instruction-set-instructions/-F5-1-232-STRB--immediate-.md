##### ​F5.1.232 STRB (immediate)

##### F5.1.232 STRB (immediate)

Store Register Byte (immediate) calculates an address from a base register value and an immediate offset, and stores a byte from a register to memory. It can use offset, post-indexed, or pre-indexed addressing. For information about memory accesses, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf">Memory accesses</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-232-STRB--immediate-?lang=en#isa_strb_i_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-232-STRB--immediate-?lang=en#isa_strb_i_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-232-STRB--immediate-?lang=en#isa_strb_i_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-232-STRB--immediate-?lang=en#isa_strb_i_iclass_t1">T1</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-232-STRB--immediate-?lang=en#isa_strb_i_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-232-STRB--immediate-?lang=en#isa_strb_i_iclass_t2">T2</a>, and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-232-STRB--immediate-?lang=en#isa_strb_i_iclass_t3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-232-STRB--immediate-?lang=en#isa_strb_i_iclass_t3">T3</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e3b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e3b" />

</div>

###### Encoding for the Offset variant

Applies when `(P == '1' && W == '0')`

<div>

    STRB{<c>}{<q>}  <Rt>, [<Rn> {, #{+/-}<imm>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(P == '0' && W == '0')`

<div>

    STRB{<c>}{<q>}  <Rt>, [<Rn>], #{+/-}<imm>

</div>

###### Encoding for the Pre-indexed variant

Applies when `(P == '1' && W == '1')`

<div>

    STRB{<c>}{<q>}  <Rt>, [<Rn>, #{+/-}<imm>]!

</div>

###### Decode for all variants of this encoding

<div>

    if P == ‘0’ && W == ‘1’ then See(“STRBT”); end;
    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm12);
    let index : boolean = (P == ‘1’);
    let add : boolean = (U == ‘1’);
    let wback : boolean = (P == ‘0’) || (W == ‘1’);
    if t == 15 then UnpredictableProcedure(); end;
    if wback && (n == 15 || n == t) then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `t == 15`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction performs the store using the specified addressing mode but the value corresponding to R15 is <span class="small">UNKNOWN</span>.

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

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a061?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a061" />

</div>

###### Encoding

<div>

    STRB{<c>}{<q>}  <Rt>, [<Rn> {, #{+}<imm>}]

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

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ea1?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ea1" />

</div>

###### Encoding

<div>

    STRB{<c>}{<q>}  <Rt>, [<Rn> {, #{+}<imm>}]

</div>

<div>

    STRB{<c>}.W  <Rt>, [<Rn> {, #{+}<imm>}] // (<Rt>, <Rn>, <imm> can be represented in T1)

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
    // Armv8-A removes UNPREDICTABLE for R13
    if t == 15 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `t == 15`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction performs the store using the specified addressing mode but the value corresponding to R15 is <span class="small">UNKNOWN</span>.

###### T3

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3a2?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3a2" />

</div>

###### Encoding for the Offset variant

Applies when `(P == '1' && U == '0' && W == '0')`

<div>

    STRB{<c>}{<q>}  <Rt>, [<Rn> {, #-<imm>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(P == '0' && W == '1')`

<div>

    STRB{<c>}{<q>}  <Rt>, [<Rn>], #{+/-}<imm>

</div>

###### Encoding for the Pre-indexed variant

Applies when `(P == '1' && W == '1')`

<div>

    STRB{<c>}{<q>}  <Rt>, [<Rn>, #{+/-}<imm>]!

</div>

###### Decode for all variants of this encoding

<div>

    if P == ‘1’ && U == ‘1’ && W == ‘0’ then See(“STRBT”); end;
    if Rn == ‘1111’ || (P == ‘0’ && W == ‘0’) then Undefined(); end;
    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm8);
    let index : boolean = (P == ‘1’);
    let add : boolean = (U == ‘1’);
    let wback : boolean = (W == ‘1’);
    // Armv8-A removes UNPREDICTABLE for R13
    if t == 15 || (wback && n == t) then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `t == 15`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction performs the store using the specified addressing mode but the value corresponding to R15 is <span class="small">UNKNOWN</span>.

If `wback && n == t`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction executes but the value stored is <span class="small">UNKNOWN</span>.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_strb_i_c__5">​</a> <a href="" id="isa_strb_i_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_strb_i_qw_option">​</a> <a href="" id="isa_strb_i_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rt\>  
<a href="" id="isa_strb_i_rt">​</a>

Is the general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_strb_i_rn__15">​</a>

For the “A1” variants: is the general-purpose base register, encoded in the “Rn” field. The PC can be used in the offset variant, but this is deprecated.

<a href="" id="isa_strb_i_rn__14">​</a>

For the “T1”, “T2”, and “T3” variants: is the general-purpose base register, encoded in the “Rn” field.

<!-- -->

+/-  
<a href="" id="isa_strb_i_plus_or_minus_option">​</a>

Specifies the offset is added to or subtracted from the base register, defaulting to + if omitted and encoded in “U”:

| **U** | **+/-** |
|-------|---------|
| `0`   | `-`     |
| `1`   | `+`     |

<!-- -->

\<imm\>  
<a href="" id="isa_strb_i_imm__25">​</a>

For the “A1” variants: is the 12-bit unsigned immediate byte offset, in the range 0 to 4095, defaulting to 0 if omitted, and encoded in the “imm12” field.

<a href="" id="isa_strb_i_imm__121">​</a>

For the “T1” variant: is an optional 5-bit unsigned immediate byte offset, in the range 0 to 31, defaulting to 0 and encoded in the “imm5” field.

<a href="" id="isa_strb_i_imm__135">​</a>

For the “T2” variants: is an optional 12-bit unsigned immediate byte offset, in the range 0 to 4095, defaulting to 0 and encoded in the “imm12” field.

<a href="" id="isa_strb_i_imm__134">​</a>

For the “T3” variants: is an 8-bit unsigned immediate byte offset, in the range 0 to 255, defaulting to 0 if omitted, and encoded in the “imm8” field.

<!-- -->

+  
<a href="" id="isa_strb_i_opt_plus__2">​</a>

Specifies the offset is added to the base register.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let offset_addr : bits(32) = if add then (R(n) + imm32) else (R(n) - imm32);
        let address : bits(32) = if index then offset_addr else R(n);
        MemU{8}(address) = R(t)[7:0];
        if wback then R(n) = offset_addr; end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
