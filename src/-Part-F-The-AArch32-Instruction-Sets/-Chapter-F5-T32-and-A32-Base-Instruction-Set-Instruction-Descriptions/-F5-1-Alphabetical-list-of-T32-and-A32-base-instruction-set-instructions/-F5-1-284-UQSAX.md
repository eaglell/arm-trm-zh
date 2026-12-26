##### ​F5.1.284 UQSAX

##### F5.1.284 UQSAX

Unsigned Saturating Subtract and Add with Exchange exchanges the two halfwords of the second operand, performs one unsigned 16-bit integer subtraction and one unsigned 16-bit addition, saturates the results to the 16-bit unsigned integer range 0 \<= x \<= 2<sup>16</sup> - 1, and writes the results to the destination register.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-284-UQSAX?lang=en#isa_uqsax_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-284-UQSAX?lang=en#isa_uqsax_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-284-UQSAX?lang=en#isa_uqsax_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-284-UQSAX?lang=en#isa_uqsax_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa45?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa45" />

</div>

###### Encoding

<div>

    UQSAX{<c>}{<q>}  {<Rd>, }<Rn>, <Rm>

</div>

###### Decode for this encoding

<div>

    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    if d == 15 || n == 15 || m == 15 then UnpredictableProcedure(); end;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89dcc?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89dcc" />

</div>

###### Encoding

<div>

    UQSAX{<c>}{<q>}  {<Rd>, }<Rn>, <Rm>

</div>

###### Decode for this encoding

<div>

    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    // Armv8-A removes UNPREDICTABLE for R13
    if d == 15 || n == 15 || m == 15 then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_uqsax_c__5">​</a> <a href="" id="isa_uqsax_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_uqsax_qw_option">​</a> <a href="" id="isa_uqsax_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rd\>  
<a href="" id="isa_uqsax_rd">​</a>

Is the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_uqsax_rn">​</a>

Is the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Rm\>  
<a href="" id="isa_uqsax_rm">​</a>

Is the second general-purpose source register, encoded in the “Rm” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let sum : integer  = UInt(R(n)[15:0]) + UInt(R(m)[31:16]);
        let diff : integer = UInt(R(n)[31:16]) - UInt(R(m)[15:0]);
        R(d)[15:0]  = UnsignedSat{16}(sum);
        R(d)[31:16] = UnsignedSat{16}(diff);
    end;

</div>
