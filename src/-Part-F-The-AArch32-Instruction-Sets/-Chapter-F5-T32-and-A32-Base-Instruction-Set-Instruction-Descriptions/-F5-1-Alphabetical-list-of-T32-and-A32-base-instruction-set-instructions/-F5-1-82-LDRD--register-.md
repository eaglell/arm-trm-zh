##### ​F5.1.82 LDRD (register)

##### F5.1.82 LDRD (register)

Load Register Dual (register) calculates an address from a base register value and a register offset, loads two words from memory, and writes them to two registers. It can use offset, post-indexed, or pre-indexed addressing. For information about memory accesses, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf">Memory accesses</a>.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898b6?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898b6" />

</div>

###### Encoding for the Offset variant

Applies when `(P == '1' && W == '0')`

<div>

    LDRD{<c>}{<q>}  <Rt>, <Rt2>, [<Rn>, {+/-}<Rm>]

</div>

###### Encoding for the Post-indexed variant

Applies when `(P == '0' && W == '0')`

<div>

    LDRD{<c>}{<q>}  <Rt>, <Rt2>, [<Rn>], {+/-}<Rm>

</div>

###### Encoding for the Pre-indexed variant

Applies when `(P == '1' && W == '1')`

<div>

    LDRD{<c>}{<q>}  <Rt>, <Rt2>, [<Rn>, {+/-}<Rm>]!

</div>

###### Decode for all variants of this encoding

<div>

    if Rt[0] == ‘1’ then UnpredictableProcedure(); end;
    let t : integer = UInt(Rt);
    let t2 : integer = t + 1;
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let index : boolean = (P == ‘1’);
    let add : boolean = (U == ‘1’);
    let wback : boolean = (P == ‘0’) || (W == ‘1’);
    if P == ‘0’ && W == ‘1’ then UnpredictableProcedure(); end;
    if t2 == 15 || m == 15 || m == t || m == t2 then UnpredictableProcedure(); end;
    if wback && (n == 15 || n == t || n == t2) then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `wback && (n == t || n == t2)`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction performs all of the loads using the specified addressing mode and the content of the register that is written back is <span class="small">UNKNOWN</span>. In addition, if an exception occurs during such as instruction, the base address might be corrupted so that the instruction cannot be repeated.

If `P == '0' && W == '1'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes as an `LDRD` using one of offset, post-indexed, or pre-indexed addressing.

If `m == t || m == t2`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction loads register Rm with an <span class="small">UNKNOWN</span> value.

If `Rt<0> == '1'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes with the additional decode: t\<0\> = `'0'`.

- The instruction executes with the additional decode: t2 = t.

- The instruction executes as described, with no change to its behavior and no additional side-effects. This does not apply when Rt == `'1111'`.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_ldrd_r_c__5">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_ldrd_r_qw_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rt\>  
<a href="" id="isa_ldrd_r_rt__4">​</a>

Is the first general-purpose register to be transferred, encoded in the “Rt” field. This register must be even-numbered and not R14.

<!-- -->

\<Rt2\>  
<a href="" id="isa_ldrd_r_rt2__3">​</a>

Is the second general-purpose register to be transferred. This register must be `<R(t+1)>`.

<!-- -->

\<Rn\>  
<a href="" id="isa_ldrd_r_rn__19">​</a>

Is the general-purpose base register, encoded in the “Rn” field. The PC can be used in the offset variant.

<!-- -->

+/-  
<a href="" id="isa_ldrd_r_plus_or_minus_option__3">​</a>

Specifies the index register is added to or subtracted from the base register, defaulting to + if omitted and encoded in “U”:

| **U** | **+/-** |
|-------|---------|
| `0`   | `-`     |
| `1`   | `+`     |

<!-- -->

\<Rm\>  
<a href="" id="isa_ldrd_r_rm__16">​</a>

Is the general-purpose index register, encoded in the “Rm” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let offset_addr : bits(32) = if add then (R(n) + R(m)) else (R(n) - R(m));
        let address : bits(32) = if index then offset_addr else R(n);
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
        if wback then R(n) = offset_addr; end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
