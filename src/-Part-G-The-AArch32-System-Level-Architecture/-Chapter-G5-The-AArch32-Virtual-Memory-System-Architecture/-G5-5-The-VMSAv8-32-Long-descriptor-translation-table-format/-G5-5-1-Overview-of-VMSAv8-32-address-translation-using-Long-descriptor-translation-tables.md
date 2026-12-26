##### ​G5.5.1 Overview of VMSAv8-32 address
translation using Long-descriptor translation tables

##### G5.5.1 Overview of VMSAv8-32 address translation using Long-descriptor translation tables

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-1-Overview-of-VMSAv8-32-address-translation-using-Long-descriptor-translation-tables?lang=en#fig_beihhghe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-1-Overview-of-VMSAv8-32-address-translation-using-Long-descriptor-translation-tables?lang=en#fig_beihhghe">Figure G5-8</a> gives a general view of VMSAv8-32 stage 1 address translation when using the Long-descriptor translation table format.

<div id="fig_beihhghe" class="documents-fignone">

<div>

<span class="documents-figcap">Figure G5-8 General view of VMSAv8-32 stage 1 address translation using Long-descriptor format</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b05d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b05d" alt="General view of VMSAv8-32 stage 1 address translation using Long-descriptor format" />

</div>

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-1-Overview-of-VMSAv8-32-address-translation-using-Long-descriptor-translation-tables?lang=en#fig_beihciji" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-1-Overview-of-VMSAv8-32-address-translation-using-Long-descriptor-translation-tables?lang=en#fig_beihciji">Figure G5-9</a> gives a general view of VMSAv8-32 stage 2 address translation. Stage 2 translation always uses the Long-descriptor translation table format.

<div id="fig_beihciji" class="documents-fignone">

<div>

<span class="documents-figcap">Figure G5-9 General view of VMSAv8-32 stage 2 address translation, Long-descriptor translation table format</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aae2?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aae2" alt="General view of VMSAv8-32 stage 2 address translation, Long-descriptor translation table format" />

</div>

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-6-VMSAv8-32-Long-descriptor-translation-table-format-address-lookup-levels?lang=en#chddjecj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-6-VMSAv8-32-Long-descriptor-translation-table-format-address-lookup-levels?lang=en#chddjecj">Use of concatenated translation tables for the initial stage 2 lookup</a> describes how using concatenated level 2 tables means lookup can start at level 2, as referred to in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-1-Overview-of-VMSAv8-32-address-translation-using-Long-descriptor-translation-tables?lang=en#fig_beihciji" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-1-Overview-of-VMSAv8-32-address-translation-using-Long-descriptor-translation-tables?lang=en#fig_beihciji">Figure G5-9</a>.
