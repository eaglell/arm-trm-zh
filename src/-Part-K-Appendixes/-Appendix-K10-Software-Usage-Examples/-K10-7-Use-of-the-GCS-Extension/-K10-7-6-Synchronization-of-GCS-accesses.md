##### ​K10.7.6 Synchronization of GCS
accesses

##### K10.7.6 Synchronization of GCS accesses

<div class="documents-inline-definition-list">

I <sub>BSXKN</sub>  
<div id="bsxkn">

In <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babeijgbd4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babeijgbd4">Example K10-14</a>, the store access from the `STR` instruction is observed by the GCS load access from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-340-RET?lang=en#isa_ret" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-340-RET?lang=en#isa_ret"><code>RET</code></a> instruction, by virtue of the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> instruction.

> <span class="documents-figcap"> Example K10-14 </span>
>
> <div>
>
> </div>
>
>     STR             ; Store to an address 0x100
>     GCSB DSYNC      ; Produce a GCSB effect
>     RET             ; Load from the address 0x100

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JVVRW</sub>  
<div id="jvvrw">

In <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babfeaejf9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babfeaejf9">Example K10-15</a>, the GCS store access from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl"><code>BL</code></a> instruction is observed by the GCS load access from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-340-RET?lang=en#isa_ret" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-340-RET?lang=en#isa_ret"><code>RET</code></a> instruction without requiring any explicit synchronization.

> <span class="documents-figcap"> Example K10-15 </span>
>
> <div>
>
> </div>
>
>     BL     ; Store to an address 0x100
>     ADD
>     RET    ; Load from the address 0x100

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZFDQL</sub>  
<div id="zfdql">

In <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babgeicih8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babgeicih8">Example K10-16</a>, the atomic GCS access from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> instruction is observed by the GCS load access from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-168-GCSSS2?lang=en#isa_gcsss2_sysl"><code>GCSSS2</code></a> instruction without requiring any explicit synchronization.

> <span class="documents-figcap"> Example K10-16 </span>
>
> <div>
>
> </div>
>
>     GCSSS1       ; Store to an address 0x100
>     GCSSS2       ; Load from the address 0x100

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HKFDQ</sub>  
<div id="hkfdq">

In <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babbacgia5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babbacgia5">Example K10-17</a>, the GCS store access from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl"><code>BL</code></a> instruction on PE1 is observed by the GCS load access from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-340-RET?lang=en#isa_ret" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-340-RET?lang=en#isa_ret"><code>RET</code></a> instruction on PE2, by virtue of the appropriate <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> instructions and the ordering ensured by the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-407-STLR?lang=en#isa_stlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-407-STLR?lang=en#isa_stlr"><code>STLR</code></a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-194-LDAR?lang=en#isa_ldar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-194-LDAR?lang=en#isa_ldar"><code>LDAR</code></a> instructions.

> <span class="documents-figcap"> Example K10-17 </span>
>
> <div>
>
> </div>
>
>     ;x1 is a pointer to a shared variable whose initial value is 0
>     PE1:
>         BL              ; Store to an address 0x100
>         GCSB DSYNC      ; Produce a GCSB effect
>         MOV x0,#1
>         STLR x0,[x1]    ; Set flag to 1
>
>     PE2:
>     loop:
>         LDAR x0,[x1]
>         CBZ loop
>         GCSB DSYNC      ; Produce a GCSB effect
>         RET             ; Load from the address 0x100

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WFPWV</sub>  
<div id="wfpwv">

In <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babbhiafb4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babbhiafb4">Example K10-18</a>, the GCS store access from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl"><code>BL</code></a> instruction on PE1 is observed by the GCS accesses from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> instruction on PE2, by virtue of the appropriate <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> instruction and the ordering ensured by the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-407-STLR?lang=en#isa_stlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-407-STLR?lang=en#isa_stlr"><code>STLR</code></a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-194-LDAR?lang=en#isa_ldar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-194-LDAR?lang=en#isa_ldar"><code>LDAR</code></a> instructions.

> <span class="documents-figcap"> Example K10-18 </span>
>
> <div>
>
> </div>
>
>     ;x1 is a pointer to a shared variable whose initial value is 0
>     PE1:
>         BL              ; Store to an address 0x100
>         GCSB DSYNC      ; Produce a GCSB effect
>         MOV x0,#1
>         STLR x0,[x1]    ; Set flag to 1
>
>     PE2:
>     loop:
>         LDAR x0,[x1]
>         CBZ loop
>         GCSSS1          ; Load from the address 0x100

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DBSTS</sub>  
<div id="dbsts">

In <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babhefich6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babhefich6">Example K10-19</a>, the GCS store access from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl"><code>BL</code></a> instruction is observed by the load access from the `LDR` instruction, by virtue of the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> instruction.

> <span class="documents-figcap"> Example K10-19 </span>
>
> <div>
>
> </div>
>
>     BL              ; Store to an address 0x100
>     GCSB DSYNC      ; Produce a GCSB effect
>     MOV x3,#0x100
>     LDR x2,[x3]     ; Load from the address 0x100

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PRKMB</sub>  
<div id="prkmb">

In <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babeecbig7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babeecbig7">Example K10-20</a>, the GCS store access from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl"><code>BL</code></a> instruction on PE1 is observed by the load access from the LDR instruction on PE2, by virtue of the appropriate <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> instruction and the ordering ensured by the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-407-STLR?lang=en#isa_stlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-407-STLR?lang=en#isa_stlr"><code>STLR</code></a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-194-LDAR?lang=en#isa_ldar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-194-LDAR?lang=en#isa_ldar"><code>LDAR</code></a> instructions.

> <span class="documents-figcap"> Example K10-20 </span>
>
> <div>
>
> </div>
>
>     ;x1 is a pointer to a shared variable whose initial value is 0
>     PE1:
>         BL              ; Store to an address 0x100
>         GCSB DSYNC      ; Produce a GCSB effect
>         MOV x0,#1
>         STLR x0,[x1]    ; Set flag to 1
>
>     PE2:
>     loop:
>         LDAR x0,[x1]
>         CBZ loop
>         MOV x3,#0x100
>         LDR x2,[x3]     ; Load from the address 0x100

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RCSNZ</sub>  
<div id="rcsnz">

In <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babijadfh7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babijadfh7">Example K10-21</a>, the GCS store access from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-167-GCSSS1?lang=en#isa_gcsss1_sys"><code>GCSSS1</code></a> instruction on PE1 is observed by the GCS load access from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-340-RET?lang=en#isa_ret" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-340-RET?lang=en#isa_ret"><code>RET</code></a> instruction on PE2, by virtue of the appropriate <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> instruction and the ordering ensured by the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-407-STLR?lang=en#isa_stlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-407-STLR?lang=en#isa_stlr"><code>STLR</code></a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-194-LDAR?lang=en#isa_ldar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-194-LDAR?lang=en#isa_ldar"><code>LDAR</code></a> instructions.

> <span class="documents-figcap"> Example K10-21 </span>
>
> <div>
>
> </div>
>
>     ;x1 is a pointer to a shared variable whose initial value is 0
>     PE1:
>         GCSSS1          ; Store to an address 0x100
>         MOV x0,#1
>         STLR x0,[x1]    ; Set flag to 1
>
>     PE2:
>     loop:
>         LDAR x0,[x1]
>         CBZ loop
>         GCSB DSYNC      ; Produce a GCSB effect
>         RET             ; Load from the address 0x100

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FDQNJ</sub>  
<div id="fdqnj">

In <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babjcfegi1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babjcfegi1">Example K10-22</a>, the store access from the `STR` instruction on PE1 is observed by the GCS load access from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-340-RET?lang=en#isa_ret" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-340-RET?lang=en#isa_ret"><code>RET</code></a> instruction on PE2, by virtue of the appropriate <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> instruction and the ordering ensured by the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-407-STLR?lang=en#isa_stlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-407-STLR?lang=en#isa_stlr"><code>STLR</code></a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-194-LDAR?lang=en#isa_ldar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-194-LDAR?lang=en#isa_ldar"><code>LDAR</code></a> instructions.

> <span class="documents-figcap"> Example K10-22 </span>
>
> <div>
>
> </div>
>
>     ;x1 is a pointer to a shared variable whose initial value is 0
>     PE1:
>         STR             ; Store to an address 0x100
>         MOV x0,#1
>         STLR x0,[x1]    ; Set flag to 1
>
>     PE2:
>     loop:
>         LDAR x0,[x1]
>         CBZ loop
>         GCSB DSYNC      ; Produce a GCSB effect
>         RET             ; Load from the address 0x100

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WLGDG</sub>  
<div id="wlgdg">

In <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_mdex_wlgdg_ex" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_mdex_wlgdg_ex">Example K10-23</a>, the GCS store access from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl"><code>BL</code></a> instruction on PE1 is observed by the load access from the `LDR` instruction on PE2, by virtue of the appropriate <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> instruction and the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb"><code>DSB</code></a> instruction ensuring completion of the store.

> <span class="documents-figcap"> Example K10-23 </span>
>
> <div>
>
> </div>
>
>     PE1:
>         BL              ; Store to an address 0x100
>         GCSB DSYNC
>         DSB
>         <raise an IRQ to PE2>
>     PE2:
>         <IRQ exception occurred>
>         LDR  x1,[x0]    ; Read from the address 0x100

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KWRFP</sub>  
<div id="kwrfp">

In <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babfeccdg0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babfeccdg0">Example K10-24</a>, the GCS store access from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl"><code>BL</code></a> instruction on PE1 is observed by the GCS load access from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-340-RET?lang=en#isa_ret" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-340-RET?lang=en#isa_ret"><code>RET</code></a> instruction on PE2, by virtue of the appropriate <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-161-GCSB?lang=en#isa_gcsb"><code>GCSB</code></a> instructions and the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb"><code>DSB</code></a> ensuring completion of the store.

> <span class="documents-figcap"> Example K10-24 </span>
>
> <div>
>
> </div>
>
>     PE1:
>         BL              ; Store to an address 0x100
>         GCSB DSYNC
>         DSB
>         <raise an IRQ to PE2>
>     PE2:
>         <IRQ exception occurred>
>         GCSB DSYNC
>         RET             ; Read from the address 0x100

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KXZTV</sub>  
<div id="kxztv">

In <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_mdex_kxztv_ex" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_mdex_kxztv_ex">Example K10-25</a>, the GCS store access from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl"><code>BL</code></a> instruction on PE1 is observed by the load access from the `LDR` instruction on PE2, on the assumption that the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-485-TLBI?lang=en#isa_tlbi_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-485-TLBI?lang=en#isa_tlbi_sys"><code>TLBI</code></a> operation is observed by PE1 after the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl"><code>BL</code></a>, and that the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-485-TLBI?lang=en#isa_tlbi_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-485-TLBI?lang=en#isa_tlbi_sys"><code>TLBI</code></a> operation is completed by the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-152-DSB?lang=en#isa_dsb"><code>DSB</code></a> instruction on PE2.

> <span class="documents-figcap"> Example K10-25 </span>
>
> <div>
>
> </div>
>
>     PE1:
>         BL              ; Store to an address 0x100
>         <TLBI operation has been received from PE2>
>     PE2:
>         TLBI            ; Invalidate the address 0x100
>         DSB
>         LDR  x1,[x0]    ; Read from the address 0x100

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CHFPV</sub>  
<div id="chfpv">

In <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_mdex_chfpv_ex" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_mdex_chfpv_ex">Example K10-26</a>, the `DC IVAC` instruction in the following sequence does not invalidate the data produced by the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl"><code>BL</code></a> instruction:

> <span class="documents-figcap"> Example K10-26 </span>
>
> <div>
>
> </div>
>
>     PE1:
>         MRS x0,GCSPR_ELx
>         SUB x0,x0,#-8
>         DC IVAC, x0     ; Data cache invalidation for the address 0x100
>         BL              ; Store to an address 0x100

</div>

</div>

###### K10.7.6.1 Interaction with non-coherent observers

<div class="documents-inline-definition-list">

I <sub>WCSFM</sub>  
<div id="wcsfm">

The GCS store access from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl"><code>BL</code></a> instruction on PE1 is observed by the load access from the `LDR` instruction on, by virtue of the ordering induced by the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-145-DC?lang=en#isa_dc_sys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-145-DC?lang=en#isa_dc_sys"><code>DC</code></a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-150-DMB?lang=en#isa_dmb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-150-DMB?lang=en#isa_dmb"><code>DMB</code></a> instructions on PE1 and the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-194-LDAR?lang=en#isa_ldar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-194-LDAR?lang=en#isa_ldar"><code>LDAR</code></a> on E1.

> <span class="documents-figcap"> Example K10-27 </span>
>
> <div>
>
> </div>
>
>     PE1:
>         BL              ; Store to an address 0x100
>         MRS x0,GCSPR_ELx
>         DC CVAC, x0     ; Data cache clean for the address 0x100
>         DMB
>         STR x1,[x4]     ; Send a flag to E1
>     E1:
>     loop:
>         LDAR x2,[x4]    ; Wait for the flag from PE1
>         CBZ  x2,loop
>         LDR  x3,[x0]    ; Read from the address 0x100

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YMVPM</sub>  
<div id="ymvpm">

In <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babdbdfcc7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babdbdfcc7">Example K10-28</a>, the `STR` instruction from a non-coherent observer E1 in the following sequence is observed by the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-340-RET?lang=en#isa_ret" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-340-RET?lang=en#isa_ret"><code>RET</code></a> instruction on PE1.

> <span class="documents-figcap"> Example K10-28 </span>
>
> <div>
>
> </div>
>
>     E1:
>         STR  x1,[x0]    ; Write to an address 0x100
>         DC CVAC, x0
>         DMB
>         STR x2,[x4]     ; Send a flag to PE1
>     PE1:
>     loop:
>         LDAR x3,[x4]    ; Wait for the flag from E1
>         CBZ  x3,loop
>         DMB             ; Ensure LDAR and DC IVAC are ordered
>         DC IVAC, x0     ; Data cache invalidation for the address 0x100
>         RET             ; Load from the address 0x100

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JPQYQ</sub>  
<div id="jpqyq">

In <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_mdex_nlnhl_ex" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_mdex_nlnhl_ex">Example K10-29</a>, `the Memory Write effect from the STR` instruction from a non-coherent observer E1 in the following sequence is observed by the GCS Memory Read effect from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-340-RET?lang=en#isa_ret" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-340-RET?lang=en#isa_ret"><code>RET</code></a> instruction on PE2. PE1 and PE2 are in a same Inner Shareable domain, and the address `0x100` is marked with the Inner Shareable attribute.

> <span class="documents-figcap"> Example K10-29 </span>
>
> <div>
>
> </div>
>
>     E1:
>         STR  x1,[x0]    ; Write to an address 0x100
>         DC CVAC, x0
>         DMB
>         MOV  x2,#1
>         STR x2,[x4]     ; Send a flag to PE1
>     PE1:
>     loop:
>         LDAR x3,[x4]    ; Wait for the flag from E1
>         CBZ  x3,loop
>         DC IVAC, x0
>         DMB             ; Ensure DC IVAC and STR are ordered
>         MOV  x2,#2
>         STR x2,[x4]     ; Send a flag to PE2
>     PE2:
>     loop:
>         LDAR x3,[x4]    ; Wait for the flag from PE1
>         SUB  x3,x3,#2
>         CBNZ x3,loop
>         GCSB DSYNC      ; Synchronize GCS accesses
>         RET             ; Load from the address 0x100

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BWBVR</sub>  
<div id="bwbvr">

In <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babiefafa4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-6-Synchronization-of-GCS-accesses?lang=en#ex_babiefafa4">Example K10-30</a>, the GCS Memory Write effect from the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-43-BL?lang=en#isa_bl"><code>BL</code></a> instruction on PE1 is observed by the `Memory Read effect from the LDR` instruction from a non-coherent observer E1 in the following sequence. PE1 and PE2 are in a same Inner Shareable domain, and the address `0x100` is marked with the Inner Shareable attribute.

> <span class="documents-figcap"> Example K10-30 </span>
>
> <div>
>
> </div>
>
>     PE1:
>         BL              ; Store to an address 0x100
>         GCSB DSYNC
>         MRS x0,GCSPR_ELx
>         MOV  x2,#1
>         STLR x1,[x4]    ; Send a flag to E1
>     PE2:
>     loop:
>         LDAR x2,[x4]    ; Wait for the flag from PE1
>         CBZ  x2,loop
>         DMB
>         DC CVAC, x0     ; Clean for the address 0x100
>         DMB
>         MOV  x2,#2
>         STR x2,[x4]     ; Send a flag to PE2
>     E1:
>     loop:
>         LDAR x3,[x4]    ; Wait for the flag from PE1
>         SUB  x3,x3,#2
>         CBNZ  x3,loop
>         LDR  x3,[x0]    ; Read from the address 0x100

</div>

</div>
