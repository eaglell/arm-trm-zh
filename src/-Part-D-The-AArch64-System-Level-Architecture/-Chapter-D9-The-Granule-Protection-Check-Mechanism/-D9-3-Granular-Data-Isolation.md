#### ​D9.3
Granular Data Isolation

#### D9.3 Granular Data Isolation

<div class="documents-inline-definition-list">

R <sub>KWXTL</sub>  
<div id="kwxtl">

All statements in this section require implementation of <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gdi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gdi">FEAT_RME_GDI</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CPKHY</sub>  
<div id="cpkhy">

The Granular Data Isolation feature enables memory isolation of non-PE data flows from the PEs, within an RME system.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KCSQM</sub>  
<div id="kcsqm">

Two PA spaces are defined for non-PE data granules:

- Non-secure Protected (NSP) memory, which is managed by a PE, using the SMMU, on behalf of a NS device in protected mode.

- System Agent (SA) memory, which is fully isolated from the PEs, and any additional memory management is independent from the PEs.

</div>

</div>

> #### Note
>
> NSP memory is intended for media pipelines, with flexible NS software management and strong data confidentiality. SA memory is intended for use by higher security on-chip subsystems that require memory allocation on request.

<div class="documents-inline-definition-list">

I <sub>CQKLR</sub>  
<div id="cqklr">

NSE2 extends NS and NSE for the addressing of PA spaces:

| NSE2 | NSE | NS  | Target PA Space    |
|------|-----|-----|--------------------|
| 0    | 0   | 0   | S - Secure         |
| 0    | 0   | 1   | NS - Non-secure    |
| 0    | 1   | 0   | RT - Root          |
| 0    | 1   | 1   | RL - Realm         |
| 1    | 0   | 0   | SA - System Agent  |
| 1    | 0   | 1   | NSP - NS Protected |
| 1    | 1   | 0   | NA6 - Reserved     |
| 1    | 1   | 1   | NA7 - Reserved     |

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MXHVD</sub>  
<div id="mxhvd">

In a PE with <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gdi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gdi">FEAT_RME_GDI</a>, with the exception of `DC CIPAPA`, `DC CIGDPAPA`, `DC CIPAE` and `DC CIGDPAE`, NSE2 has the effective value of zero within a PE.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QCLPT</sub>  
<div id="qclpt">

A PE is not permitted to access memory within the NSP or the SA PA spaces, from any Security state.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QGYGB</sub>  
<div id="qgygb">

Data within the NSP or the SA PA spaces is not anticipated to require PE managed coherency, through the use of cache maintenance operations to the PoC. However, cache maintenance operations to the PoPA are supported.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CWGLY</sub>  
<div id="cwgly">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gdi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gdi">FEAT_RME_GDI</a> does not define new Security states.

</div>

</div>
