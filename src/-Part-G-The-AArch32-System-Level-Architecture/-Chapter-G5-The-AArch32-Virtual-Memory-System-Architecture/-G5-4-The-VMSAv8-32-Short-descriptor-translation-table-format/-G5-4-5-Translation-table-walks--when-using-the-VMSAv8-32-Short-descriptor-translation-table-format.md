##### ​G5.4.5 Translation table walks, when using
the VMSAv8-32 Short-descriptor translation table format

##### G5.4.5 Translation table walks, when using the VMSAv8-32 Short-descriptor translation table format

When using the Short-descriptor translation table format, and a memory access requires a translation table walk:

- A section-mapped access only requires a read of the level 1 translation table.

- A page-mapped access also requires a read of the level 2 translation table.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-5-Translation-table-walks--when-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#beiebcce" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-5-Translation-table-walks--when-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#beiebcce">Reading a level 1 translation table</a> describes how either <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-168-TTBR1--Translation-Table-Base-Register-1?lang=en#reg_aarch32_ttbr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-168-TTBR1--Translation-Table-Base-Register-1?lang=en#reg_aarch32_ttbr1">TTBR1</a> or <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-167-TTBR0--Translation-Table-Base-Register-0?lang=en#reg_aarch32_ttbr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-167-TTBR0--Translation-Table-Base-Register-0?lang=en#reg_aarch32_ttbr0">TTBR0</a> is used, with the accessed VA, to determine the address of the level 1 descriptor.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-5-Translation-table-walks--when-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#beiebcce" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-5-Translation-table-walks--when-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#beiebcce">Reading a level 1 translation table</a> shows the output address as A\[39:0\]:

- For a Non-secure PL1&0 stage 1 translation, this is the IPA of the required descriptor. A Non-secure PL1&0 stage 2 translation of this address is performed to obtain the PA of the descriptor.

- Otherwise, this address is the PA of the required descriptor.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-5-Translation-table-walks--when-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#cbhfjaee" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-5-Translation-table-walks--when-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#cbhfjaee">The full translation flow for Sections, Supersections, Small pages and Large pages</a> then shows the complete translation flow for each valid memory access.

###### G5.4.5.1 Reading a level 1 translation table

When performing a fetch based on <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-167-TTBR0--Translation-Table-Base-Register-0?lang=en#reg_aarch32_ttbr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-167-TTBR0--Translation-Table-Base-Register-0?lang=en#reg_aarch32_ttbr0">TTBR0</a>:

- The address bits taken from <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-167-TTBR0--Translation-Table-Base-Register-0?lang=en#reg_aarch32_ttbr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-167-TTBR0--Translation-Table-Base-Register-0?lang=en#reg_aarch32_ttbr0">TTBR0</a> vary between bits\[31:14\] and bits\[31:7\].

- The address bits taken from the VA, that is the input address for the translation, vary between bits\[31:20\] and bits\[24:20\].

The width of the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-167-TTBR0--Translation-Table-Base-Register-0?lang=en#reg_aarch32_ttbr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-167-TTBR0--Translation-Table-Base-Register-0?lang=en#reg_aarch32_ttbr0">TTBR0</a> and VA fields depend on the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr">TTBCR</a>.N, as <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-5-Translation-table-walks--when-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#fig_beiiabfj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-5-Translation-table-walks--when-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#fig_beiiabfj">Figure G5-7</a> shows.

When performing a fetch based on <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-168-TTBR1--Translation-Table-Base-Register-1?lang=en#reg_aarch32_ttbr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-168-TTBR1--Translation-Table-Base-Register-1?lang=en#reg_aarch32_ttbr1">TTBR1</a>, Bits <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-168-TTBR1--Translation-Table-Base-Register-1?lang=en#reg_aarch32_ttbr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-168-TTBR1--Translation-Table-Base-Register-1?lang=en#reg_aarch32_ttbr1">TTBR1</a>\[31:14\] are concatenated with bits\[31:20\] of the VA. This makes the fetch equivalent to that shown in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-5-Translation-table-walks--when-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#fig_beiiabfj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-5-Translation-table-walks--when-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#fig_beiiabfj">Figure G5-7</a>, with N==0.

> #### Note
>
> See <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#beifbafg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#beifbafg">The address and Properties fields shown in the translation flows</a> for more information about the *Properties* label used in this and other figures.

<div id="fig_beiiabfj" class="documents-fignone">

<div>

<span class="documents-figcap">Figure G5-7 Accessing level 1 translation table based on TTBR0, Short-descriptor format</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a14b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a14b" alt="Accessing level 1 translation table based on TTBR0, Short-descriptor format" />

</div>

Regardless of which register is used as the base for the fetch, the resulting output address selects a four-byte translation table entry that is one of:

- A level 1 descriptor for a Section or Supersection.

- A descriptor for a *translation table*, that points to a level 2 translation table. In this case:

  - A second fetch is performed to retrieve a level 2 descriptor.

  - The descriptor also contains some attributes for the access, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-1-VMSAv8-32-Short-descriptor-Translation-Table-format-descriptors?lang=en#fig_beibjfce" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-1-VMSAv8-32-Short-descriptor-Translation-Table-format-descriptors?lang=en#fig_beibjfce">Figure G5-4</a>.

- A faulting entry.

###### G5.4.5.2 The full translation flow for Sections, Supersections, Small pages and Large pages

In a translation table walk, only the initial lookup uses the translation table base address from the appropriate <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#cegcjgag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#cegcjgag">TTBR</a>. Subsequent lookups use a combination of address information from:

- The Table descriptor read in the previous lookup.

- The input address.

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#babcjdaf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#babcjdaf">Address translation examples using the VMSAv8-32 Short descriptor translation table format</a> shows the full translation flow for each of the memory section and page options. As described in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-1-VMSAv8-32-Short-descriptor-Translation-Table-format-descriptors?lang=en#cacbacgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-1-VMSAv8-32-Short-descriptor-Translation-Table-format-descriptors?lang=en#cacbacgh">VMSAv8-32 Short-descriptor Translation Table format descriptors</a>, these options are:

Supersection  
A 16 MB memory region, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#babhffia" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#babhffia">Translation flow for a Supersection</a>.

Section  
A 1 MB memory region, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#babdbchd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#babdbchd">Translation flow for a Section</a>.

Large page  
A 64 KB memory region, described by the combination of:

- A level 1 translation table entry that indicates the address of a level 2 translation table.

- A level 2 descriptor that indicates a Large page.

See <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#babbdieb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#babbdieb">Translation flow for a Large page</a>.

Small page  
A 4 KB memory region, described by the combination of:

- A level 1 translation table entry that indicates the address of a level 2 translation table.

- A level 2 descriptor that indicates a Small page.

See <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#c4babiahhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#c4babiahhd">Translation flow for a Small page</a>.
