##### ​F5.1.264 TST (register)

##### F5.1.264 TST (register)

Test (register) performs a bitwise AND operation on a register value and an optionally-shifted register value. It updates the condition flags based on the result, and discards the result.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-264-TST--register-?lang=en#isa_tst_r_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-264-TST--register-?lang=en#isa_tst_r_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-264-TST--register-?lang=en#isa_tst_r_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-264-TST--register-?lang=en#isa_tst_r_iclass_t1">T1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-264-TST--register-?lang=en#isa_tst_r_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-264-TST--register-?lang=en#isa_tst_r_iclass_t2">T2</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8adbb?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8adbb" />

</div>

###### Encoding for the Rotate right with extend variant

Applies when `(imm5 == '00000' && stype == '11')`

<div>

    TST{<c>}{<q>}  <Rn>, <Rm>, RRX

</div>

###### Encoding for the Shift or rotate by value variant

Applies when `(!(imm5 == '00000' && stype == '11'))`

<div>

    TST{<c>}{<q>}  <Rn>, <Rm> {, <shift> #<amount>}

</div>

###### Decode for all variants of this encoding

<div>

    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let (shift_t, shift_n) : (SRType, integer) = DecodeImmShift(stype, imm5);

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a33f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a33f" />

</div>

###### Encoding

<div>

    TST{<c>}{<q>}  <Rn>, <Rm>

</div>

###### Decode for this encoding

<div>

    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let shift_t : SRType = SRType_LSL;
    let shift_n : integer = 0;

</div>

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a83d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a83d" />

</div>

###### Encoding for the Rotate right with extend variant

Applies when `(imm3 == '000' && imm2 == '00' && stype == '11')`

<div>

    TST{<c>}{<q>}  <Rn>, <Rm>, RRX

</div>

###### Encoding for the Shift or rotate by value variant

Applies when `(!(imm3 == '000' && imm2 == '00' && stype == '11'))`

<div>

    TST{<c>}{<q>}  <Rn>, <Rm> {, <shift> #<amount>}

</div>

<div>

    TST{<c>}.W  <Rn>, <Rm> // (<Rn>, <Rm> can be represented in T1)

</div>

###### Decode for all variants of this encoding

<div>

    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let (shift_t, shift_n) : (SRType, integer) = DecodeImmShift(stype, imm3::imm2);
    // Armv8-A removes UNPREDICTABLE for R13
    if n == 15 || m == 15 then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_tst_r_c__5">​</a> <a href="" id="isa_tst_r_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_tst_r_qw_option">​</a> <a href="" id="isa_tst_r_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rn\>  
<a href="" id="isa_tst_r_rn__2">​</a>

For the “A1” variants: is the first general-purpose source register, encoded in the “Rn” field. The PC can be used, but this is deprecated.

<a href="" id="isa_tst_r_rn__37">​</a>

For the “T1” and “T2” variants: is the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Rm\>  
<a href="" id="isa_tst_r_rm__4">​</a>

For the “A1” variants: is the second general-purpose source register, encoded in the “Rm” field. The PC can be used, but this is deprecated.

<a href="" id="isa_tst_r_rm__19">​</a>

For the “T1” and “T2” variants: is the second general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<shift\>  
<a href="" id="isa_tst_r_shift_option__5">​</a>

Is the type of shift to be applied to the second source register, encoded in “stype”:

| **stype** | **\<shift\>** |
|-----------|---------------|
| `00`      | `LSL`         |
| `01`      | `LSR`         |
| `10`      | `ASR`         |
| `11`      | `ROR`         |

<!-- -->

\<amount\>  
<a href="" id="isa_tst_r_amount__2">​</a>

For the “A1 Shift or rotate by value” variant: is the shift amount, in the range 1 to 31 (when \<shift\> = LSL or ROR) or 1 to 32 (when \<shift\> = LSR or ASR) encoded in the “imm5” field as \<amount\> modulo 32.

<a href="" id="isa_tst_r_imm3_imm2">​</a>

For the “T2 Shift or rotate by value” variant: is the shift amount, in the range 1 to 31 (when \<shift\> = LSL or ROR) or 1 to 32 (when \<shift\> = LSR or ASR), encoded in the “imm3:imm2” field as \<amount\> modulo 32.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let (shifted, carry) : (bits(32), bit) = Shift_C{32}(R(m), shift_t, shift_n, PSTATE.C);
        let result : bits(32) = R(n) AND shifted;
        PSTATE.N = result[31];
        PSTATE.Z = IsZeroBit{32}(result);
        PSTATE.C = carry;
        // PSTATE.V unchanged
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
