#### ​D9.5 GPT caching and invalidation

#### D9.5 GPT caching and invalidation

<div class="documents-inline-definition-list">

R <sub>YJGPL</sub>  
<div id="yjgpl">

All fetches of GPT information use Normal memory types.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RKFVK</sub>  
<div id="rkfvk">

The Cacheability and Shareability attributes of GPT fetches are configured in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CDFPQ</sub>  
<div id="cdfpq">

Fetched GPT information might be cached in a data cache, according to the Normal memory Cacheability attributes and allocation hints configured in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZJYLQ</sub>  
<div id="zjylq">

The Cacheability of GPT fetches is controlled by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.{IRGN, ORGN} and is not affected by the SCTLR_ELx.C or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{CD, DC} control bits.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XNFGN</sub>  
<div id="xnfgn">

GPT fetches are made with behavior consistent with PBHA being disabled or programmed to zero, regardless of the PBHA configuration at stage 1 and stage 2. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-2-Page-Based-Hardware-attributes?lang=en#mdsec_page_based_hardware_attributes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-2-Page-Based-Hardware-attributes?lang=en#mdsec_page_based_hardware_attributes">Page Based Hardware attributes</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YMSWK</sub>  
<div id="ymswk">

GPT entries are permitted to be cached in TLBs combined with stage 1 and stage 2 information, as long as the requirements of TLB invalidation instructions are met.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VFKSY</sub>  
<div id="vfksy">

TLBs containing GPT information are disabled at reset. Any <span class="small">IMPLEMENTATION DEFINED</span> or <span class="small">UNKNOWN</span> GPT information in TLBs has no effect on accesses until granule protection checks, or any stages of translation are enabled.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YMRVT</sub>  
<div id="ymrvt">

GPT information cached in a TLB is permitted to be shared across multiple PEs, except for PEs with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.GPC set to 0 and all translation stages disabled.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XLDKK</sub>  
<div id="xldkk">

For two PEs that are permitted to share GPT information cached in TLBs, if the configuration of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-56-GPTBR-EL3--Granule-Protection-Table-Base-Register?lang=en#reg_aarch64_gptbr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-56-GPTBR-EL3--Granule-Protection-Table-Base-Register?lang=en#reg_aarch64_gptbr_el3">GPTBR_EL3</a>, and the GPT is not consistent across those PEs, then the behavior on one PE is a <span class="small">CONSTRAINED UNPREDICTABLE</span> choice of:

- The configuration for that PE.

- The configuration of the other PE.

- A combination of the configuration of the two PEs.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BSPQD</sub>  
<div id="bspqd">

To avoid <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, Root firmware must ensure that both:

- Before <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.GPC is set to 1, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-56-GPTBR-EL3--Granule-Protection-Table-Base-Register?lang=en#reg_aarch64_gptbr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-56-GPTBR-EL3--Granule-Protection-Table-Base-Register?lang=en#reg_aarch64_gptbr_el3">GPTBR_EL3</a> are otherwise configured consistently with other PEs.

- Before enabling any translation stage, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.GPC is set to 1.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RQCBQ</sub>  
<div id="rqcbq">

A level 0 GPT entry is reachable if the entry is in the configured PA range of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-56-GPTBR-EL3--Granule-Protection-Table-Base-Register?lang=en#reg_aarch64_gptbr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-56-GPTBR-EL3--Granule-Protection-Table-Base-Register?lang=en#reg_aarch64_gptbr_el3">GPTBR_EL3</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>, and GPT configuration does not generate a GPC fault at level 0.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MGSTK</sub>  
<div id="mgstk">

A level 1 GPT entry is reachable if a reachable or previously cached level 0 GPT entry points to it, and that level 0 GPT entry does not generate a GPC fault.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BFQRM</sub>  
<div id="bfqrm">

GPT entries may only be fetched if they are reachable.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QBKYP</sub>  
<div id="qbkyp">

GPT entries may only be cached in a TLB if they are reachable and valid.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JMYRB</sub>  
<div id="jmyrb">

Because GPT entries are permitted to be cached in a TLB if they are reachable and valid, translations that result in a GPF are permitted to be cached in a TLB.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DRHKK</sub>  
<div id="drhkk">

All of the following are the TLB maintenance instructions that invalidate cached GPT entries:

- `TLBI RPAOS, <Xt>`.

- `TLBI RPALOS, <Xt>`.

- `TLBI PAALLOS`.

- `TLBI PAALL`.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YBBZK</sub>  
<div id="ybbzk">

The `TLBI *PA*` instructions are only present at EL3. They are <span class="small">UNDEFINED</span> at EL2 and below.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NBJFD</sub>  
<div id="nbjfd">

`TLBI *PA*` instructions invalidate GPT information cached in TLB entries, including in intermediate TLB caching structures, according to the requirements specified in this section.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JJHVQ</sub>  
<div id="jjhvq">

The Arm architecture permits a range of TLB implementation styles, including TLB caching structures that store entries that combine information from stage 1 and stage 2 translation table entries.

GPT information is permitted to be cached in combination with information from stage 1 and stage 2 translation table entries, as long as the requirements for invalidation of GPT information by `TLBI *PA*` operations are met. For example:

- An implementation that caches GPT information separately from stage 1 and stage 2 information is only required to invalidate GPT information as a result of a `TLBI *PA*` operation.

- An implementation that caches entries that combine stage 2 OA information with GPT information must invalidate all such entries in response to a `TLBI PAALLOS` operation.

- An implementation that caches entries that combine information from stage 2 level 2 Table descriptors with GPT information must invalidate those entries in response to a `TLBI *PA*` operation that matches the next-level address of those level 2 Table descriptors. It is not required to invalidate those entries when a `TLBI *PA*` matches the PA that the level 2 descriptor was fetched from.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XZTJV</sub>  
<div id="xztjv">

A `TLBI RPA*` instruction applies to TLB entries containing GPT information relating to the supplied PA range.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZDVNB</sub>  
<div id="zdvnb">

A `TLBI PAALL*` instruction applies to all TLB entries containing GPT information.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BKJTM</sub>  
<div id="bkjtm">

A `TLBI PAALL*` instruction also applies to any TLB entry derived from GPC configuration register fields that are permitted to be cached in a TLB.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JQRVK</sub>  
<div id="jqrvk">

The remaining instruction syntax is the same as for Armv8-A. This means:

- `{R}` is a specifier denoting range-based invalidation.

- `{L}` is an optional specifier that reduces the scope of the invalidation to cached GPT entries fetched from the final level of the GPT walk.

- `{OS}` specifies that the TLBI applies to all the TLBs in the Outer Shareable domain. `TLBI *PA*` operations without `OS` are only required to apply to the PE executing the operation.

- `<Xt>` specifies that the instruction takes an `X` register as an argument to pass additional information about the invalidation scope.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LRKLF</sub>  
<div id="lrklf">

For `TLBI *PA*` instructions, Outer Shareable scope is sufficient to affect all TLBs in the system.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SXTLQ</sub>  
<div id="sxtlq">

The `TLBI *PA*` operations do not have an nXS qualifier and always behave as though they are issued without an nXS qualifier.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FRSHC</sub>  
<div id="frshc">

The Arm architecture has <span class="small">IMPLEMENTATION DEFINED</span> support for TLB lockdown, and the interaction between TLB lockdown and existing data TLB maintenance instructions is <span class="small">IMPLEMENTATION DEFINED</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BFXRL</sub>  
<div id="bfxrl">

`TLBI *PA*` operations affect TLB entries containing GPT information regardless of any TLB lockdown configuration.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TMCTS</sub>  
<div id="tmcts">

The `TLBI *PA*` operations have the same rules for ordering, observability, and completion as all other TLBI instructions.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PLYZN</sub>  
<div id="plyzn">

The `TLBI RPAOS` instruction invalidates TLB entries containing GPT information from any level of the GPT walk relating to the supplied PA range.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VLLLY</sub>  
<div id="vllly">

The `TLBI RPALOS` instruction invalidates TLB entries containing GPT information from the final level of the GPT walk relating to the supplied PA range.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZZJVG</sub>  
<div id="zzjvg">

Consistent with all other `TLBI` instructions, over-invalidation is permitted, and under-invalidation is not.

</div>

</div>
