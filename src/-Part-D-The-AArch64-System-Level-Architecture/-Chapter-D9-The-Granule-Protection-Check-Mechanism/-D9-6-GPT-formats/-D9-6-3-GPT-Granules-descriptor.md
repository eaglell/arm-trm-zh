##### ​D9.6.3
GPT Granules descriptor

##### D9.6.3 GPT Granules descriptor

<div class="documents-inline-definition-list">

I <sub>NRSQJ</sub>  
<div id="nrsqj">

The following figure shows the level 1 GPT Granules descriptor format:

<div id="fig_mdfig_gptgranulesdescriptor" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D9-4 Level 1 GPT Granules descriptor format</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b263?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b263" alt="Level 1 GPT Granules descriptor format" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HJWQH</sub>  
<div id="hjwqh">

An 8-byte GPT Granules descriptor contains the GPI values for 16 physical granules. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-6-GPT-formats/-D9-6-5-GPI-field-encoding-in-GPT-descriptors?lang=en#mdsec_gpi_field_encoding_in_gpt_descriptors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-6-GPT-formats/-D9-6-5-GPI-field-encoding-in-GPT-descriptors?lang=en#mdsec_gpi_field_encoding_in_gpt_descriptors">GPI field encoding in GPT descriptors</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QDCZJ</sub>  
<div id="qdczj">

The following table describes how the GPI values within one Granules descriptor are indexed:

<div>

| GPCCR_EL3.PGS | Size indicated | Within Granules descriptor |
|---------------|----------------|----------------------------|
| `0b00`        | 4KB            | *i* = PA\[15:12\]          |
| `0b10`        | 16KB           | *i* = PA\[17:14\]          |
| `0b01`        | 64KB           | *i* = PA\[19:16\]          |

</div>

The GPI value to use is descriptor bits \[(4\**i*) + 3 : (4\**i*)\].

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GQPWL</sub>  
<div id="gqpwl">

GPT level 1 entry bits\[3:0\] are a valid GPI encoding, indicating the entry is a GPT Granules descriptor. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-6-GPT-formats/-D9-6-5-GPI-field-encoding-in-GPT-descriptors?lang=en#mdsec_gpi_field_encoding_in_gpt_descriptors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-6-GPT-formats/-D9-6-5-GPI-field-encoding-in-GPT-descriptors?lang=en#mdsec_gpi_field_encoding_in_gpt_descriptors">GPI field encoding in GPT descriptors</a>.

</div>

</div>
