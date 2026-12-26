##### ​F5.1.30
CLRBHB

##### F5.1.30 CLRBHB

Clear Branch History clears the branch history for the current context to the extent that branch history information created before the `CLRBHB` instruction cannot be used by code before the `CLRBHB` instruction to exploitatively control the execution of any indirect branches in code in the current context that appear in program order after the instruction.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-30-CLRBHB?lang=en#isa_clrbhb_a32_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-30-CLRBHB?lang=en#isa_clrbhb_a32_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-30-CLRBHB?lang=en#isa_clrbhb_a32_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-30-CLRBHB?lang=en#isa_clrbhb_a32_iclass_t1">T1</a>).

###### A1

###### (FEAT_CLRBHB)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5eb?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5eb" />

</div>

###### Encoding

<div>

    CLRBHB{<c>}{<q>}

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_CLRBHB) then ExecuteAsNOP(); end;

</div>

###### T1

###### (FEAT_CLRBHB)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa06?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa06" />

</div>

###### Encoding

<div>

    CLRBHB{<c>}{<q>}

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_CLRBHB) then ExecuteAsNOP(); end;

</div>

###### Assembler Symbols

\<c\>  
<a href="" id="isa_clrbhb_a32_c__5">​</a> <a href="" id="isa_clrbhb_a32_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_clrbhb_a32_qw_option">​</a> <a href="" id="isa_clrbhb_a32_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        Hint_CLRBHB();
    end;

</div>
