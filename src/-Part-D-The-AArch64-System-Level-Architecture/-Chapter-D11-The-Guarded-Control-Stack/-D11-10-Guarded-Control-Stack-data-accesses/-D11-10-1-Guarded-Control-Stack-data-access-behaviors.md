##### ​D11.10.1 Guarded Control Stack data access
behaviors

##### D11.10.1 Guarded Control Stack data access behaviors

<div class="documents-inline-definition-list">

D <sub>NFPLW</sub>  
<div id="nfplw">

A GCS Memory Read effect is a Memory Read effect produced by any of the following instructions:

- A procedure return instruction; to read the data addressed by the current GCS pointer plus any applicable offset.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-163-GCSPOPM?lang=en#isa_gcspopm_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-163-GCSPOPM?lang=en#isa_gcspopm_sysl"><code>GCSPOPM</code></a>; to read the data addressed by the current GCS pointer plus any applicable offset.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl"><code>GCSSS2</code></a>; to read the data addressed by the current GCS pointer plus any applicable offset.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-162-GCSPOPCX?lang=en#isa_gcspopcx_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-162-GCSPOPCX?lang=en#isa_gcspopcx_sys"><code>GCSPOPCX</code></a>; to read the data addressed by the current GCS pointer plus any applicable offset.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-164-GCSPOPX?lang=en#isa_gcspopx_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-164-GCSPOPX?lang=en#isa_gcspopx_sys"><code>GCSPOPX</code></a>; to read the data addressed by the current GCS pointer plus any applicable offset.

A GCS Memory Write effect is a Memory Write effect produced by any of the following:

- A branch with link instruction; to write the data addressed by the current GCS pointer plus any applicable offset.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl"><code>GCSSS2</code></a>; to write the data addressed by a calculation from the data read by the same <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl"><code>GCSSS2</code></a> instruction.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-165-GCSPUSHM?lang=en#isa_gcspushm_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-165-GCSPUSHM?lang=en#isa_gcspushm_sys"><code>GCSPUSHM</code></a>; to write the data addressed by the current GCS pointer plus any applicable offset.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-166-GCSPUSHX?lang=en#isa_gcspushx_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-166-GCSPUSHX?lang=en#isa_gcspushx_sys"><code>GCSPUSHX</code></a>; to write the data addressed by the current GCS pointer plus any applicable offset.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-169-GCSSTR?lang=en#isa_gcsstr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-169-GCSSTR?lang=en#isa_gcsstr"><code>GCSSTR</code></a>; to write the data addressed by the Xn\|SP operand of the instruction, plus any applicable offset.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-170-GCSSTTR?lang=en#isa_gcssttr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-170-GCSSTTR?lang=en#isa_gcssttr"><code>GCSSTTR</code></a>; to write the data addressed by the Xn\|SP operand of the instruction, plus any applicable offset.

- An Overshooting GCS Memory effect; to write the data addressed by the current GCS pointer plus any applicable offset.

A GCS Memory effect is one of the following:

- A GCS Memory Read effect.

- A GCS Memory Write effect.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>MYKCM</sub>  
<div id="mykcm">

A <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect is a Memory effect generated by a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> instruction, to access the data addressed by the Xt operand. A <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect is one of the following:

- A <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory Read effect, which occurs when reading the data.

- A <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory Write effect, which occurs when writing the data.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>MVQYZ</sub>  
<div id="mvqyz">

A <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect is generated by any of the following instructions:

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl"><code>GCSSS2</code></a>.

A <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect provides the ability to manage the ordering and coherency of GCS Memory effects in relation to other Memory effects.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>NHBBP</sub>  
<div id="nhbbp">

A <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_gcs_data_access" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_gcs_data_access">Guarded Control Stack data access</a> is one of the following:

- A GCS Memory effect.

- A <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>QQLCF</sub>  
<div id="qqlcf">

A <span id="gcs_effect">GCS effect</span> is one of the following:

- GCS Memory effect.

- A <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect.

- A <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>CHDJM</sub>  
<div id="chdjm">

A <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> instruction causes a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect.

A <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl"><code>GCSSS2</code></a> instruction causes a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect.

A <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect provides the ability to manage the ordering and coherency of GCS Memory effects in relation to other Memory effects.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FZRGP</sub>  
<div id="fzrgp">

Two effects E1 and E2 to the Same Location follow the same ordering requirements as two Explicit Memory effects to the Same Location if one of the following applies:

- E1 and E2 are both GCS Memory effects.

- E1 is a GCS Memory effect, E2 is an Explicit Memory effect, and there exists a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect E3 such that E1 appears in program-order before E3, and E3 appears in program order before E2.

- E1 is an Explicit Memory effect, E2 is a GCS Memory effect, and there exists a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect E3 such that E1 appears in program-ordered before E3, and E3 appears in program order before E2.

- E1 is a GCS Memory effect and E2 is a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect.

- E1 is a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect and E2 is a GCS Memory effect.

- E1 and E2 are both <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effects.

- E1 is a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect and E2 is an Explicit Memory effect.

- E1 is an Explicit Memory effect and E2 is a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TDLVW</sub>  
<div id="tdlvw">

A <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-10-Guarded-Control-Stack-data-accesses/-D11-10-1-Guarded-Control-Stack-data-access-behaviors?lang=en#gcs_effect" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-10-Guarded-Control-Stack-data-accesses/-D11-10-1-Guarded-Control-Stack-data-access-behaviors?lang=en#gcs_effect">GCS effect</a> E1 is Hardware-required-ordered-before another <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-10-Guarded-Control-Stack-data-accesses/-D11-10-1-Guarded-Control-Stack-data-access-behaviors?lang=en#gcs_effect" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-10-Guarded-Control-Stack-data-accesses/-D11-10-1-Guarded-Control-Stack-data-access-behaviors?lang=en#gcs_effect">GCS effect</a> E2 if one of the following applies:

- E1 is a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect and E2 is a GCS Memory effect. E1 appears in program order before E2.

- E1 is a GCS Memory effect and E2 is a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect. E1 appears in program order before E2.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZRZQM</sub>  
<div id="zrzqm">

A <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-10-Guarded-Control-Stack-data-accesses/-D11-10-1-Guarded-Control-Stack-data-access-behaviors?lang=en#gcs_effect" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-10-Guarded-Control-Stack-data-accesses/-D11-10-1-Guarded-Control-Stack-data-access-behaviors?lang=en#gcs_effect">GCS effect</a> E1 is Barrier-ordered-before an Explicit Memory effect E2, or conversely an Explicit Memory effect E1 is Barrier-ordered-before a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-10-Guarded-Control-Stack-data-accesses/-D11-10-1-Guarded-Control-Stack-data-access-behaviors?lang=en#gcs_effect" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-10-Guarded-Control-Stack-data-accesses/-D11-10-1-Guarded-Control-Stack-data-access-behaviors?lang=en#gcs_effect">GCS effect</a> E2, if the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-10-Guarded-Control-Stack-data-accesses/-D11-10-1-Guarded-Control-Stack-data-access-behaviors?lang=en#gcs_effect" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-10-Guarded-Control-Stack-data-accesses/-D11-10-1-Guarded-Control-Stack-data-access-behaviors?lang=en#gcs_effect">GCS effect</a> is a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> or a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect, E1 appears in program order before E2, and if and only if one of the following applies:

- E1 appears in program order before a DMB FULL effect E3 and E3 appears in program order before E2.

- E1 is the Memory Write effect generated by an atomic instruction with both Acquire and Release semantics.

- E1 is a Memory Read effect (R1) which appears in program order before a DMB LD that appears in program order before E2.

  E1 is a Memory Read effect (R1), except an Implicit Tag Memory Read effect, generated by an instruction with Acquire or AcquirePC semantics.

- E2 is a Memory Write effect (W2) generated by an instruction with Release semantics.

- E1 is a Memory Write effect (W1) which appears in program order before a DMB ST that appears in program order before E2.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YJHMB</sub>  
<div id="yjhmb">

<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> performs a read-modify-write and is therefore subjected to the Atomic-ordered-before ordering requirements and the Atomic axiom.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BGSJM</sub>  
<div id="bgsjm">

<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl"><code>GCSSS2</code></a> performs a Memory Read effect to access the data addressed by the current GCS pointer, which returns address X, and is Intrinsically-ordered-before a Memory Write effect to X by the same <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl"><code>GCSSS2</code></a> instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RCNPD</sub>  
<div id="rcnpd">

The GCS Memory Write effect performed by a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl"><code>GCSSS2</code></a> instruction is Intrinsically-ordered-before the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect from the same <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl"><code>GCSSS2</code></a> instruction.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YJSDD</sub>  
<div id="yjsdd">

As <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl"><code>GCSSS2</code></a> causes a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect, migrating a Guarded Control Stack between PEs does not require an explicit <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> instruction if the Guarded Control Stack is switched using the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl"><code>GCSSS2</code></a> instruction pair.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WFDGZ</sub>  
<div id="wfdgz">

Entry to Debug state or exit from Debug state is not required to cause a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect which means that a debugger needs to Manually cause such an event should such synchronization be required, for example by executing a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> instruction.

</div>

</div>

<div class="documents-inline-definition-list">

G <sub>CXFHZ</sub>  
<div id="cxfhz">

To allow efficient usage of cache lines, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs">FEAT_GCS</a> permits invalidating the dirty cache line contents that are already consumed by the procedure return instructions.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SJPKS</sub>  
<div id="sjpks">

On execution of a GCS Memory effect that is a read access R1 to a Location M and is produced by any of the following instructions, without any exception caused by those instructions, a Memory Write effect is induced to the Location M and the write value is a <span class="small">CONSTRAINED UNPREDICTABLE</span> choice of the following:

- A value that is written to the same Location M, by a GCS Memory effect that is a write access W2 and all of the following are true:

  - W2 is in program order before R1.

  - There is no Memory Write effect W3 to the same Location M, that is not a GCS Memory effect, that exists in Coherence order after W2.

  - There is no write access W4 to the same Location M, and all of the following are true for W4:

    - W4 is a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_gcs_data_access" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_gcs_data_access">Guarded Control Stack data access</a>.

    - W4 is in program order after W2 and in program order before R1.

    - There is a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect that appears in program order after W4 and appears in program order before R1.

- A value that is written to the same Location M, by a Memory Write effect W2 that is not a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_gcs_data_access" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_gcs_data_access">Guarded Control Stack data access</a> and all of the following are true:

  - W2 is in program order before R1.

  - There is no write access W3 to the same Location M, that is not a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_gcs_data_access" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_gcs_data_access">Guarded Control Stack data access</a>, that exists in Coherence order after W2.

  - There is no write access W4 to the same Location M, and all of the following are true for W4:

    - W4 is a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_gcs_data_access" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_gcs_data_access">Guarded Control Stack data access</a>.

    - W4 is in program order after W2 and in program order before R1.

    - There is a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect that appears in program order after W4 and appears in program order before R1.

The induced Memory Write effect is not the same as the one generated by a store instruction or one generated by a Branch with Link instruction. For example, the Memory Write effect:

- Does not cause any exceptions.

- Does not cause the side effects due to the translation.

- Does not affect the state of the local Exclusives monitor.

- Is transparent to translations and watchpoints.

The Memory Write effect is single-copy-atomic at doubleword granularity.

The instructions that can produce the Memory Read effect R1 mentioned above are:

- All procedure return instructions

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-163-GCSPOPM?lang=en#isa_gcspopm_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-163-GCSPOPM?lang=en#isa_gcspopm_sysl"><code>GCSPOPM</code></a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-164-GCSPOPX?lang=en#isa_gcspopx_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-164-GCSPOPX?lang=en#isa_gcspopx_sys"><code>GCSPOPX</code></a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-162-GCSPOPCX?lang=en#isa_gcspopcx_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-162-GCSPOPCX?lang=en#isa_gcspopcx_sys"><code>GCSPOPCX</code></a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl"><code>GCSSS2</code></a>.

> <span class="documents-figcap"> Example D11-1 </span>
>
> <div>
>
> </div>
>
> For example, the `LDR` instruction in the following sequence is permitted to read any one of the following values:
>
> - `0x300`, since this is the value of a permitted induced Memory Write effect due to being the value of the most recent Explicit Memory Write effect.
>
> - `0x10C`, since this is the value of a permitted induced Memory Write effect due to being the value of a recent GCS Memory Write effect.
>
> - `0x110`, since this is the value of a permitted induced Memory Write effect due to being the value of a recent GCS Memory Write effect.
>
> - `0x114`, since this is the value of the most recent GCS Memory Write effect.
>
> - `0x000`, which is a permitted <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-10-Guarded-Control-Stack-data-accesses/-D11-10-1-Guarded-Control-Stack-data-access-behaviors?lang=en#mdterm_overshooting_gcs_memory_effect" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-10-Guarded-Control-Stack-data-accesses/-D11-10-1-Guarded-Control-Stack-data-access-behaviors?lang=en#mdterm_overshooting_gcs_memory_effect">Overshooting GCS Memory effect</a> occurring after the final `RET` in the sequence.
>
>       PC     Instruction
>       0x0F0   STR             ;store 0x200 to an address 0x1000
>       0x0F4   GCSB DSYNC
>       0x0F8   BL              ;store 0xFC to the address 0x1000
>       0x200   RET             ;load from the address 0x1000
>       0x0FC   GCSB DSYNC
>       0x100   STR             ;store 0x300 to the address 0x1000
>       0x104   GCSB DSYNC      ;make STR visible to subsequent load/stores from
>                               ;BL/RET instructions
>       0x108   BL              ;store 0x10C to the address 0x1000
>       0x200   RET             ;load from the address 0x1000
>       0x10C   BL              ;store 0x110 to the address 0x1000
>       0x200   RET             ;load from the address 0x1000
>       0x110   BL              ;store 0x114 to the address 0x1000
>       0x200   RET             ;load from the address 0x1000
>       0x114   GCSB DSYNC      ;make load/stores from BL/RET instructions visible
>                               ;to subsequent LDR instructions
>       0x118   LDR             ;load from the address 0x1000
>
> Note that the values `0x200` and `0xFC` are not permitted in this example, due to the presence of one or more of the `GCSB DSYNC` instructions which prevent these previously stored values being permitted as the value of an induced Memory Write effect that would be visible to the `LDR` instruction. In particular, the `GCSB DSYNC` instruction at PC `0x104` bounds the limits of which values are permitted.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XFLPD</sub>  
<div id="xflpd">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-10-Guarded-Control-Stack-data-accesses/-D11-10-1-Guarded-Control-Stack-data-access-behaviors?lang=en#sjpks" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-10-Guarded-Control-Stack-data-accesses/-D11-10-1-Guarded-Control-Stack-data-access-behaviors?lang=en#sjpks">R<sub>SJPKS</sub></a> provides implementation flexibility with respect to partial cache line transfer by permitting zeros to be written to entries below the current value of the GCS pointer.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GZNKD</sub>  
<div id="gznkd">

An <span id="mdterm_overshooting_gcs_memory_effect">Overshooting GCS Memory effect</span> is defined as the following:

- As a GCS Memory Write effect.

- With a write value of 0.

- As a write to a location M whose virtual address is lower than the current GCS pointer register.

An Overshooting GCS Memory effect S1 is only permitted when all of the following are true:

- When the Guarded Control Stack is <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack/-D11-2-1-Enabling-the-Guarded-Control-Stack?lang=en#mdterm_gcs_enabled" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack/-D11-2-1-Enabling-the-Guarded-Control-Stack?lang=en#mdterm_gcs_enabled">GCS Enabled</a> at the current Exception level.

- An Overshooting GCS Memory effect has occurred to all Locations whose virtual address is greater than the virtual address of Location M and less than the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_current_gcs_pr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-2-The-Guarded-Control-Stack?lang=en#mdterm_current_gcs_pr">current GCS pointer register</a>.

- If S1 was any other GCS Memory effect it would have updated Location M.

- When hardware management of dirty state mechanism is enabled, S1 updates the dirty state information like any other GCS Memory effect.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QQTVL</sub>  
<div id="qqtvl">

Any transition of the local Exclusives monitor to the Open Access state caused by the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-10-Guarded-Control-Stack-data-accesses/-D11-10-1-Guarded-Control-Stack-data-access-behaviors?lang=en#mdterm_overshooting_gcs_memory_effect" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-10-Guarded-Control-Stack-data-accesses/-D11-10-1-Guarded-Control-Stack-data-access-behaviors?lang=en#mdterm_overshooting_gcs_memory_effect">Overshooting GCS Memory effect</a> must not indefinitely delay forward progress of execution.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>YTYHX</sub>  
<div id="ytyhx">

It is anticipated that software uses guard pages between the Guarded Control Stacks of any two threads so that the contents of a Guarded Control Stack that is not currently in use are not overwritten by speculative accesses.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>QDQQQ</sub>  
<div id="qdqqq">

The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-10-Guarded-Control-Stack-data-accesses/-D11-10-1-Guarded-Control-Stack-data-access-behaviors?lang=en#mdterm_overshooting_gcs_memory_effect" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-10-Guarded-Control-Stack-data-accesses/-D11-10-1-Guarded-Control-Stack-data-access-behaviors?lang=en#mdterm_overshooting_gcs_memory_effect">Overshooting GCS Memory effect</a> can cause potential race conditions when a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-169-GCSSTR?lang=en#isa_gcsstr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-169-GCSSTR?lang=en#isa_gcsstr"><code>GCSSTR</code></a> or <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-170-GCSSTTR?lang=en#isa_gcssttr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-170-GCSSTTR?lang=en#isa_gcssttr"><code>GCSSTTR</code></a> instruction accesses an address that is less than the address present in the applicable Guarded Control Stack register. Software is expected to maintain appropriate values in the applicable Guarded Control Stack registers.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RRBKD</sub>  
<div id="rrbkd">

No more <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-10-Guarded-Control-Stack-data-accesses/-D11-10-1-Guarded-Control-Stack-data-access-behaviors?lang=en#mdterm_overshooting_gcs_memory_effect" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-10-Guarded-Control-Stack-data-accesses/-D11-10-1-Guarded-Control-Stack-data-access-behaviors?lang=en#mdterm_overshooting_gcs_memory_effect">Overshooting GCS Memory effect</a>s are generated for the Guarded Control Stack of an Exception level if any of the following are true:

- A <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect occurs at that Exception level while the Guarded Control Stack is disabled for that Exception level, and the Guarded Control Stack remains disabled while PE is executing at that Exception Level.

- A <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect is executed at a different Exception level and PE continues to execute at a different Exception level.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LDSNT</sub>  
<div id="ldsnt">

The meaning of completion for a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_gcs_data_access" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D11-The-Guarded-Control-Stack/-D11-3-Procedure-returns?lang=en#mdterm_gcs_data_access">Guarded Control Stack data access</a> is as following:

- A Memory Read effect R1 that is a GCS Memory effect or <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect to a Location is complete for a shareability domain when all of the following are true:

  - Any write to the same Location by an Observer within the shareability domain, that is not a GCS Memory effect or <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect, will be Coherence-after R1.

  - Any write W1 to the same Location by an Observer within the shareability domain, that is a GCS Memory effect or <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect, will be Coherence-after R1 if a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect appears in program order before W1 and R1 is Ordered-before the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect using a DSB instruction.

  - Any translation table walks associated with R1 are complete for that shareability domain.

- A Memory Write effect W1 that is a GCS Memory effect or <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect to a Location is complete for a shareability domain when all of the following are true:

  - Any write to the same Location by an Observer within the shareability domain, that is not a GCS Memory effect or <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect, will be Coherence-after W1.

  - Any write W2 to the same Location by an Observer within the shareability domain, that is a GCS Memory effect or <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect, will be Coherence-after W1 if a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect appears in program order before W2 and W1 is Ordered-before the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect using a DSB instruction.

  - Any read to the same Location by an Observer within the shareability domain, that is not a GCS Memory effect or <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect, will either Reads-from W1 or Reads-from a Memory Write effect that is Coherence-after W1.

  - Any read R1 to the same Location by an Observer within the shareability domain, that is a GCS Memory effect or <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect, will either Reads-from W1 or Reads-from a Memory Write effect that is Coherence-after W1 if a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect appears in program order before R1 and W1 is Ordered-before the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect using a DSB instruction.

  - Any translation table walks associated with the write are complete for that shareability domain.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NKPMR</sub>  
<div id="nkpmr">

In a TLB maintenance operation, for the purpose of completion requirements of memory accesses, a GCS Memory effect or <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect is treated in the same way as a Memory effect produced by a regular load/store instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FKQCQ</sub>  
<div id="fkqcq">

When a GCS Memory effect or <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect A1 appears in program order before a data cache maintenance instruction A2, for the purpose of creating ordering relationship between A1 and A2, A1 is treated as a Memory effect produced by a regular load/store instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HLTYS</sub>  
<div id="hltys">

When a data cache maintenance instruction A1 appears in program order before a GCS Memory effect or <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect A2, for the purpose of creating ordering relationship between A1 and A2, A2 is treated as a Memory effect produced by a regular load/store instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NLNHL</sub>  
<div id="nlnhl">

For the purpose of creating ordering relationship between a data cache maintenance instruction A1 on PE1 and a GCS Memory effect or <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect A2 on PE2, A2 is treated as a Memory effect produced by a regular load/store instruction if all of the following are true:

- A1 is Ordered-before a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect executed on PE2.

- A <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect appears in program order before A2.

There is no ordering relationship defined between A1 and A2 if above conditions are not met.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HZDQD</sub>  
<div id="hzdqd">

For the purpose of creating ordering relationship between a GCS Memory effect or <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> Memory effect A1 on PE1 and a data cache maintenance instruction A2 on PE2, A1 is treated as a Memory effect produced by a regular load/store instruction if all of the following are true:

- A <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect appears in program order after A1.

- A <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect is Ordered-before A2.

There is no ordering relationship defined between A1 and A2 if above conditions are not met.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>XRJSB</sub>  
<div id="xrjsb">

Context switching software is expected to use a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> effect as appropriate. For example code sequences, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-5-Switching-EL0-Guarded-Control-Stacks-from-EL1?lang=en#babhgfieb5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-5-Switching-EL0-Guarded-Control-Stacks-from-EL1?lang=en#babhgfieb5">Switching EL0 Guarded Control Stacks from EL1</a>.

</div>

</div>
