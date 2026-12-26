##### ​K8.1.1 Examples of performing the initial
lookup

##### K8.1.1 Examples of performing the initial lookup

The address ranges used for the initial translation table lookup depend on the translation granule, as described in:

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#cbbegadd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#cbbegadd">Performing the initial lookup using the 4KB translation granule</a>.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#chddjdad" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#chddjdad">Performing the initial lookup using the 16KB granule</a>.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#cbbihiji" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#cbbihiji">Performing the initial lookup using the 64KB translation granule</a>.

###### K8.1.1.1 Performing the initial lookup using the 4KB translation granule

This subsection describes examples of the initial lookup when using the 4KB translation granule that <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-8-VMSAv8-64-translation-using-the-4KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_4kb_translation_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-8-VMSAv8-64-translation-using-the-4KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_4kb_translation_granule">VMSAv8-64 Stage 2 address translation using the 4KB translation granule</a> describes as starting at level 0 or at level 1. It includes those stage 2 translations where concatenation of translation tables is required for the lookup to start at level 1. This means that it gives specific examples of the mechanisms described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process?lang=en#mdsec_translation_process" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process?lang=en#mdsec_translation_process">Translation process</a>.

> #### Note
>
> For stage 2 translations, the same principles apply to an initial lookup that <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-8-VMSAv8-64-translation-using-the-4KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_4kb_translation_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-8-VMSAv8-64-translation-using-the-4KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_4kb_translation_granule">VMSAv8-64 Stage 2 address translation using the 4KB translation granule</a> describes as starting at level 1. In this case, for some IA sizes concatenation of translation tables means the lookup can, instead, start at level 2.

The following subsections describe these examples of the initial lookup:

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#chdgdeid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#chdgdeid">Initial lookup at level 0, 4KB translation granule</a>.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#chdcgeag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#chdcgeag">Initial lookup at level 1, 4KB translation granule</a>.

In all cases, for a stage 2 translation, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.SL0 field must indicate the required initial lookup level, and this level must be consistent with the value of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.T0SZ field, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-8-VMSAv8-64-translation-using-the-4KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_4kb_translation_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-8-VMSAv8-64-translation-using-the-4KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_4kb_translation_granule">VMSAv8-64 Stage 2 address translation using the 4KB translation granule</a>.

**K8.1.1.1.1 Initial lookup at level 0, 4KB translation granule**

This subsection describes initial lookups with an input address width of (*n*+1) bits, meaning the input address is IA\[*n*:0\]. As described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-8-VMSAv8-64-translation-using-the-4KB-granule?lang=en#mdsec_translation_using_the_4kb_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-8-VMSAv8-64-translation-using-the-4KB-granule?lang=en#mdsec_translation_using_the_4kb_granule">VMSAv8-64 translation using the 4KB granule</a>, a stage 1 or stage 2 initial lookup at level 0 is required when 39 ≤ *n* ≤ 47. For these lookups:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd">TTBR_ELx</a>\[47:(*n*-35)\] specify the translation table base address.

- Bits\[*n*:39\] of the input address are bits\[(*n*-36):3\] of the descriptor offset in the translation table.

> #### Note
>
> This means that, when the input address width is less than 48 bits:
>
> - The size of the translation table is reduced.
>
> - More low-order bits of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd">TTBR_ELx</a> are required to specify the translation table base address.
>
> - Fewer input address bit are used to specify the descriptor offset in the translation table.
>
> For example, if the input address width is 46 bits:
>
> - The translation table size is 1KB.
>
> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd">TTBR_ELx</a> bits\[47:10\] specify the translation table base address.
>
> - Input address bits\[45:39\] specify bits\[9:3\] of the descriptor offset.

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#fig_beiiidah" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#fig_beiiidah">Figure K8-1</a> shows this lookup:

<div id="fig_beiiidah" class="documents-fignone">

<div>

<span class="documents-figcap">Figure K8-1 Initial lookup for VMSAv8-64 using the 4KB granule, starting at level 0</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b301?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b301" alt="Initial lookup for VMSAv8-64 using the 4KB granule, starting at level 0" />

</div>

**K8.1.1.1.2 Initial lookup at level 1, 4KB translation granule**

This subsection describes initial lookups with an input address width of (*n*+1) bits, meaning the input address is IA\[*n*:0\].

For a stage 1 or stage 2 initial lookup at level 1, without use of concatenated translation tables  
As described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-8-VMSAv8-64-translation-using-the-4KB-granule?lang=en#mdsec_translation_using_the_4kb_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-8-VMSAv8-64-translation-using-the-4KB-granule?lang=en#mdsec_translation_using_the_4kb_granule">VMSAv8-64 translation using the 4KB granule</a>, this applies to IA\[*n*:0\], where 30 ≤ *n* ≤ 38. For these lookups:

- There is a single translation table at this level.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd">TTBR_ELx</a>\[47:(*n*-26)\] specify the translation table base address.

- Bits\[*n*:30\] of the input address are bits\[(*n*-27):3\] of the descriptor offset in the translation table.

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#fig_chdgdihh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#fig_chdgdihh">Figure K8-2</a> shows this lookup:

<div id="fig_chdgdihh" class="documents-fignone">

<div>

<span class="documents-figcap">Figure K8-2 Initial lookup for VMSAv8-64 using the 4KB granule, starting at level 1, without concatenation</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a95e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a95e" alt="Initial lookup for VMSAv8-64 using the 4KB granule, starting at level 1, without concatenation" />

</div>

For a stage 2 initial lookup at level 1, with concatenated translation tables  
As described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-8-VMSAv8-64-translation-using-the-4KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_4kb_translation_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-8-VMSAv8-64-translation-using-the-4KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_4kb_translation_granule">VMSAv8-64 Stage 2 address translation using the 4KB translation granule</a>, this applies to IA\[*n*:0\], where 39 ≤ *n* ≤ 42. For these lookups:

- There are 2<sup>(*n*-38)</sup> concatenated translation tables at this level.

- These concatenated translation tables must be aligned to 2<sup>(*n*-38)</sup> × 4KB. This means <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd">TTBR_ELx</a>\[(*n* -27):12\] must be zero.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd">TTBR_ELx</a>\[47:(*n*-26)\] specify the base address of the block of concatenated translation tables.

- Bits\[*n*:30\] of the input address are bits\[(*n*-27):3\] of the descriptor offset from the base address of the block of concatenated translation tables.

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#fig_cbbcfcde" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#fig_cbbcfcde">Figure K8-3</a> shows this lookup:

<div id="fig_cbbcfcde" class="documents-fignone">

<div>

<span class="documents-figcap">Figure K8-3 Initial lookup for VMSAv8-64 using the 4KB granule, starting at level 1, with concatenation</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d33?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d33" alt="Initial lookup for VMSAv8-64 using the 4KB granule, starting at level 1, with concatenation" />

</div>

###### K8.1.1.2 Performing the initial lookup using the 16KB granule

This subsection describes examples of the initial lookup when using the 16KB translation granule that <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-9-VMSAv8-64-translation-using-the-16KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_16kb_translation_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-9-VMSAv8-64-translation-using-the-16KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_16kb_translation_granule">VMSAv8-64 Stage 2 address translation using the 16KB translation granule</a> describes as starting at level 0 or at level 1. It includes those stage 2 translations where concatenation of translation tables is required for the lookup to start at level 1. This means that it gives specific examples of the mechanisms described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process?lang=en#mdsec_translation_process" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process?lang=en#mdsec_translation_process">Translation process</a>.

> #### Note
>
> For stage 2 translations, the same principles apply to an initial lookup that <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-9-VMSAv8-64-translation-using-the-16KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_16kb_translation_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-9-VMSAv8-64-translation-using-the-16KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_16kb_translation_granule">VMSAv8-64 Stage 2 address translation using the 16KB translation granule</a> describes as starting at level 1. In this case, for some IA sizes concatenation of translation tables means the lookup can, instead, start at level 2.

The following subsections describe these examples of the initial lookup:

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#chddiedj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#chddiedj">Initial lookup at level 0, 16KB translation granule</a>.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#chdijgdi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#chdijgdi">Initial lookup at level 1, 16KB translation granule</a>.

In all cases, for a stage 2 translation, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.SL0 field must indicate the required initial lookup level, and this level must be consistent with the value of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.T0SZ field, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-9-VMSAv8-64-translation-using-the-16KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_16kb_translation_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-9-VMSAv8-64-translation-using-the-16KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_16kb_translation_granule">VMSAv8-64 Stage 2 address translation using the 16KB translation granule</a>.

**K8.1.1.2.1 Initial lookup at level 0, 16KB translation granule**

This subsection describes initial lookups with an input address width of (*n*+1) bits, meaning the input address is IA\[*n*:0\]. As described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-9-VMSAv8-64-translation-using-the-16KB-granule?lang=en#mdsec_translation_using_the_16kb_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-9-VMSAv8-64-translation-using-the-16KB-granule?lang=en#mdsec_translation_using_the_16kb_granule">VMSAv8-64 translation using the 16KB granule</a>, the only case where an address translation using the 16KB granule starts at level 0 is a stage 1 translation of a 48-bit input address, IA\[47:0\]. For this lookup:

- The required translation table has only two entries, meaning its size is 16 bytes, and it must be aligned to 16 bytes.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd">TTBR_ELx</a>\[47:4\] specify the translation table base address.

- Bit\[47\] of the input address is bit\[3\] of the descriptor offset in the translation table.

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#fig_chddcjgd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#fig_chddcjgd">Figure K8-4</a> shows this lookup:

<div id="fig_chddcjgd" class="documents-fignone">

<div>

<span class="documents-figcap">Figure K8-4 Initial lookup for VMSAv8-64 using the 16KB granule, starting at level 0</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a143?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a143" alt="Initial lookup for VMSAv8-64 using the 16KB granule, starting at level 0" />

</div>

**K8.1.1.2.2 Initial lookup at level 1, 16KB translation granule**

This subsection describes initial lookups with an input address width of (*n*+1) bits, meaning the input address is IA\[*n*:0\].

For a stage 1 or stage 2 initial lookup at level 1, without use of concatenated translation tables  
As described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-9-VMSAv8-64-translation-using-the-16KB-granule?lang=en#mdsec_translation_using_the_16kb_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-9-VMSAv8-64-translation-using-the-16KB-granule?lang=en#mdsec_translation_using_the_16kb_granule">VMSAv8-64 translation using the 16KB granule</a>, this applies to IA\[*n*:0\], where 36 ≤ *n* ≤ 46. For these lookups:

- There is a single translation table at this level.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd">TTBR_ELx</a>\[47:(*n*-32)\] specify the translation table base address.

- Bits\[*n*:36\] of the input address are bits\[(*n*-33):3\] of the descriptor offset in the translation table.

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#fig_chdhgcdf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#fig_chdhgcdf">Figure K8-5</a> shows this lookup:

<div id="fig_chdhgcdf" class="documents-fignone">

<div>

<span class="documents-figcap">Figure K8-5 Initial lookup for VMSAv8-64 using the 16KB granule, starting at level 1, without concatenation</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a72a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a72a" alt="Initial lookup for VMSAv8-64 using the 16KB granule, starting at level 1, without concatenation" />

</div>

For a stage 2 initial lookup at level 1, with concatenated translation tables  
As described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-9-VMSAv8-64-translation-using-the-16KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_16kb_translation_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-9-VMSAv8-64-translation-using-the-16KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_16kb_translation_granule">VMSAv8-64 Stage 2 address translation using the 16KB translation granule</a>, the only case where an address translation using the 16KB granule starts at level 1 because of concatenation of translation tables is a stage 2 translation of a 48-bit input address, IA\[47:0\]. For this lookup:

- There are two concatenated translation tables at this level.

- These concatenated translation tables must be aligned to 2 × 16KB. This means <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd">TTBR_ELx</a>\[14\] must be zero.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd">TTBR_ELx</a>\[47:15\] specify the base address of the block of two concatenated translation tables.

- Bits\[47:36\] of the input address are bits\[14:3\] of the descriptor offset from the base address of the block of concatenated translation tables.

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#fig_chdhgaad" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#fig_chdhgaad">Figure K8-6</a> shows this lookup:

<div id="fig_chdhgaad" class="documents-fignone">

<div>

<span class="documents-figcap">Figure K8-6 Initial lookup for VMSAv8-64 using the 16KB granule, starting at level 1, with concatenation</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af35?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af35" alt="Initial lookup for VMSAv8-64 using the 16KB granule, starting at level 1, with concatenation" />

</div>

###### K8.1.1.3 Performing the initial lookup using the 64KB translation granule

This subsection describes examples of the initial lookup when using the 64KB translation granule that <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-10-VMSAv8-64-translation-using-the-64KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_64kb_translation_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-10-VMSAv8-64-translation-using-the-64KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_64kb_translation_granule">VMSAv8-64 Stage 2 address translation using the 64KB translation granule</a> describes as starting at level 1 or at level 2. It includes those stage 2 translations where concatenation of translation tables is required for the lookup to start at level 2. This means that it gives specific examples of the mechanisms described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process?lang=en#mdsec_translation_process" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process?lang=en#mdsec_translation_process">Translation process</a>.

> #### Note
>
> For stage 2 translations, the same principles apply to an initial lookup that <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-10-VMSAv8-64-translation-using-the-64KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_64kb_translation_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-10-VMSAv8-64-translation-using-the-64KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_64kb_translation_granule">VMSAv8-64 Stage 2 address translation using the 64KB translation granule</a> describes as starting at level 2. In this case, for some IA sizes concatenation of translation tables means the lookup can, instead, start at level 3.

The following subsections describe these examples of the initial lookup:

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#chddefcf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#chddefcf">Initial lookup at level 1, 64KB translation granule</a>.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#chddjfea" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#chddjfea">Initial lookup at level 2, 64KB translation granule</a>.

In all cases, for a stage 2 translation, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.SL0 field must indicate the required initial lookup level, and this level must be consistent with the value of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.T0SZ field, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-10-VMSAv8-64-translation-using-the-64KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_64kb_translation_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-10-VMSAv8-64-translation-using-the-64KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_64kb_translation_granule">VMSAv8-64 Stage 2 address translation using the 64KB translation granule</a>.

**K8.1.1.3.1 Initial lookup at level 1, 64KB translation granule**

This subsection describes initial lookups with an input address width of (*n*+1) bits, meaning the input address is IA\[*n*:0\]. As described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-10-VMSAv8-64-translation-using-the-64KB-granule?lang=en#mdsec_translation_using_the_64kb_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-10-VMSAv8-64-translation-using-the-64KB-granule?lang=en#mdsec_translation_using_the_64kb_granule">VMSAv8-64 translation using the 64KB granule</a>, a stage 1 or stage 2 initial lookup at level 1 is required when 42 ≤ *n* ≤ 47. For these lookups:

- The size of the translation table is 2<sup>(*n*-39)</sup> bytes. This means the size of the translation table, at this level, is always less than the granule size. The address of this translation table must align to the size of the table.

- Bits\[*n*:42\] of the input address are bits\[(*n* - 39):3\] of the descriptor offset in the translation table.

- Bits\[47:(*n*-38)\] of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd">TTBR_ELx</a> specify the translation table base address.

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#fig_cbbfdejh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#fig_cbbfdejh">Figure K8-7</a> shows this lookup:

<div id="fig_cbbfdejh" class="documents-fignone">

<div>

<span class="documents-figcap">Figure K8-7 Initial lookup for VMSAv8-64 using the 64KB granule, starting at level 1</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a8a0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a8a0" alt="Initial lookup for VMSAv8-64 using the 64KB granule, starting at level 1" />

</div>

**K8.1.1.3.2 Initial lookup at level 2, 64KB translation granule**

This subsection describes initial lookups with an input address width of (*n*+1) bits, meaning the input address is IA\[*n*:0\].

For a stage 1 or stage 2 initial lookup at level 2, without the use of concatenated translation tables  
As described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-10-VMSAv8-64-translation-using-the-64KB-granule?lang=en#mdsec_translation_using_the_64kb_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-10-VMSAv8-64-translation-using-the-64KB-granule?lang=en#mdsec_translation_using_the_64kb_granule">VMSAv8-64 translation using the 64KB granule</a>, this applies to IA\[*n*:0\], where 29 ≤ *n* ≤ 41. For these lookups:

- There is a single translation table at this level.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd">TTBR_ELx</a>\[47:(*n*-25)\] of the specify the translation table base address.

- Bits\[*n*:29\] of the input address are bits\[(*n*-26):3\] of the descriptor offset in the translation table.

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#fig_cbbdggjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#fig_cbbdggjc">Figure K8-8</a> shows this lookup:

<div id="fig_cbbdggjc" class="documents-fignone">

<div>

<span class="documents-figcap">Figure K8-8 Initial lookup for VMSAv8-64 using the 64KB granule, starting at level 2, without concatenation</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b4f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b4f" alt="Initial lookup for VMSAv8-64 using the 64KB granule, starting at level 2, without concatenation" />

</div>

For a stage 2 initial lookup at level 2, with concatenated translation tables  
As described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-10-VMSAv8-64-translation-using-the-64KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_64kb_translation_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-2-Translation-process/-D8-2-10-VMSAv8-64-translation-using-the-64KB-granule?lang=en#mdsec_stage_2_address_translation_using_the_64kb_translation_granule">VMSAv8-64 Stage 2 address translation using the 64KB translation granule</a>, this applies to IA\[*n*:0\], where 42 ≤ *n* ≤ 45. For these lookups:

- There are 2<sup>(*m*-41)</sup> concatenated translation tables at this level.

- These concatenated translation tables must be aligned to 2<sup>(*m*-41)</sup> × 64KB. This means <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd">TTBR_ELx</a>\[(*n*-26):16\] must be zero.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#chdbibbd">TTBR_ELx</a>\[47:(*n*-25)\] specify the base address of the block of translation tables.

- Bits\[ *n*:42\] of the input address are bits\[(*n*-26):16\] of the descriptor offset from the base address of the block of translation tables.

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#fig_chdfebbh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-1-AArch64-Address-translation-examples/-K8-1-1-Examples-of-performing-the-initial-lookup?lang=en#fig_chdfebbh">Figure K8-9</a> shows this lookup:

<div id="fig_chdfebbh" class="documents-fignone">

<div>

<span class="documents-figcap">Figure K8-9 Initial lookup for VMSAv8-64 using the 64KB granule, starting at level 2, with concatenation</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ec0?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ec0" alt="Initial lookup for VMSAv8-64 using the 64KB granule, starting at level 2, with concatenation" />

</div>
