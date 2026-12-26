##### ​C8.2.477
MOV (vector, unpredicated)

##### C8.2.477 MOV (vector, unpredicated)

Move vector register (unpredicated)

This instruction copies the contents of the source vector register to the destination vector register. This instruction is unpredicated.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-506-ORR--vectors--unpredicated-?lang=en#isa_orr_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-506-ORR--vectors--unpredicated-?lang=en#isa_orr_z_zz">ORR (vectors, unpredicated)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-506-ORR--vectors--unpredicated-?lang=en#isa_orr_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-506-ORR--vectors--unpredicated-?lang=en#isa_orr_z_zz">ORR (vectors, unpredicated)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-506-ORR--vectors--unpredicated-?lang=en#isa_orr_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-506-ORR--vectors--unpredicated-?lang=en#isa_orr_z_zz">ORR (vectors, unpredicated)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898b1?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898b1" />

</div>

###### Encoding

<div>

    MOV  <Zd>.D, <Zn>.D

</div>

is equivalent to

<div>

    ORR  <Zd>.D, <Zn>.D, <Zn>.D

</div>

and is the preferred disassembly when `Zn == Zm`.

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_mov_orr_z_zz_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_mov_orr_z_zz_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-506-ORR--vectors--unpredicated-?lang=en#isa_orr_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-506-ORR--vectors--unpredicated-?lang=en#isa_orr_z_zz">ORR (vectors, unpredicated)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-506-ORR--vectors--unpredicated-?lang=en#isa_orr_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-506-ORR--vectors--unpredicated-?lang=en#isa_orr_z_zz">ORR (vectors, unpredicated)</a> gives the operational information for this instruction.
