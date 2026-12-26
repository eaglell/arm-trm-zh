##### ​D8.6.7 Stage 2 Shareability
attributes

##### D8.6.7 Stage 2 Shareability attributes

<div class="documents-inline-definition-list">

I <sub>CGGBV</sub>  
<div id="cggbv">

The stage 2 Shareability attributes are not affected by the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.FWB.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DNZJQ</sub>  
<div id="dnzjq">

For Normal Cacheable memory, if the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.DS is 0, then the SH\[1:0\] field in a stage 2 translation Block descriptor and Page descriptor encodes the Shareability attributes of the descriptor OA, as shown in the following table:

<div>

| SH\[1:0\] | Normal memory                                                  |
|-----------|----------------------------------------------------------------|
| 00        | Non-shareable                                                  |
| 01        | Reserved, <span class="small">CONSTRAINED UNPREDICTABLE</span> |
| 10        | Outer Shareable                                                |
| 11        | Inner Shareable                                                |

Table D8-102 Stage 2 Shareability attributes

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HTSGQ</sub>  
<div id="htsgq">

For Normal Cacheable memory, if the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.DS is 1, then the stage 2 translation Shareability is determined by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.SH0.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YHCTP</sub>  
<div id="yhctp">

For Device memory and Normal Non-cacheable memory, the Shareability attributes of the stage 2 translation descriptor OA are treated as Outer Shareable.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LPRLS</sub>  
<div id="lprls">

If the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-230-VTCR-EL2--Virtualization-Translation-Control-Register?lang=en#reg_aarch64_vtcr_el2">VTCR_EL2</a>.DS is 1, then the stage 2 translation descriptor bits\[9:8\] are OA\[51:50\] instead of SH\[1:0\].

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DPSTX</sub>  
<div id="dpstx">

For more information, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-19-Reserved-values-in-System-and-memory-mapped-registers-and-translation-table-entries?lang=en#cegfjdfd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-19-Reserved-values-in-System-and-memory-mapped-registers-and-translation-table-entries?lang=en#cegfjdfd">Reserved values in System and memory-mapped registers and translation table entries</a>.

</div>

</div>

###### D8.6.7.1 Combining the stage 1 and stage 2 Shareability attributes for Normal memory

<div class="documents-inline-definition-list">

I <sub>LTFXF</sub>  
<div id="ltfxf">

The value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.FWB does not affect how Shareability attributes from stage 1 and stage 2 are combined.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WLQYW</sub>  
<div id="wlqyw">

If the resultant memory type from a stage 1 and stage 2 translation is one of the following, the memory region is treated as Outer Shareable:

- Any Device memory type.

- Normal Inner Non-cacheable, Outer Non-cacheable.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZNLRJ</sub>  
<div id="znlrj">

For a memory region with a resultant memory type of Normal that is not Inner Non-cacheable, Outer Non-cacheable, the stage 1 and stage 2 Shareability attributes can be combined as shown in the following table:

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

Table D8-103 Combining stage 1 and stage 2 Shareability attributes

</div>

</div>

</div>
