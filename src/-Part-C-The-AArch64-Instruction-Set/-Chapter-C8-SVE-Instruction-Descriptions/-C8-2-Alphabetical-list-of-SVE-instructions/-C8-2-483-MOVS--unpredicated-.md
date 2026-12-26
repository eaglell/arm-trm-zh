##### ​C8.2.483
MOVS (unpredicated)

##### C8.2.483 MOVS (unpredicated)

Move predicate (unpredicated), setting the condition flags

This instruction reads all elements from the source predicate and places those elements in the destination predicate. This instruction is unpredicated. This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-507-ORRS?lang=en#isa_orrs_p_p_pp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-507-ORRS?lang=en#isa_orrs_p_p_pp">ORRS</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-507-ORRS?lang=en#isa_orrs_p_p_pp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-507-ORRS?lang=en#isa_orrs_p_p_pp">ORRS</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-507-ORRS?lang=en#isa_orrs_p_p_pp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-507-ORRS?lang=en#isa_orrs_p_p_pp">ORRS</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### Setting the condition flags

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a490?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a490" />

</div>

###### Encoding

<div>

    MOVS  <Pd>.B, <Pn>.B

</div>

is equivalent to

<div>

    ORRS  <Pd>.B, <Pn>/Z, <Pn>.B, <Pn>.B

</div>

and is the preferred disassembly when `S == '1' && Pn == Pm && Pm == Pg`.

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_movs_orrs_p_p_pp_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<Pn\>  
<a href="" id="isa_movs_orrs_p_p_pp_pn__3">​</a>

Is the name of the source scalable predicate register, encoded in the “Pn” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-507-ORRS?lang=en#isa_orrs_p_p_pp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-507-ORRS?lang=en#isa_orrs_p_p_pp">ORRS</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-507-ORRS?lang=en#isa_orrs_p_p_pp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-507-ORRS?lang=en#isa_orrs_p_p_pp">ORRS</a> gives the operational information for this instruction.
