##### ​F5.1.184 SETPAN

##### F5.1.184 SETPAN

Set Privileged Access Never writes a new value to <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.PAN.

This instruction is available only in privileged mode and it is a NOP when executed in User mode.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-184-SETPAN?lang=en#isa_setpan_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-184-SETPAN?lang=en#isa_setpan_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-184-SETPAN?lang=en#isa_setpan_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-184-SETPAN?lang=en#isa_setpan_iclass_t1">T1</a>).

###### A1

###### (FEAT_PAN)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b01f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b01f" />

</div>

###### Encoding

<div>

    SETPAN{<q>}  #<imm> // (Cannot be conditional)

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_PAN) then Undefined(); end;
    let value : bit = imm1;

</div>

###### T1

###### (FEAT_PAN)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b137?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b137" />

</div>

###### Encoding

<div>

    SETPAN{<q>}  #<imm> // (Not permitted in IT block)

</div>

###### Decode for this encoding

<div>

    if InITBlock() then UnpredictableProcedure(); end;
    if !IsFeatureImplemented(FEAT_PAN) then Undefined(); end;
    let value : bit = imm1;

</div>

###### Assembler Symbols

\<q\>  
<a href="" id="isa_setpan_qw_option">​</a> <a href="" id="isa_setpan_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<imm\>  
<a href="" id="isa_setpan_imm__103">​</a>

Is the unsigned immediate 0 or 1, encoded in the “imm1” field.

###### Operation

<div>

    EncodingSpecificOperations();
    if PSTATE.EL != EL0 then
        PSTATE.PAN = value;
    end;

</div>
