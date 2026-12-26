##### ​F5.1.261 TEQ (register-shifted
register)

##### F5.1.261 TEQ (register-shifted register)

Test Equivalence (register-shifted register) performs a bitwise exclusive-OR operation on a register value and a register-shifted register value. It updates the condition flags based on the result, and discards the result.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8adb8?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8adb8" />

</div>

###### Encoding

<div>

    TEQ{<c>}{<q>}  <Rn>, <Rm>, <type> <Rs>

</div>

###### Decode for this encoding

<div>

    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let s : integer = UInt(Rs);
    let shift_t : SRType = DecodeRegShift(stype);
    if n == 15 || m == 15 || s == 15 then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_teq_rr_c__5">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_teq_rr_qw_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rn\>  
<a href="" id="isa_teq_rr_rn">​</a>

Is the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Rm\>  
<a href="" id="isa_teq_rr_rm">​</a>

Is the second general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<type\>  
<a href="" id="isa_teq_rr_type_option">​</a>

Is the type of shift to be applied to the second source register, encoded in “stype”:

| **stype** | **\<type\>** |
|-----------|--------------|
| `00`      | `LSL`        |
| `01`      | `LSR`        |
| `10`      | `ASR`        |
| `11`      | `ROR`        |

<!-- -->

\<Rs\>  
<a href="" id="isa_teq_rr_rs">​</a>

Is the third general-purpose source register holding a shift amount in its bottom 8 bits, encoded in the “Rs” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let shift_n : integer = UInt(R(s)[7:0]);
        let (shifted, carry) : (bits(32), bit) = Shift_C{32}(R(m), shift_t, shift_n, PSTATE.C);
        let result : bits(32) = R(n) XOR shifted;
        PSTATE.N = result[31];
        PSTATE.Z = IsZeroBit{32}(result);
        PSTATE.C = carry;
        // PSTATE.V unchanged
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
