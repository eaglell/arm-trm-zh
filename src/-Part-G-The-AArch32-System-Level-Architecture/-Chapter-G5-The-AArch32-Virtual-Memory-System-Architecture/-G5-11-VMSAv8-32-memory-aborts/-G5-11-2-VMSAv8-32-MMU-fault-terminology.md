##### ​G5.11.2 VMSAv8-32 MMU fault
terminology

##### G5.11.2 VMSAv8-32 MMU fault terminology

The Armv7 Large Physical Address Extension introduced new terminology for faults on a stage of address translation, to provide consistent terminology across all implementations. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-11-VMSAv8-32-memory-aborts/-G5-11-2-VMSAv8-32-MMU-fault-terminology?lang=en#tbl_beicedgj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-11-VMSAv8-32-memory-aborts/-G5-11-2-VMSAv8-32-MMU-fault-terminology?lang=en#tbl_beicedgj">Table G5-24</a> shows the terminology used in this Manual for an <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-11-VMSAv8-32-memory-aborts?lang=en#aa32_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-11-VMSAv8-32-memory-aborts?lang=en#aa32_mmu_fault">MMU faults</a>, compared with older Arm documentation. The current terms are the same for faults that occur with the Short-descriptor translation table format and with the Long-descriptor format, and also apply to faults in a level 3 lookup when using the Long-descriptor translation table format.

<div>

<table id="tbl_beicedgj">
<caption>Table G5-24 MMU fault terminology</caption>
<thead>
<tr class="header">
<th>Current term</th>
<th>Old term</th>
<th>Note</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Level 1 Translation fault</td>
<td>Section Translation fault</td>
<td>-</td>
</tr>
<tr class="even">
<td>Level 2 Translation fault</td>
<td>Page Translation fault</td>
<td>-</td>
</tr>
<tr class="odd">
<td>Level 3 Translation fault</td>
<td>-</td>
<td>Long-descriptor translation table format only.</td>
</tr>
<tr class="even">
<td>Level 1 Access flag fault</td>
<td>Section Access flag fault</td>
<td>-</td>
</tr>
<tr class="odd">
<td>Level 2 Access flag fault</td>
<td>Page Access flag fault</td>
<td>-</td>
</tr>
<tr class="even">
<td>Level 3 Access flag fault</td>
<td>-</td>
<td>Long-descriptor translation table format only.</td>
</tr>
<tr class="odd">
<td><p>Level 1 Domain fault</p>
<p> </p>
<p> </p></td>
<td>Section Domain fault</td>
<td rowspan="2"><p>Short-descriptor translation table format only, except for reporting faults on address translation instructions in the 64-bit <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-121-PAR--Physical-Address-Register?lang=en#reg_aarch32_par" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-121-PAR--Physical-Address-Register?lang=en#reg_aarch32_par">PAR</a>, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-13-Address-translation-instructions/-G5-13-3-Determining-the-PAR-format?lang=en#beijhiig" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-13-Address-translation-instructions/-G5-13-3-Determining-the-PAR-format?lang=en#beijhiig">Determining the PAR format</a>.</p>
<p>Cannot occur at level 3.</p></td>
</tr>
<tr class="even">
<td>Level 2 Domain fault</td>
<td>Page Domain fault</td>
</tr>
<tr class="odd">
<td>Level 1 Permission fault</td>
<td>Section Permission fault</td>
<td>-</td>
</tr>
<tr class="even">
<td>Level 2 Permission fault</td>
<td>Page Permission fault</td>
<td>-</td>
</tr>
<tr class="odd">
<td>Level 3 Permission fault</td>
<td>-</td>
<td>Long-descriptor translation table format only.</td>
</tr>
</tbody>
</table>

Table G5-24 MMU fault terminology

</div>

In an implementation that includes EL2, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-11-VMSAv8-32-memory-aborts?lang=en#aa32_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-11-VMSAv8-32-memory-aborts?lang=en#aa32_mmu_fault">MMU faults</a> are also classified by the translation stage at which the fault is generated. This means that a memory access from a Non-secure PL1 or EL0 mode can generate:

- A stage 1 <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-11-VMSAv8-32-memory-aborts?lang=en#aa32_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-11-VMSAv8-32-memory-aborts?lang=en#aa32_mmu_fault">MMU fault</a>, for example, a stage 1 Translation fault.

- A stage 2 <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-11-VMSAv8-32-memory-aborts?lang=en#aa32_mmu_fault" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-11-VMSAv8-32-memory-aborts?lang=en#aa32_mmu_fault">MMU fault</a>, for example, a stage 2 Translation fault.
