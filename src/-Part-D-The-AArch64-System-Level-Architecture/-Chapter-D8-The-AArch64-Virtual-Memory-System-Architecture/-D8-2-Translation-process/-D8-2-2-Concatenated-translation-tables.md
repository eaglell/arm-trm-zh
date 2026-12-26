##### ​D8.2.2 Concatenated translation
tables

##### D8.2.2 Concatenated translation tables

<div class="documents-inline-definition-list">

R <sub>MCGQP</sub>  
<div id="mcgqp">

All statements in this section apply only to the VMSAv8-64 translation system.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TDMHR</sub>  
<div id="tdmhr">

For the initial lookup of a stage 2 address translation, up to 16 translation tables can be concatenated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HRSBS</sub>  
<div id="hrsbs">

For a stage 2 translation, if the translation table in the initial lookup level would require 16 or fewer entries, then the stage 2 translation can be configured to have all of the following properties:

- The initial lookup of the stage 2 translation starts at the next lookup level.

- A number of translation tables corresponding to the original number of translation table entries at the previously initial lookup level are concatenated at that next lookup level.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DXBSH</sub>  
<div id="dxbsh">

For the 16KB translation granule, if the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.DS is 0 and a 48-bit address size is translated by the stage 2 translation, then the initial lookup is required to start at level 1 with two concatenated translation tables.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JKZFY</sub>  
<div id="jkzfy">

For the initial lookup in a stage 2 translation, if concatenated translation tables are used, then all of the following apply:

- Up to four additional IA bits are resolved by the initial lookup.

- For each additional *n* IA bits resolved by the initial lookup, the number of least significant translation table base address bits held in the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a> is reduced by *n* bits.

- For each additional *n* IA bits resolved by the initial lookup, 2<sup>n</sup> concatenated translation tables are required at the initial lookup level.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DRXGV</sub>  
<div id="drxgv">

Using a concatenated translation table eliminates the overhead of an extra lookup level.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YXFPJ</sub>  
<div id="yxfpj">

If concatenated translation tables are used, then software is required to do all of the following:

- Align the base address of the first translation table to the sum of the size of the memory occupied by the concatenated translation tables.

- Program <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-233-VTTBR-EL2--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch64_vttbr_el2">VTTBR_EL2</a> or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-229-VSTTBR-EL2--Virtualization-Secure-Translation-Table-Base-Register?lang=en#reg_aarch64_vsttbr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-229-VSTTBR-EL2--Virtualization-Secure-Translation-Table-Base-Register?lang=en#reg_aarch64_vsttbr_el2">VSTTBR_EL2</a> with the address of the first translation table in the set of concatenated translation tables.

- Program <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a> or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-228-VSTCR-EL2--Virtualization-Secure-Translation-Control-Register?lang=en#reg_aarch64_vstcr_el2">VSTCR_EL2</a> with the initial lookup level.

</div>

</div>
