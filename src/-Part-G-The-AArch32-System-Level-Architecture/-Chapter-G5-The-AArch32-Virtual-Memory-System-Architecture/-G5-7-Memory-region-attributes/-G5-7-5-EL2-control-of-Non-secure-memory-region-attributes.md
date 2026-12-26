##### ​G5.7.5 EL2 control of Non-secure memory
region attributes

##### G5.7.5 EL2 control of Non-secure memory region attributes

Software executing at EL2 controls two sets of translation tables, both of which use the Long-descriptor translation table format. These are:

- The translation tables that control Non-secure EL2 stage 1 translations. These map VAs to PAs, and when EL2 is using AArch32 they are indicated and controlled by the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-78-HTTBR--Hyp-Translation-Table-Base-Register?lang=en#reg_aarch32_httbr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-78-HTTBR--Hyp-Translation-Table-Base-Register?lang=en#reg_aarch32_httbr">HTTBR</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-76-HTCR--Hyp-Translation-Control-Register?lang=en#reg_aarch32_htcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-76-HTCR--Hyp-Translation-Control-Register?lang=en#reg_aarch32_htcr">HTCR</a>.

  These translations have exactly the same memory region attribute controls as any other stage 1 translations, as described in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-4-VMSAv8-32-Long-descriptor-format-memory-region-attributes?lang=en#chdjegcd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-4-VMSAv8-32-Long-descriptor-format-memory-region-attributes?lang=en#chdjegcd">VMSAv8-32 Long-descriptor format memory region attributes</a>.

- The translation tables that control Non-secure PL1&0 stage 2 translations. These map the IPAs from the stage 1 translation onto PAs, and are indicated and when EL2 is using AArch32 they are controlled by the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-173-VTTBR--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch32_vttbr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-173-VTTBR--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch32_vttbr">VTTBR</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-172-VTCR--Virtualization-Translation-Control-Register?lang=en#reg_aarch32_vtcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-172-VTCR--Virtualization-Translation-Control-Register?lang=en#reg_aarch32_vtcr">VTCR</a>.

  The descriptors in the virtualization translation tables define level 2 memory region attributes, that are combined with the attributes defined in the stage 1 translation. This section describes this combining of attributes.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-2-VMSAv8-32-Long-descriptor-Translation-Table-format-descriptors?lang=en#beiiacda" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-2-VMSAv8-32-Long-descriptor-Translation-Table-format-descriptors?lang=en#beiiacda">VMSAv8-32 Long-descriptor Translation Table format descriptors</a> describes the format of the entries in these tables.

> #### Note
>
> In a virtualization implementation, a hypervisor might usefully:
>
> - Reduce the permitted Cacheability of a region.
>
> - Increase the required Shareability of a region.
>
> The combining of attributes from stage 1 and stage 2 translations supports both of these options.

In the stage 2 Translation Table descriptors for memory regions and pages, the MemAttr\[3:0\] and SH\[1:0\] fields describe the stage 2 memory region attributes:

- The definition of the stage 2 SH\[1:0\] field is identical to the same field for a stage 1 translation, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-4-VMSAv8-32-Long-descriptor-format-memory-region-attributes?lang=en#chdicddi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-4-VMSAv8-32-Long-descriptor-format-memory-region-attributes?lang=en#chdicddi">Shareability, Long-descriptor format</a>.

- MemAttr\[3:2\] give a top-level definition of the memory type, and of the cacheability of a Normal memory region, as <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#tbl_chdhffhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#tbl_chdhffhd">Table G5-17</a> shows:

  <div>

  | MemAttr\[3:2\] | Memory type                                             | Cacheability                  |
  |----------------|---------------------------------------------------------|-------------------------------|
  | 00             | Device, of type determined by MemAttr\[1:0\]            | Not applicable                |
  | 01             | Normal, Inner Cacheability determined by MemAttr\[1:0\] | Outer Non-cacheable           |
  | 10             |                                                         | Outer Write-Through Cacheable |
  | 11             |                                                         | Outer Write-Back Cacheable    |

  Table G5-17 Long-descriptor MemAttr\[3:2\] encoding, stage 2 translation

  </div>

  The encoding of MemAttr\[1:0\] depends on the Memory type indicated by MemAttr\[3:2\]:

- When MemAttr\[3:2\] == `0b00`, indicating a type of Device memory, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#tbl_chdfgejj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#tbl_chdfgejj">Table G5-18</a> shows the encoding of MemAttr\[1:0\]:

  <div>

  | MemAttr\[1:0\] | Meaning when MemAttr\[3:2\] == `0b00` |
  |----------------|---------------------------------------|
  | 00             | Region is Device-nGnRnE memory        |
  | 01             | Region is Device-nGnRE memory         |
  | 10             | Region is Device-nGRE memory          |
  | 11             | Region is Device-GRE memory           |

  Table G5-18 MemAttr\[1:0\] encoding for the types of Device memory

  </div>

- When MemAttr\[3:2\] != `0b00`, indicating Normal memory, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#tbl_chdeajhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#tbl_chdeajhf">Table G5-19</a> shows the encoding of MemAttr\[1:0\]:

  <div>

  | MemAttr\[1:0\] | Meaning when MemAttr\[3:2\] != `0b00`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
  |----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
  | 00             | Reserved, <span class="small">CONSTRAINED UNPREDICTABLE</span>, See <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-34-Reserved-values-in-System-and-memory-mapped-registers-and-translation-table-entries?lang=en#ceghghji" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-34-Reserved-values-in-System-and-memory-mapped-registers-and-translation-table-entries?lang=en#ceghghji">Reserved values in System and memory-mapped registers and translation table entries</a> for the permitted behavior. |
  | 01             | Inner Non-cacheable.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
  | 10             | Inner Write-Through Cacheable.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
  | 11             | Inner Write-Back Cacheable.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |

  Table G5-19 MemAttr\[1:0\] encoding for Normal memory

  </div>

> #### Note
>
> The stage 2 translation does not assign any allocation hints.

The following sections describe how the memory type attributes assigned at stage 2 of the translation are combined with those assigned at stage 1:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#chdggfac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#chdggfac">Combining the memory type attribute</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#chdbcgfa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#chdbcgfa">Combining the Cacheability attribute</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#chdgffid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#chdgffid">Combining the Shareability attribute</a>.

> #### Note
>
> - The following stage 2 translation table attribute settings leave the stage 1 settings unchanged:
>
>   - MemAttr\[3:2\] == `0b11`, Normal memory, Outer Write-Back Cacheable.
>
>   - MemAttr\[1:0\] == `0b11`, Inner Write-Back Cacheable.
>
> - In addition to the attribute combinations described in this section, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-6-Memory-access-control/-G5-6-3-Access-permissions-for-instruction-execution?lang=en#chddcjhb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-6-Memory-access-control/-G5-6-3-Access-permissions-for-instruction-execution?lang=en#chddcjhb">Access permissions for instruction execution</a> describes how the stage 1 and stage 2 execute-never permission fields are combined, so that a region is execute-never if it is defined as execute-never in at least one stage of translation.

###### G5.7.5.1 Combining the memory type attribute

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#tbl_chdgihdj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#tbl_chdgihdj">Table G5-20</a> shows how the stage 1 and stage 2 memory type assignments are combined:

<div>

| Assignment in stage 1 | Assignment in stage 2               | Resultant type                  |
|-----------------------|-------------------------------------|---------------------------------|
| Device-nGnRnE         | Any                                 | Device-nGnRnE                   |
| Device-nGnRE          | Device-nGnRnE                       | Device-nGnRnE                   |
|                       | Not Device-nGnRnE                   | Device-nGnRE                    |
| Device-nGRE           | Device-nGnRnE                       | Device-nGnRnE                   |
|                       | Device-nGnRE                        | Device-nGnRE                    |
|                       | Not (Device-nGnRnE or Device-nGnRE) | Device-nGRE                     |
| Device-GRE            | Device-nGnRnE                       | Device-nGnRnE                   |
|                       | Device-nGnRE                        | Device-nGnRE                    |
|                       | Device-nGRE                         | Device-nGRE                     |
|                       | Device-GRE or Normal                | Device-GRE                      |
| Normal                | Any type of Device                  | Device type assigned at stage 2 |
|                       | Normal                              | Normal                          |

Table G5-20 Combining the stage 1 and stage 2 memory type assignments

</div>

See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#chdgffid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#chdgffid">Combining the Shareability attribute</a> for information about the Shareability of:

- A region for which the resultant type is any Device type.

- A region with a resultant type of Normal for which the resultant cacheability, described in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#chdbcgfa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#chdbcgfa">Combining the Cacheability attribute</a>, is Inner Non-cacheable, Outer Non-cacheable.

The combining of the memory type attribute means a translation table walk for a stage 1 translation can be made to a type of Device memory. If this occurs, then:

- If the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.PTW is 0, then the translation table walk occurs as if it is to Normal Non-cacheable memory. This means it can be done speculatively.

- If the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.PTW is 1, then the memory access generates a stage 2 Permission fault.

###### G5.7.5.2 Combining the Cacheability attribute

For a Normal memory region, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#tbl_chdcggeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#tbl_chdcggeh">Table G5-21</a> shows how the stage 1 and stage 2 Cacheability assignments are combined. This combination applies, independently, for the Inner Cacheability and Outer Cacheability attributes:

<div>

| Assignment in stage 1                 | Assignment in stage 2                 | Resultant cacheability  |
|---------------------------------------|---------------------------------------|-------------------------|
| Non-cacheable                         | Any                                   | Non-cacheable           |
| Any                                   | Non-cacheable                         | Non-cacheable           |
| Write-Through Cacheable               | Write-Through or Write-Back Cacheable | Write-Through Cacheable |
| Write-Through or Write-Back Cacheable | Write-Through Cacheable               | Write-Through Cacheable |
| Write-Back Cacheable                  | Write-Back Cacheable                  | Write-Back Cacheable    |

Table G5-21 Combining the stage 1 and stage 2 cacheability assignments

</div>

> #### Note
>
> Only Normal memory has a Cacheability attribute.

###### G5.7.5.3 Combining the Shareability attribute

In the following cases, a memory region is treated as Outer Shareable, regardless of any shareability assignments at either stage of translation:

- The resultant memory type attribute, described in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#chdggfac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#chdggfac">Combining the memory type attribute</a>, is any type of Device memory.

- The resultant memory type attribute is Normal memory, and the resultant Cacheability, described in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#chdbcgfa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#chdbcgfa">Combining the Cacheability attribute</a>, is Inner Non-cacheable Outer Non-cacheable.

For a memory region with a resultant memory type attribute of Normal that is not Inner Non-cacheable Outer Non-cacheable, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#tbl_chdbbgaj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-5-EL2-control-of-Non-secure-memory-region-attributes?lang=en#tbl_chdbbgaj">Table G5-22</a> shows how the stage 1 and stage 2 shareability assignments are combined:

<div>

| Assignment in stage 1 | Assignment in stage 2 | Resultant Shareability |
|-----------------------|-----------------------|------------------------|
| Outer Shareable       | Any                   | Outer Shareable        |
| Inner Shareable       | Outer Shareable       | Outer Shareable        |
| Inner Shareable       | Inner Shareable       | Inner Shareable        |
| Inner Shareable       | Non-shareable         | Inner Shareable        |
| Non-shareable         | Outer Shareable       | Outer Shareable        |
| Non-shareable         | Inner Shareable       | Inner Shareable        |
| Non-shareable         | Non-shareable         | Non-shareable          |

Table G5-22 Combining the stage 1 and stage 2 Shareability assignments

</div>
