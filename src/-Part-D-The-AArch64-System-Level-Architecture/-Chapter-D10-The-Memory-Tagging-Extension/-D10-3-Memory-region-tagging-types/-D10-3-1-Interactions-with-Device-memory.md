##### ​D10.3.1 Interactions with Device
memory

##### D10.3.1 Interactions with Device memory

<div class="documents-inline-definition-list">

I <sub>NLXDF</sub>  
<div id="nlxdf">

If a memory region has the Device memory type, the memory region is not *Tagged*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WHXBY</sub>  
<div id="whxby">

A write of data by an <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-460-STZGM?lang=en#isa_stzgm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-460-STZGM?lang=en#isa_stzgm">STZGM</a> instruction to any type of Device memory is <span class="small">CONSTRAINED UNPREDICTABLE</span> between:

- Zeroing the data at the specified locations.

- Generating an Alignment Fault determined by the memory type.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JMXVK</sub>  
<div id="jmxvk">

For a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-31-DC-GVA--Data-Cache-set-Allocation-Tag-by-VA?lang=en#reg_aarch64_dc_gva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-31-DC-GVA--Data-Cache-set-Allocation-Tag-by-VA?lang=en#reg_aarch64_dc_gva">DC GVA</a> instruction to any type of Device memory it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the instruction generates an Alignment Fault determined by the memory type.

</div>

</div>
