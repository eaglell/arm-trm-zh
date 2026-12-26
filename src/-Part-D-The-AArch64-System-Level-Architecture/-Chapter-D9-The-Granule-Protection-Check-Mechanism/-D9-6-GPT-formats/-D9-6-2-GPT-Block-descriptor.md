##### ​D9.6.2
GPT Block descriptor

##### D9.6.2 GPT Block descriptor

<div class="documents-inline-definition-list">

I <sub>NKQNF</sub>  
<div id="nkqnf">

The following figure shows the level 0 GPT Block descriptor format:

<div id="fig_mdfig_gptblockdescriptor" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D9-3 Level 0 GPT Block descriptor format</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5c5?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5c5" alt="Level 0 GPT Block descriptor format" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PHBLQ</sub>  
<div id="phblq">

GPT Block descriptor bits\[63:8\] are <span class="small">RES0</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FZGCP</sub>  
<div id="fzgcp">

GPT Block descriptor bits\[7:4\] are the GPI value. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-6-GPT-formats/-D9-6-5-GPI-field-encoding-in-GPT-descriptors?lang=en#mdsec_gpi_field_encoding_in_gpt_descriptors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-6-GPT-formats/-D9-6-5-GPI-field-encoding-in-GPT-descriptors?lang=en#mdsec_gpi_field_encoding_in_gpt_descriptors">GPI field encoding in GPT descriptors</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FGPWN</sub>  
<div id="fgpwn">

GPT level 0 entry bits\[3:0\] are `0b0001`, indicating the entry is a GPT Block descriptor.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PLSSK</sub>  
<div id="plssk">

GPT information from a level 0 GPT Block descriptor is permitted to be cached in a TLB as though the block is a contiguous region of granules, each of the size configured in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.PGS.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YNKWN</sub>  
<div id="ynkwn">

If the range encoded in the SIZE field of the invalidation covers the full address range of the Block, as advertised in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.L0GPTSZ, a `TLBI RPA*` operation is only required to invalidate cached information from a level 0 GPT Block descriptor.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GXNNL</sub>  
<div id="gxnnl">

When GPT configuration is changed between the two following structures, Granule protection checks continue to be made correctly, even if a TLBI is not issued:

- A level 0 GPT Block descriptor indicating a GPI value for a region.

- A level 0 GPT Table descriptor pointing at a level 1 table of Contiguous or Granules descriptors that have the same GPI value as the level 0 Block descriptor.

When a level 0 Table descriptor is replaced with a level 0 Block descriptor, the hardware may continue to access the level 1 Table until completion of a non-Last-level TLBI by PA, targeting at least the full address range of the level 0 descriptor. This means that the memory containing the level 1 Table cannot be reclaimed for other uses until completion of that TLBI by PA operation.

</div>

</div>
