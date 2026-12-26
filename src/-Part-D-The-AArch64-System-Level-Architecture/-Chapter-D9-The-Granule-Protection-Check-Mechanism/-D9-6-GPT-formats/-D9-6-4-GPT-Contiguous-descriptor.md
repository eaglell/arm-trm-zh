##### ​D9.6.4
GPT Contiguous descriptor

##### D9.6.4 GPT Contiguous descriptor

<div class="documents-inline-definition-list">

I <sub>SPSCW</sub>  
<div id="spscw">

The following figure shows the level 1 GPT Contiguous descriptor format:

<div id="fig_mdfig_gptcontiguousdescriptor" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D9-5 Level 1 GPT Contiguous descriptor format</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c88?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c88" alt="Level 1 GPT Contiguous descriptor format" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MVVWZ</sub>  
<div id="mvvwz">

GPT Contiguous descriptor bits\[63:10\] are <span class="small">RES0</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JCXJC</sub>  
<div id="jcxjc">

GPT Contiguous descriptor bits\[9:8\] are the Contig field.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JLQNJ</sub>  
<div id="jlqnj">

GPT Contiguous descriptor bits\[7:4\] are the GPI value. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-6-GPT-formats/-D9-6-5-GPI-field-encoding-in-GPT-descriptors?lang=en#mdsec_gpi_field_encoding_in_gpt_descriptors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-6-GPT-formats/-D9-6-5-GPI-field-encoding-in-GPT-descriptors?lang=en#mdsec_gpi_field_encoding_in_gpt_descriptors">GPI field encoding in GPT descriptors</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BSSVP</sub>  
<div id="bssvp">

GPT level 1 entry bits\[3:0\] are `0b0001`, indicating the entry is a GPT Contiguous descriptor.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BFCGF</sub>  
<div id="bfcgf">

The following table describes the Contig field encoding:

<div>

| Value  | Meaning  |
|--------|----------|
| `0b00` | Reserved |
| `0b01` | 2MB      |
| `0b10` | 32MB     |
| `0b11` | 512MB    |

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MNZWK</sub>  
<div id="mnzwk">

Information from a GPT Contiguous descriptor is permitted to be cached in a TLB or a table walk cache for an input address range up to the size indicated by the Contig field.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CZJSQ</sub>  
<div id="czjsq">

Contiguous regions are naturally-aligned.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QJZQH</sub>  
<div id="qjzqh">

For example, if the Contig field in the Contiguous descriptor for address `0x8000_4000` indicates a 2MB contiguous region, the region is `0x8000_0000` to `0x801F_FFFF`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RQBNP</sub>  
<div id="rqbnp">

GPT entries marked for contiguity are permitted, but not required, to be cached as block entries.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SSKBB</sub>  
<div id="sskbb">

TLB Invalidation of GPT information is only guaranteed by TLB maintenance of the full contiguous range.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KBTDW</sub>  
<div id="kbtdw">

For example, this might be done by executing a `TLBI RPALOS, <Xt>` instruction covering the full range of the contiguous GPT region.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NZJDP</sub>  
<div id="nzjdp">

This requirement on TLBI scope is intended to be the same as the behavior of the Contiguous bit in the VMSA. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-1-The-Contiguous-bit?lang=en#mdsec_the_contiguous_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-1-The-Contiguous-bit?lang=en#mdsec_the_contiguous_bit">The Contiguous bit</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SPLJH</sub>  
<div id="spljh">

If any of the GPI values in GPT descriptors within the range specified by a Contig field differ from each other, then the GPT Contiguous descriptor has been *misprogrammed*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SMQTZ</sub>  
<div id="smqtz">

For an access to a memory location within the range specified by the Contig field, if a GPT Contiguous descriptor has been misprogrammed, then in the absence of other faulting conditions it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether one of the following occurs:

- The access succeeds as though its PA space is permitted by a programmed GPI value in the range.

- The access experiences a GPF consistent with the access not being permitted by one of the GPI values configured for the range.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NNHCF</sub>  
<div id="nnhcf">

If a GPT Contiguous descriptor has the Contig field configured to one value, and other GPT Granules descriptors or Contiguous descriptors within the range indicated by that Contig field are all configured with the same GPI values, then in the absence of both misprogramming and faulting conditions, accesses to that range are correctly checked against the GPI value programmed for the range.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JMVJS</sub>  
<div id="jmvjs">

This behavior is intended to be the same as <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_bbml2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_bbml2">FEAT_BBML2</a> behavior, but with the option of TLB Conflict aborts removed.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-3-Support-levels-for-changing-table-or-block-size?lang=en#mdsec_support_levels_for_changing_block_size" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-3-Support-levels-for-changing-table-or-block-size?lang=en#mdsec_support_levels_for_changing_block_size">Support levels for changing table or block size</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RQFBR</sub>  
<div id="rqfbr">

For more information, see:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-4-GPC-faults?lang=en#mdsec_gpc_faults" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-4-GPC-faults?lang=en#mdsec_gpc_faults">GPC faults</a>

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-5-GPT-caching-and-invalidation?lang=en#mdsec_gpt_caching_and_invalidation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D9-The-Granule-Protection-Check-Mechanism/-D9-5-GPT-caching-and-invalidation?lang=en#mdsec_gpt_caching_and_invalidation">GPT caching and invalidation</a>

</div>

</div>
