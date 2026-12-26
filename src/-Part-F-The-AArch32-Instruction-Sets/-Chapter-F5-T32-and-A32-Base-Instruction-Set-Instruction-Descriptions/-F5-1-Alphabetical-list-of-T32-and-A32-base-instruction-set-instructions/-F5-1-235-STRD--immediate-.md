##### ​F5.1.235 STRD (immediate)

##### F5.1.235 STRD (immediate)

Store Register Dual (immediate) calculates an address from a base register value and an immediate offset, and stores two words from two registers to memory. It can use offset, post-indexed, or pre-indexed addressing. For information about memory accesses, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf">Memory accesses</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-235-STRD--immediate-?lang=en#isa_strd_i_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-235-STRD--immediate-?lang=en#isa_strd_i_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-235-STRD--immediate-?lang=en#isa_strd_i_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-235-STRD--immediate-?lang=en#isa_strd_i_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b11b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b11b" />

</div>

###### Encoding for the Offset variant

Applies when `(P == '1' && W == '0')`

<div>

    STRD{<c>}{<q>}  <Rt>, <Rt2>, [<Rn> {, #{+/-}<imm>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(P == '0' && W == '0')`

<div>

    STRD{<c>}{<q>}  <Rt>, <Rt2>, [<Rn>], #{+/-}<imm>

</div>

###### Encoding for the Pre-indexed variant

Applies when `(P == '1' && W == '1')`

<div>

    STRD{<c>}{<q>}  <Rt>, <Rt2>, [<Rn>, #{+/-}<imm>]!

</div>

###### Decode for all variants of this encoding

<div>

    if Rt[0] == ‘1’ then UnpredictableProcedure(); end;
    let t : integer = UInt(Rt);
    let t2 : integer = t + 1;
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm4H::imm4L);
    let index : boolean = (P == ‘1’);
    let add : boolean = (U == ‘1’);
    let wback : boolean = (P == ‘0’) || (W == ‘1’);
    if P == ‘0’ && W == ‘1’ then UnpredictableProcedure(); end;
    if wback && (n == 15 || n == t || n == t2) then UnpredictableProcedure(); end;
    if t2 == 15 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `t == 15 || t2 == 15`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction performs the store using the specified addressing mode but the value corresponding to R15 is <span class="small">UNKNOWN</span>.

If `wback && (n == t || n == t2)`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction executes but the value stored is <span class="small">UNKNOWN</span>.

If `wback && n == 15`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes without writeback of the base address.

- The instruction uses the addressing mode described in the equivalent immediate offset instruction.

If `Rt<0> == '1'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes with the additional decode: t\<0\> = `'0'`.

- The instruction executes with the additional decode: t2 = t.

- The instruction executes as described, with no change to its behavior and no additional side-effects. This does not apply when Rt == `'1111'`.

If `P == '0' && W == '1'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes as an `LDRD` using one of offset, post-indexed, or pre-indexed addressing.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b2e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b2e" />

</div>

###### Encoding for the Offset variant

Applies when `(P == '1' && W == '0')`

<div>

    STRD{<c>}{<q>}  <Rt>, <Rt2>, [<Rn> {, #{+/-}<imm>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(P == '0' && W == '1')`

<div>

    STRD{<c>}{<q>}  <Rt>, <Rt2>, [<Rn>], #{+/-}<imm>

</div>

###### Encoding for the Pre-indexed variant

Applies when `(P == '1' && W == '1')`

<div>

    STRD{<c>}{<q>}  <Rt>, <Rt2>, [<Rn>, #{+/-}<imm>]!

</div>

###### Decode for all variants of this encoding

<div>

    if P == ‘0’ && W == ‘0’ then See(“Related encodings”); end;
    let t : integer = UInt(Rt);
    let t2 : integer = UInt(Rt2);
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm8::‘00’);
    let index : boolean = (P == ‘1’);
    let add : boolean = (U == ‘1’);
    let wback : boolean = (W == ‘1’);
    if wback && (n == t || n == t2) then UnpredictableProcedure(); end;
    // Armv8-A removes UNPREDICTABLE for R13
    if n == 15 || t == 15 || t2 == 15 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `t == 15 || t2 == 15`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction performs the store using the specified addressing mode but the value corresponding to R15 is <span class="small">UNKNOWN</span>.

If `wback && (n == t || n == t2)`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction executes but the value stored is <span class="small">UNKNOWN</span>.

If `wback && n == 15`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes without writeback of the base address.

- The instruction uses the addressing mode described in the equivalent immediate offset instruction.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

Related encodings: <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-15-Load-store-dual--load-store-exclusive--load-acquire-store-release--and-table-branch?lang=en#t32_encoding_index_dstd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-15-Load-store-dual--load-store-exclusive--load-acquire-store-release--and-table-branch?lang=en#t32_encoding_index_dstd">Load/store dual, load/store exclusive, table branch</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_strd_i_c__5">​</a> <a href="" id="isa_strd_i_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_strd_i_qw_option">​</a> <a href="" id="isa_strd_i_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rt\>  
<a href="" id="isa_strd_i_rt__3">​</a>

For the “A1” variants: is the first general-purpose register to be transferred, encoded in the “Rt” field. This register must be even-numbered and not R14.

<a href="" id="isa_strd_i_rt__19">​</a>

For the “T1” variants: is the first general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Rt2\>  
<a href="" id="isa_strd_i_rt2__2">​</a>

For the “A1” variants: is the second general-purpose register to be transferred. This register must be `<R(t+1)>`.

<a href="" id="isa_strd_i_rt2__7">​</a>

For the “T1” variants: is the second general-purpose register to be transferred, encoded in the “Rt2” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_strd_i_rn__15">​</a>

For the “A1” variants: is the general-purpose base register, encoded in the “Rn” field. The PC can be used in the offset variant, but this is deprecated.

<a href="" id="isa_strd_i_rn__14">​</a>

For the “T1” variants: is the general-purpose base register, encoded in the “Rn” field.

<!-- -->

+/-  
<a href="" id="isa_strd_i_plus_or_minus_option">​</a>

Specifies the offset is added to or subtracted from the base register, defaulting to + if omitted and encoded in “U”:

| **U** | **+/-** |
|-------|---------|
| `0`   | `-`     |
| `1`   | `+`     |

<!-- -->

\<imm\>  
<a href="" id="isa_strd_i_imm4h_imm4l__2">​</a>

For the “A1” variants: is the 8-bit unsigned immediate byte offset, in the range 0 to 255, defaulting to 0 if omitted, and encoded in the “imm4H:imm4L” field.

<a href="" id="isa_strd_i_imm__131">​</a>

For the “T1” variants: is the unsigned immediate byte offset, a multiple of 4, in the range 0 to 1020, defaulting to 0 if omitted, and encoded in the “imm8” field as \<imm\>/4.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let offset_addr : bits(32) = if add then (R(n) + imm32) else (R(n) - imm32);
        let address : bits(32) = if index then offset_addr else R(n);
        if IsAlignedSize(address, 8) then
            var data : bits(64);
            if BigEndian(AccessType_GPR) then
                data[63:32] = R(t);
                data[31:0] = R(t2);
            else
                data[31:0] = R(t);
                data[63:32] = R(t2);
            end;
            MemA{64}(address) = data;
        else
            MemA{32}(address) = R(t);
            MemA{32}(address+4) = R(t2);
        end;
        if wback then R(n) = offset_addr; end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
