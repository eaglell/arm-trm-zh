##### ​C8.2.496
NOT (predicate)

##### C8.2.496 NOT (predicate)

Bitwise invert predicate

This instruction performs a bitwise invert of each Active element of the source predicate, and places the results in the corresponding elements of the destination predicate. Inactive elements in the destination predicate register are set to zero. This instruction does not set the condition flags.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-138-EOR--predicates-?lang=en#isa_eor_p_p_pp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-138-EOR--predicates-?lang=en#isa_eor_p_p_pp">EOR (predicates)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-138-EOR--predicates-?lang=en#isa_eor_p_p_pp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-138-EOR--predicates-?lang=en#isa_eor_p_p_pp">EOR (predicates)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-138-EOR--predicates-?lang=en#isa_eor_p_p_pp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-138-EOR--predicates-?lang=en#isa_eor_p_p_pp">EOR (predicates)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### Not setting the condition flags

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a927?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a927" />

</div>

###### Encoding

<div>

    NOT  <Pd>.B, <Pg>/Z, <Pn>.B

</div>

is equivalent to

<div>

    EOR  <Pd>.B, <Pg>/Z, <Pn>.B, <Pg>.B

</div>

and is the preferred disassembly when `Pm == Pg`.

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_not_eor_p_p_pp_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_not_eor_p_p_pp_pg__2">​</a>

Is the name of the governing scalable predicate register, encoded in the “Pg” field.

<!-- -->

\<Pn\>  
<a href="" id="isa_not_eor_p_p_pp_pn__3">​</a>

Is the name of the source scalable predicate register, encoded in the “Pn” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-138-EOR--predicates-?lang=en#isa_eor_p_p_pp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-138-EOR--predicates-?lang=en#isa_eor_p_p_pp">EOR (predicates)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-138-EOR--predicates-?lang=en#isa_eor_p_p_pp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-138-EOR--predicates-?lang=en#isa_eor_p_p_pp">EOR (predicates)</a> gives the operational information for this instruction.
