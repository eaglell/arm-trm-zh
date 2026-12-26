##### ​C5.1.3 op0 == 0b00,
architectural hints, barriers and CLREX, and PSTATE access

##### C5.1.3 op0 == `0b00`, architectural hints, barriers and CLREX, and PSTATE access

The encoding of the `op0` == `0b00` group of instructions is:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7a5?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7a5" />

</div>

This encoding is subdivided further by `CRn`:

`0b0010`  
See <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-3-op0----0b00--architectural-hints--barriers-and-CLREX--and-PSTATE-access?lang=en#beibgcib" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-3-op0----0b00--architectural-hints--barriers-and-CLREX--and-PSTATE-access?lang=en#beibgcib">Architectural hint instructions</a>.

`0b0011`  
See <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-3-op0----0b00--architectural-hints--barriers-and-CLREX--and-PSTATE-access?lang=en#beieabig" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-3-op0----0b00--architectural-hints--barriers-and-CLREX--and-PSTATE-access?lang=en#beieabig">Barriers and CLREX</a>.

`0b0100`  
See <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-3-op0----0b00--architectural-hints--barriers-and-CLREX--and-PSTATE-access?lang=en#beicfdag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-3-op0----0b00--architectural-hints--barriers-and-CLREX--and-PSTATE-access?lang=en#beicfdag">Instructions for accessing the PSTATE fields</a>.

###### C5.1.3.1 Architectural hint instructions

Within the `op0` == `0b00` encodings, the architectural hint instructions are identified by `CRn` having the value `0b0010`.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_hinte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_hinte">FEAT_HINTE</a> is implemented, the architectural hint encoding space is:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a05a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a05a" />

</div>

Otherwise, the architectural hint encoding space is:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a59f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a59f" />

</div>

When `(L == 0b0 && imm3 == 0b011 && Rt == 0b11111)`, the value of `op<6:0>` determines the hint instruction, as follows:

`0b0000000`  
`NOP` instruction.

`0b0000001`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-513-YIELD?lang=en#isa_yield" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-513-YIELD?lang=en#isa_yield"><code>YIELD</code></a> instruction.

`0b0000010`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-507-WFE?lang=en#isa_wfe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-507-WFE?lang=en#isa_wfe"><code>WFE</code></a> instruction.

`0b0000011`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-509-WFI?lang=en#isa_wfi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-509-WFI?lang=en#isa_wfi"><code>WFI</code></a> instruction.

`0b0000100`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-369-SEV?lang=en#isa_sev" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-369-SEV?lang=en#isa_sev"><code>SEV</code></a> instruction.

`0b0000101`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-370-SEVL?lang=en#isa_sevl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-370-SEVL?lang=en#isa_sevl"><code>SEVL</code></a> instruction.

`0b0000110`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-149-DGH?lang=en#isa_dgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-149-DGH?lang=en#isa_dgh"><code>DGH</code></a> instruction.

`0b0000111`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-512-XPACD--XPACI--XPACLRI?lang=en#isa_xpac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-512-XPACD--XPACI--XPACLRI?lang=en#isa_xpac"><code>XPACD, XPACI, XPACLRI</code></a> instruction.

`0b0001000`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-308-PACIA--PACIA1716--PACIASP--PACIAZ--PACIZA?lang=en#isa_pacia" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-308-PACIA--PACIA1716--PACIASP--PACIAZ--PACIZA?lang=en#isa_pacia"><code>PACIA, PACIA1716, PACIASP, PACIAZ, PACIZA</code></a> instruction, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-308-PACIA--PACIA1716--PACIASP--PACIAZ--PACIZA?lang=en#isa_pacia1716_hi_hints" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-308-PACIA--PACIA1716--PACIASP--PACIAZ--PACIZA?lang=en#isa_pacia1716_hi_hints">PACIA1716 variant</a>.

`0b0001010`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-311-PACIB--PACIB1716--PACIBSP--PACIBZ--PACIZB?lang=en#isa_pacib" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-311-PACIB--PACIB1716--PACIBSP--PACIBZ--PACIZB?lang=en#isa_pacib"><code>PACIB, PACIB1716, PACIBSP, PACIBZ, PACIZB</code></a> instruction, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-311-PACIB--PACIB1716--PACIBSP--PACIBZ--PACIZB?lang=en#isa_pacib1716_hi_hints" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-311-PACIB--PACIB1716--PACIBSP--PACIBZ--PACIZB?lang=en#isa_pacib1716_hi_hints">PACIB1716 variant</a>.

`0b0001100`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-25-AUTIA--AUTIA1716--AUTIASP--AUTIAZ--AUTIZA?lang=en#isa_autia" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-25-AUTIA--AUTIA1716--AUTIASP--AUTIAZ--AUTIZA?lang=en#isa_autia"><code>AUTIA, AUTIA1716, AUTIASP, AUTIAZ, AUTIZA</code></a> instruction, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-25-AUTIA--AUTIA1716--AUTIASP--AUTIAZ--AUTIZA?lang=en#isa_autia1716_hi_hints" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-25-AUTIA--AUTIA1716--AUTIASP--AUTIAZ--AUTIZA?lang=en#isa_autia1716_hi_hints">AUTIA1716 variant</a>.

`0b0001110`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-29-AUTIB--AUTIB1716--AUTIBSP--AUTIBZ--AUTIZB?lang=en#isa_autib" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-29-AUTIB--AUTIB1716--AUTIBSP--AUTIBZ--AUTIZB?lang=en#isa_autib"><code>AUTIB, AUTIB1716, AUTIBSP, AUTIBZ, AUTIZB</code></a> instruction, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-29-AUTIB--AUTIB1716--AUTIBSP--AUTIBZ--AUTIZB?lang=en#isa_autib1716_hi_hints" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-29-AUTIB--AUTIB1716--AUTIBSP--AUTIBZ--AUTIZB?lang=en#isa_autib1716_hi_hints">AUTIB1716 variant</a>.

`0b0010000`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-159-ESB?lang=en#isa_esb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-159-ESB?lang=en#isa_esb"><code>ESB</code></a> instruction.

<!-- -->

`0b0010001`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-321-PSB?lang=en#isa_psb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-321-PSB?lang=en#isa_psb"><code>PSB</code></a> instruction.

<!-- -->

`0b0010010`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb"><code>TSB</code></a> instruction.

`0b0010100`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-137-CSDB?lang=en#isa_csdb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-137-CSDB?lang=en#isa_csdb"><code>CSDB</code></a> instruction.

<!-- -->

`0b0010110`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-88-CLRBHB?lang=en#isa_clrbhb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-88-CLRBHB?lang=en#isa_clrbhb"><code>CLRBHB</code></a> instruction.

<!-- -->

`0b0011000`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-308-PACIA--PACIA1716--PACIASP--PACIAZ--PACIZA?lang=en#isa_pacia" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-308-PACIA--PACIA1716--PACIASP--PACIAZ--PACIZA?lang=en#isa_pacia"><code>PACIA, PACIA1716, PACIASP, PACIAZ, PACIZA</code></a> instruction, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-308-PACIA--PACIA1716--PACIASP--PACIAZ--PACIZA?lang=en#isa_paciaz_hi_hints" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-308-PACIA--PACIA1716--PACIASP--PACIAZ--PACIZA?lang=en#isa_paciaz_hi_hints">PACIAZ variant</a>.

`0b0011001`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-308-PACIA--PACIA1716--PACIASP--PACIAZ--PACIZA?lang=en#isa_pacia" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-308-PACIA--PACIA1716--PACIASP--PACIAZ--PACIZA?lang=en#isa_pacia"><code>PACIA, PACIA1716, PACIASP, PACIAZ, PACIZA</code></a> instruction, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-308-PACIA--PACIA1716--PACIASP--PACIAZ--PACIZA?lang=en#isa_paciasp_hi_hints" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-308-PACIA--PACIA1716--PACIASP--PACIAZ--PACIZA?lang=en#isa_paciasp_hi_hints">PACIASP variant</a>.

`0b0011010`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-311-PACIB--PACIB1716--PACIBSP--PACIBZ--PACIZB?lang=en#isa_pacib" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-311-PACIB--PACIB1716--PACIBSP--PACIBZ--PACIZB?lang=en#isa_pacib"><code>PACIB, PACIB1716, PACIBSP, PACIBZ, PACIZB</code></a> instruction, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-311-PACIB--PACIB1716--PACIBSP--PACIBZ--PACIZB?lang=en#isa_pacibz_hi_hints" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-311-PACIB--PACIB1716--PACIBSP--PACIBZ--PACIZB?lang=en#isa_pacibz_hi_hints">PACIBZ variant</a>.

`0b0011011`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-311-PACIB--PACIB1716--PACIBSP--PACIBZ--PACIZB?lang=en#isa_pacib" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-311-PACIB--PACIB1716--PACIBSP--PACIBZ--PACIZB?lang=en#isa_pacib"><code>PACIB, PACIB1716, PACIBSP, PACIBZ, PACIZB</code></a> instruction, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-311-PACIB--PACIB1716--PACIBSP--PACIBZ--PACIZB?lang=en#isa_pacibsp_hi_hints" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-311-PACIB--PACIB1716--PACIBSP--PACIBZ--PACIZB?lang=en#isa_pacibsp_hi_hints">PACIBSP variant</a>.

`0b0011100`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-25-AUTIA--AUTIA1716--AUTIASP--AUTIAZ--AUTIZA?lang=en#isa_autia" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-25-AUTIA--AUTIA1716--AUTIASP--AUTIAZ--AUTIZA?lang=en#isa_autia"><code>AUTIA, AUTIA1716, AUTIASP, AUTIAZ, AUTIZA</code></a> instruction, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-25-AUTIA--AUTIA1716--AUTIASP--AUTIAZ--AUTIZA?lang=en#isa_autiaz_hi_hints" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-25-AUTIA--AUTIA1716--AUTIASP--AUTIAZ--AUTIZA?lang=en#isa_autiaz_hi_hints">AUTIAZ variant</a>.

`0b0011101`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-25-AUTIA--AUTIA1716--AUTIASP--AUTIAZ--AUTIZA?lang=en#isa_autia" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-25-AUTIA--AUTIA1716--AUTIASP--AUTIAZ--AUTIZA?lang=en#isa_autia"><code>AUTIA, AUTIA1716, AUTIASP, AUTIAZ, AUTIZA</code></a> instruction, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-25-AUTIA--AUTIA1716--AUTIASP--AUTIAZ--AUTIZA?lang=en#isa_autiasp_hi_hints" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-25-AUTIA--AUTIA1716--AUTIASP--AUTIAZ--AUTIZA?lang=en#isa_autiasp_hi_hints">AUTIASP variant</a>.

`0b0011110`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-29-AUTIB--AUTIB1716--AUTIBSP--AUTIBZ--AUTIZB?lang=en#isa_autib" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-29-AUTIB--AUTIB1716--AUTIBSP--AUTIBZ--AUTIZB?lang=en#isa_autib"><code>AUTIB, AUTIB1716, AUTIBSP, AUTIBZ, AUTIZB</code></a> instruction, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-29-AUTIB--AUTIB1716--AUTIBSP--AUTIBZ--AUTIZB?lang=en#isa_autibz_hi_hints" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-29-AUTIB--AUTIB1716--AUTIBSP--AUTIBZ--AUTIZB?lang=en#isa_autibz_hi_hints">AUTIBZ variant</a>.

`0b0011111`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-29-AUTIB--AUTIB1716--AUTIBSP--AUTIBZ--AUTIZB?lang=en#isa_autib" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-29-AUTIB--AUTIB1716--AUTIBSP--AUTIBZ--AUTIZB?lang=en#isa_autib"><code>AUTIB, AUTIB1716, AUTIBSP, AUTIBZ, AUTIZB</code></a> instruction, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-29-AUTIB--AUTIB1716--AUTIBSP--AUTIBZ--AUTIZB?lang=en#isa_autibsp_hi_hints" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-29-AUTIB--AUTIB1716--AUTIBSP--AUTIBZ--AUTIZB?lang=en#isa_autibsp_hi_hints">AUTIBSP variant</a>.

<!-- -->

`0b0100xx0`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-50-BTI?lang=en#isa_bti" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-50-BTI?lang=en#isa_bti"><code>BTI</code></a> instruction.

`0b0101000`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-85-CHKFEAT?lang=en#isa_chkfeat" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-85-CHKFEAT?lang=en#isa_chkfeat"><code>CHKFEAT</code></a> instruction.

`0b011000x`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-429-STSHH?lang=en#isa_stshh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-429-STSHH?lang=en#isa_stshh"><code>STSHH</code></a> instruction.

`0b011001x`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-371-SHUH?lang=en#isa_shuh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-371-SHUH?lang=en#isa_shuh"><code>SHUH</code></a> instruction.

`0b0110100`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-395-STCPH?lang=en#isa_stcph" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-395-STCPH?lang=en#isa_stcph"><code>STCPH</code></a> instruction.

These instructions are described in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions?lang=en#autogen_instructions_a64_base" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions?lang=en#autogen_instructions_a64_base">A64 Base Instruction Descriptions</a>.

> #### Note
>
> - In an implementation without <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_hinte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_hinte">FEAT_HINTE</a>, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_hinte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_hinte">FEAT_HINTE</a> encodings except `(L == 0b0 && imm3 == 0b011 && Rt == 0b11111)` are <span class="small">UNDEFINED</span>.
>
> - The operations of the A64 instructions for architectural hints are identical to the corresponding T32 and A32 instructions.

For more information about:

- The `WFE`, `WFI`, `SEV`, and `SEVL` instructions, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state?lang=en#beicbjid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state?lang=en#beicbjid">Mechanisms for entering a low-power state</a>.

- The `YIELD` instruction, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0?lang=en#cfigggii" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0?lang=en#cfigggii">Software control features and EL0</a>.

- The `STSHH` instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-4-Use-of-the-FEAT-PCDPHINT-STSHH-and-PRFM-IR-hint-instructions?lang=en#stshh__prfm_ir_immediate__usage" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-4-Use-of-the-FEAT-PCDPHINT-STSHH-and-PRFM-IR-hint-instructions?lang=en#stshh__prfm_ir_immediate__usage">Use of the FEAT_PCDPHINT STSHH and PRFM IR (immediate) instructions</a>.

- The `SHUH` and `STCPH` instructions, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-5-Use-of-the-FEAT-CMH-SHUH-and-STCPH-hint-instructions?lang=en#shuh__stcph__usage" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-5-Use-of-the-FEAT-CMH-SHUH-and-STCPH-hint-instructions?lang=en#shuh__stcph__usage">Use of the FEAT_CMH SHUH and STCPH hint instructions</a>.

<!-- -->

###### C5.1.3.2 Barriers and CLREX

Within the `op0` == `0b00` encodings, the barriers and `CLREX` instructions are identified by `CRn` having the value `0b0011`. The encoding of these instructions is:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5ff?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5ff" />

</div>

The value of `op2` determines the instruction, as follows:

`0b001`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb"><code>DSB</code></a> instruction, Memory nXS barrier variant.

`0b010`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-89-CLREX?lang=en#isa_clrex" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-89-CLREX?lang=en#isa_clrex"><code>CLREX</code></a> instruction.

`0b100`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb"><code>DSB</code></a> instruction, Memory barrier variant.

`0b101`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-150-DMB?lang=en#isa_dmb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-150-DMB?lang=en#isa_dmb"><code>DMB</code></a> instruction.

`0b110`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-178-ISB?lang=en#isa_isb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-178-ISB?lang=en#isa_isb"><code>ISB</code></a> instruction.

`0b111`  
<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-353-SB?lang=en#isa_sb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-353-SB?lang=en#isa_sb"><code>SB</code></a> instruction.

`0b000`; `0b011`  
<span class="small">UNDEFINED</span>.

These instructions are described in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions?lang=en#autogen_instructions_a64_base" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions?lang=en#autogen_instructions_a64_base">A64 Base Instruction Descriptions</a>.

> #### Note
>
> - Instruction encodings for barriers and CLREX are <span class="small">UNDEFINED</span> if bits\[4:0\] are not set to `0b11111`.
>
> - The operations of the A64 instructions for barriers and `CLREX` are identical to the corresponding T32 and A32 instructions.

For more information about:

- The barrier instructions, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers?lang=en#beigfafg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers?lang=en#beigfafg">Memory barriers</a>.

- The `CLREX` instruction, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores?lang=en#chdcgdja" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-12-Synchronization-and-semaphores?lang=en#chdcgdja">Synchronization and semaphores</a>.

###### C5.1.3.3 Instructions for accessing the PSTATE fields

Within the `op0` == `0b00` encodings, the instructions that can be used to modify <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a> fields directly are identified by `CRn` having the value `0b0100`. The encoding of these instructions is shown in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-3-op0----0b00--architectural-hints--barriers-and-CLREX--and-PSTATE-access?lang=en#fig_babhdjfda8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-3-op0----0b00--architectural-hints--barriers-and-CLREX--and-PSTATE-access?lang=en#fig_babhdjfda8">Figure C5-1</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-3-op0----0b00--architectural-hints--barriers-and-CLREX--and-PSTATE-access?lang=en#fig_babjhbahh0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-3-op0----0b00--architectural-hints--barriers-and-CLREX--and-PSTATE-access?lang=en#fig_babjhbahh0">Figure C5-2</a>:

<div id="fig_babhdjfda8" class="documents-fignone">

<div>

<span class="documents-figcap">Figure C5-1 Instructions using \#Imm4</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8afc4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8afc4" alt="Instructions using #Imm4" />

</div>

<div id="fig_babjhbahh0" class="documents-fignone">

<div>

<span class="documents-figcap">Figure C5-2 Instructions using \#Imm1</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a6bb?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a6bb" alt="Instructions using #Imm1" />

</div>

These instructions are:

        CFINV                 ; Inverts the value of PSTATE.C
        MSR DAIFSet, #Imm4    ; Used to set any or all of DAIF to 1
        MSR DAIFClr, #Imm4    ; Used to clear any or all of DAIF to 0
        MSR SPSel, #Imm4      ; Used to select the Stack Pointer, between SP_EL0 and SP_ELx
        MSR UAO, #Imm4        ; Used to set the value of PSTATE.UAO
        MSR PAN, #Imm4        ; Used to set the value of PSTATE.PAN
        MSR DIT, #Imm4        ; Used to set the value of PSTATE.DIT
        MSR SSBS, #Imm4       ; Used to set the value of PSTATE.SSBS
        MSR TCO, #Imm4        ; Used to set the value of PSTATE.TCO
        MSR ALLINT, #Imm1     ; Used to set the value of PSTATE.ALLINT

The value of `op2` selects the instruction form, which defines the constraints on the values of the `op1` and `Imm4` or `Imm1` arguments, as follows:

`op2` == `0b000`  
Selects the `CFINV` instruction.

`op2` == `0b011`  
Selects the `MSR UAO` instruction.

`op2` == `0b100`  
Selects the `MSR PAN` instruction.

`op2` == `0b101`  
Selects the `MSR SPSel` instruction.

`op2` == `0b001`  
Selects the `MSR SSBS` instruction.

`op2` == `0b010`  
Selects the `MSR DIT` instruction.

<!-- -->

`op2` == `0b100`  
Selects the `MSR TCO` instruction.

<!-- -->

`op2` == `0b110`  
Selects the `MSR DAIFSet` instruction, that sets the specified <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.{D, A, I, F} bits to 1.

`op2` == `0b111`  
Selects the `MSR DAIFClr` instruction, that clears the specified <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.{D, A, I, F} bits to 0.

<!-- -->

`op2` == `0b000`  
Selects the `MSR ALLINT` instruction.

All other combinations of `op1` and `op2` are reserved, and the corresponding instructions are <span class="small">UNDEFINED</span>.

> #### Note
>
> For <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a> updates, instruction encodings with bits\[4:0\] not set to `0b11111` are <span class="small">UNDEFINED</span>.

Writes to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a> occur in program order without the need for additional synchronization. Changing <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.SP to use <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0">SP_EL0</a> synchronizes any updates to <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0">SP_EL0</a> that have been written by an `MSR` to <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0">SP_EL0</a>, without the need for additional synchronization.
