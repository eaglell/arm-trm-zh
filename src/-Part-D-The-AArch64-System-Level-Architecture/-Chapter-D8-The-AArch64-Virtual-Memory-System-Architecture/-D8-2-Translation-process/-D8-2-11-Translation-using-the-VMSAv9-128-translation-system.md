##### ​D8.2.11 Translation using the VMSAv9-128
translation system

##### D8.2.11 Translation using the VMSAv9-128 translation system

<div class="documents-inline-definition-list">

R <sub>TZZMT</sub>  
<div id="tzzmt">

All statements in this section and subsections require a translation stage use the VMSAv9-128 translation system.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KWKRB</sub>  
<div id="kwkrb">

For a translation granule used in the VMSAv9-128 translation system, all of the following properties apply:

- The *Stride* is the minimum number of bits used to index a lookup level other than the initial lookup level.

- The minimum number of translation table entries at lookup levels other than the initial lookup level is 2<sup>Stride</sup>.

- The number of address bits resolved by a Page descriptor at lookup level 3, *PageIndex*, is `Stride+4`.

Those properties are shown in the following table.

<div>

| Translation granule | Minimum number of translation table entries | Stride | PageIndex |
|---------------------|---------------------------------------------|--------|-----------|
| 4KB                 | 256                                         | 8      | 12        |
| 16KB                | 1024                                        | 10     | 14        |
| 64KB                | 4096                                        | 12     | 16        |

Table D8-43 Translation granule properties at lookup levels other than the initial lookup level

</div>

</div>

</div>

###### D8.2.11.1 Starting the VMSAv9-128 translation

<div class="documents-inline-definition-list">

R <sub>BYPBM</sub>  
<div id="bypbm">

The *regular start level* is determined by the translation granule size and the T*n*SZ fields in the corresponding <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdiehcf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdiehcf">TCR_ELx</a>, as shown in the following table:

<div>

| Translation granule | T*n*SZ maximum value | T*n*SZ minimum value | Regular start level |
|---------------------|----------------------|----------------------|---------------------|
| 4KB                 | 11                   | 8                    | -2                  |
|                     | 19                   | 12                   | -1                  |
|                     | 27                   | 20                   | 0                   |
|                     | 35                   | 28                   | 1                   |
|                     | 43                   | 36                   | 2                   |
|                     | 48                   | 44                   | 3                   |
| 16KB                | 9                    | 8                    | -1                  |
|                     | 19                   | 10                   | 0                   |
|                     | 29                   | 20                   | 1                   |
|                     | 39                   | 30                   | 2                   |
|                     | 48                   | 40                   | 3                   |
| 64KB                | 11                   | 8                    | 0                   |
|                     | 23                   | 12                   | 1                   |
|                     | 35                   | 24                   | 2                   |
|                     | 47                   | 36                   | 3                   |

Table D8-44 Regular start levels in the VMSAv9-128 translation system

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DBQZN</sub>  
<div id="dbqzn">

When a translation table walk begins, the *start level* is determined by adding the value of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd">TTBR_ELx</a>.SKL field to the regular start level.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FYTMS</sub>  
<div id="fytms">

If the start level is greater than 3, a level 0 Translation fault is generated.

> #### Note
>
> This can be due to misprogramming the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd">TTBR_ELx</a>.SKL and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdiehcf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdiehcf">TCR_ELx</a>.{TG*n*, T*n*SZ} fields.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JHGNJ</sub>  
<div id="jhgnj">

When stage 2 uses the VMSAv9-128 translation system, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.{SL2, SL0} and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2">VSTCR_EL2</a>.{SL2, SL0} fields are <span class="small">RES0</span>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DHBWG</sub>  
<div id="dhbwg">

For a translation granule, the properties of the start level translation table and the start level address are calculated using of all of the following information:

- The translation table base address, *BaseAddr*, in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd">TTBR_ELx</a>.BADDR.

- The IA supplied to the translation and used as an index into the start level translation table.

- The permitted range of values for <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdiehcf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdiehcf">TCR_ELx</a>.T*n*SZ.

- The translation granule Stride value.

- The translation table base address register SKL value.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JXBPC</sub>  
<div id="jxbpc">

The number of address bits resolved by the table walk process, *X*, is `64-TnSZ-PageIndex`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZZDZK</sub>  
<div id="zzdzk">

The number of address bits resolved at all lookup levels other than the start level, *Y*, is `(3-start level)*Stride`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CNZNY</sub>  
<div id="cnzny">

The number of address bits resolved at the start level, *Z*, is `X-Y`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YQVMK</sub>  
<div id="yqvmk">

The size of the start level translation table is `2`<sup>`Z`</sup>`x16` bytes.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TBNJK</sub>  
<div id="tbnjk">

The start level address used to fetch the first descriptor is determined by appending BaseAddr to an index determined from the IA supplied to the translation stage, as follows:

- `Start level address = BaseAddr[55:Z+4]:IA[64-TnSZ-1:64-TnSZ-Z]:0b0000`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PMSLB</sub>  
<div id="pmslb">

If the high order start level address bits greater than the OA size are not 0, then an Address size fault is generated at level 0.

</div>

</div>

###### D8.2.11.2 Continuing the VMSAv9-128 translation

<div class="documents-inline-definition-list">

R <sub>DZXSB</sub>  
<div id="dzxsb">

When a Table descriptor is returned at the current lookup level and does not generate an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-15-Memory-aborts?lang=en#aa64_mmu_fault">MMU fault</a>, the translation table walk continues to the *next lookup level*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RCJXL</sub>  
<div id="rcjxl">

The number of address bits resolved by all remaining lookup levels, *K*, is `(3-current lookup level)*Stride`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CWNTJ</sub>  
<div id="cwntj">

The next lookup level is `current lookup level + 1 + Table descriptor SKL field`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FSZKG</sub>  
<div id="fszkg">

The number of address bits resolved at the next lookup level, *N*, is `(SKL+1)*Stride`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZRZLX</sub>  
<div id="zrzlx">

The size of the next level translation table is `2`<sup>`N`</sup>`x16` bytes, determined according to the following table:

<div>

| Translation granule | Descriptor SKL field | Translation table size |
|---------------------|----------------------|------------------------|
| 4KB                 | 0                    | 4KB                    |
|                     | 1                    | 1MB                    |
|                     | 2                    | 256MB                  |
|                     | 3                    | 64GB                   |
| 16KB                | 0                    | 16KB                   |
|                     | 1                    | 16MB                   |
|                     | 2                    | 16GB                   |
|                     | 3                    | Invalid descriptor     |
| 64KB                | 0                    | 64KB                   |
|                     | 1                    | 256MB                  |
|                     | 2                    | 1TB                    |
|                     | 3                    | Invalid descriptor     |

Table D8-45 Next level translation table sizes

</div>

> #### Note
>
> For each translation granule, the list of translation table sizes in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-11-Translation-using-the-VMSAv9-128-translation-system?lang=en#tbl_cacbbedfd4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-11-Translation-using-the-VMSAv9-128-translation-system?lang=en#tbl_cacbbedfd4">Table D8-45</a> is the same as the list of supported block and page sizes in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-11-Translation-using-the-VMSAv9-128-translation-system?lang=en#tbl_cacfaafai2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-11-Translation-using-the-VMSAv9-128-translation-system?lang=en#tbl_cacfaafai2">Table D8-46</a>, although the table sizes are not limited to specific lookup levels.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QYWCB</sub>  
<div id="qywcb">

If the size of the next level table is greater than the permitted translation table size, then a Translation fault at the current lookup level is generated. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-11-Translation-using-the-VMSAv9-128-translation-system?lang=en#tbl_cacfaafai2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-11-Translation-using-the-VMSAv9-128-translation-system?lang=en#tbl_cacfaafai2">Table D8-46</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KMLSH</sub>  
<div id="kmlsh">

The next level address used to fetch the next descriptor is determined by appending the next level table address to an index determined from the IA supplied to the translation stage, as follows:

- `Next level address = Next level table address[55:N+4]:IA[K+PageIndex-1:K+PageIndex-N]:0b0000`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RNCRQ</sub>  
<div id="rncrq">

If the high order next level address bits greater than the OA size are not 0, then an Address size fault is generated at the current lookup level.

</div>

</div>

###### D8.2.11.3 Completing the VMSAv9-128 translation

<div class="documents-inline-definition-list">

R <sub>WXRFL</sub>  
<div id="wxrfl">

When a Block or Page descriptor is returned at the current lookup level, the translation table walk completes and the current lookup level is the *final lookup level*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MYHXN</sub>  
<div id="myhxn">

For the VMSAv9-128 translation system, a translation resolved by a Block or Page descriptor has all of the properties shown in the following table. In this table, all of the following apply:

- OA base (OAB) is the OA supplied by the descriptor at the final lookup level.

- IA is the IA supplied to the translation stage.

- Final address is the OA supplied by the translation stage.

<div>

| Translation Granule | Lookup level | Supported block or page size | Final address           |
|---------------------|--------------|------------------------------|-------------------------|
| 4KB                 | 0            | 64GB block                   | OAB\[55:36\]:IA\[35:0\] |
|                     | 1            | 256MB block                  | OAB\[55:28\]:IA\[27:0\] |
|                     | 2            | 1MB block                    | OAB\[55:20\]:IA\[19:0\] |
|                     | 3            | 4KB page                     | OAB\[55:12\]:IA\[11:0\] |
| 16KB                | 1            | 16GB block                   | OAB\[55:34\]:IA\[33:0\] |
|                     | 2            | 16MB block                   | OAB\[55:24\]:IA\[23:0\] |
|                     | 3            | 16KB page                    | OAB\[55:14\]:IA\[13:0\] |
| 64KB                | 1            | 1TB block                    | OAB\[55:40\]:IA\[39:0\] |
|                     | 2            | 256MB block                  | OAB\[55:28\]:IA\[27:0\] |
|                     | 3            | 64KB page                    | OAB\[55:16\]:IA\[15:0\] |

Table D8-46 Block and Page descriptor properties in the VMSAv9-128 translation system

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BFVYY</sub>  
<div id="bfvyy">

For the final address supplied by a translation stage, if the address bits above the OA size are not set to zero, then an Address size fault is generated at the current lookup level.

</div>

</div>
