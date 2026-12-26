##### ​F5.1.151 QDSUB

##### F5.1.151 QDSUB

Saturating Double and Subtract subtracts a doubled register value from another register value, and writes the result to the destination register. Both the doubling and the subtraction have their results saturated to the 32-bit signed integer range -2<sup>31</sup> \<= x \<= 2<sup>31</sup> - 1. If saturation occurs in either operation, it sets <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.Q to 1.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-151-QDSUB?lang=en#isa_qdsub_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-151-QDSUB?lang=en#isa_qdsub_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-151-QDSUB?lang=en#isa_qdsub_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-151-QDSUB?lang=en#isa_qdsub_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae4f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae4f" />

</div>

###### Encoding

<div>

    QDSUB{<c>}{<q>}  {<Rd>, }<Rm>, <Rn>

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

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a8df?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a8df" />

</div>

###### Encoding

<div>

    QDSUB{<c>}{<q>}  {<Rd>, }<Rm>, <Rn>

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
<a href="" id="isa_qdsub_c__5">​</a> <a href="" id="isa_qdsub_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_qdsub_qw_option">​</a> <a href="" id="isa_qdsub_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rd\>  
<a href="" id="isa_qdsub_rd">​</a>

Is the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Rm\>  
<a href="" id="isa_qdsub_rm__3">​</a>

Is the first general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_qdsub_rn__7">​</a>

Is the second general-purpose source register, encoded in the “Rn” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let (doubled, sat1) : (bits(32), boolean) = SignedSatQ{32}(2 * SInt(R(n)));
        let (r, sat2) : (bits(32), boolean) = SignedSatQ{32}(SInt(R(m)) - SInt(doubled));
        R(d) = r;
        if sat1 || sat2 then
            PSTATE.Q = ‘1’;
        end;
    end;

</div>
