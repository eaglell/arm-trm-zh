##### ​K8.2.1 Address translation examples using
the VMSAv8-32 Short descriptor translation table format

##### K8.2.1 Address translation examples using the VMSAv8-32 Short descriptor translation table format

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-1-VMSAv8-32-Short-descriptor-Translation-Table-format-descriptors?lang=en#cacbacgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-1-VMSAv8-32-Short-descriptor-Translation-Table-format-descriptors?lang=en#cacbacgh">VMSAv8-32 Short-descriptor Translation Table format descriptors</a> describes the memory section and page option for a single VMSAv8-32 address translation. The following sections show the full translation flow for each of these options:

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#babhffia" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#babhffia">Translation flow for a Supersection</a>.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#babdbchd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#babdbchd">Translation flow for a Section</a>.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#babbdieb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#babbdieb">Translation flow for a Large page</a>.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#c4babiahhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#c4babiahhd">Translation flow for a Small page</a>.

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#beifbafg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#beifbafg">The address and Properties fields shown in the translation flows</a> summarizes the information returned by the lookup.

###### K8.2.1.1 Translation flow for a Supersection

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#fig_cbhcifbf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#fig_cbhcifbf">Figure K8-14</a> shows the complete translation flow for a Supersection. For more information about the fields shown in this figure, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#beifbafg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#beifbafg">The address and Properties fields shown in the translation flows</a>.

<div id="fig_cbhcifbf" class="documents-fignone">

<div>

<span class="documents-figcap">Figure K8-14 VMSAv8-32 Short-descriptor Supersection address translation</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ace9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ace9" alt="VMSAv8-32 Short-descriptor Supersection address translation" />

</div>

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#fig_cbhcifbf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#fig_cbhcifbf">Figure K8-14</a> shows how, when the input address, the VA, addresses a Supersection, the top four bits of the *Supersection index* bits of the address overlap the bottom four bits of the *Table index* bits. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-1-VMSAv8-32-Short-descriptor-Translation-Table-format-descriptors?lang=en#cbhdajaf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-1-VMSAv8-32-Short-descriptor-Translation-Table-format-descriptors?lang=en#cbhdajaf">Additional requirements for Short-descriptor format translation tables</a>.

###### K8.2.1.2 Translation flow for a Section

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#fig_cbheahee" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#fig_cbheahee">Figure K8-15</a> shows the complete translation flow for a Section. For more information about the fields shown in this figure, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#beifbafg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#beifbafg">The address and Properties fields shown in the translation flows</a>.

<div id="fig_cbheahee" class="documents-fignone">

<div>

<span class="documents-figcap">Figure K8-15 VMSAv8-32 Short-descriptor Section address translation</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a778?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a778" alt="VMSAv8-32 Short-descriptor Section address translation" />

</div>

###### K8.2.1.3 Translation flow for a Large page

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#fig_cacdabgb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#fig_cacdabgb">Figure K8-16</a> shows the complete translation flow for a Large page. For more information about the fields shown in this figure, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#beifbafg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#beifbafg">The address and Properties fields shown in the translation flows</a>.

<div id="fig_cacdabgb" class="documents-fignone">

<div>

<span class="documents-figcap">Figure K8-16 VMSAv8-32 Short-descriptor Large page address translation</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b0f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b0f" alt="VMSAv8-32 Short-descriptor Large page address translation" />

</div>

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#fig_cacdabgb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#fig_cacdabgb">Figure K8-16</a> shows how, when the input address, the VA, addresses a Large page, the top four bits of the *page index* bits of the address overlap the bottom four bits of the *level 2 table index* bits. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-1-VMSAv8-32-Short-descriptor-Translation-Table-format-descriptors?lang=en#cbhdajaf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-1-VMSAv8-32-Short-descriptor-Translation-Table-format-descriptors?lang=en#cbhdajaf">Additional requirements for Short-descriptor format translation tables</a>.

###### K8.2.1.4 Translation flow for a Small page

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#fig_caccjadj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#fig_caccjadj">Figure K8-17</a> shows the complete translation flow for a Small page. For more information about the fields shown in this figure, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#beifbafg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K8-Address-Translation-Examples/-K8-2-AArch32-Address-translation-examples/-K8-2-1-Address-translation-examples-using-the-VMSAv8-32-Short-descriptor-translation-table-format?lang=en#beifbafg">The address and Properties fields shown in the translation flows</a>.

<div id="fig_caccjadj" class="documents-fignone">

<div>

<span class="documents-figcap">Figure K8-17 VMSAv8-32 Short-descriptor Small page address translation</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b069?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b069" alt="VMSAv8-32 Short-descriptor Small page address translation" />

</div>

###### K8.2.1.5 The address and Properties fields shown in the translation flows

For the Non-secure PL1&0 stage 1 translation tables:

- Any descriptor address is the IPA of the required descriptor.

- The final output address is the IPA of the Section, Supersection, Large page, or Small page.

In these cases, a PL1&0 stage 2 translation is performed to translate the IPA to the required PA.

Otherwise, the address is the PA of the descriptor, Section, Supersection, Large page, or Small page.

*Properties* indicates register or translation table fields that return information, other than address information, about the translation or the targeted memory region. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-3-Translation-tables/-G5-3-2-Information-returned-by-a-translation-table-lookup?lang=en#beibeddj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-3-Translation-tables/-G5-3-2-Information-returned-by-a-translation-table-lookup?lang=en#beibeddj">Information returned by a translation table lookup</a>, and the description of the register or translation table descriptor.

For translations using the Short-descriptor translation table format, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-1-VMSAv8-32-Short-descriptor-Translation-Table-format-descriptors?lang=en#cacbacgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-4-The-VMSAv8-32-Short-descriptor-translation-table-format/-G5-4-1-VMSAv8-32-Short-descriptor-Translation-Table-format-descriptors?lang=en#cacbacgh">VMSAv8-32 Short-descriptor Translation Table format descriptors</a> describes the descriptors formats.
