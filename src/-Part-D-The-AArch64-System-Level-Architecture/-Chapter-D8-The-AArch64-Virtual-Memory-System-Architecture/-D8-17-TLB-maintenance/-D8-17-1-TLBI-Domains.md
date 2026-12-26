##### ​D8.17.1
TLBI Domains

##### D8.17.1 TLBI Domains

<div class="documents-inline-definition-list">

I <sub>JPXQR</sub>  
<div id="jpxqr">

For TLBI operations, the Observers are those that participate in broadcast TLB maintenance including PEs as well as non-PE agents such as the SMMU.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XKYRB</sub>  
<div id="xkyrb">

A system has an <span class="small">IMPLEMENTATION DEFINED</span> number of TLBI Domains.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FFKRN</sub>  
<div id="ffkrn">

The association of Observers with TLBI Domains is an <span class="small">IMPLEMENTATION DEFINED</span> property of the system, subject to the following constraints:

- Every Observer in the same Inner Shareable domain as the PE is a member of TLBI Domain 0.

- Every Observer in an Outer Shareable domain is a member of at least one TLBI Domain.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HLPLZ</sub>  
<div id="hlplz">

A TLBI Domain can contain zero Observers.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PTZFY</sub>  
<div id="ptzfy">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_tlbid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_tlbid">FEAT_TLBID</a> is implemented, a TLB maintenance instruction executed by a PE causes a TLB maintenance operation to occur on each Observer within the Shareability domain specified by the instruction. If the Shareability domain is Inner Shareable or Outer Shareable, the set of Observers is reduced to Observers that are also within the TLBI Domain specified by the instruction and System register configuration.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CBPWS</sub>  
<div id="cbpws">

For a `TLBI *IS*` or `TLBI *OS*` instruction executed at EL3, the TLBID field is treated as zero, and the TLBI is broadcast to all Observers in the corresponding Shareability domain.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LBYBZ</sub>  
<div id="lbybz">

For a `TLBI *IS*` or `TLBI *OS*` instruction executed at EL2, the TLBID field determines which TLBI Domain the resulting TLBI operation is broadcast to.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WYFFY</sub>  
<div id="wyffy">

For a `TLBI *IS*` instruction executed at EL1, if the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.VTLBIDEn is 0, the TLBID field determines which TLBI Domain the resulting TLBI operation is broadcast to.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LKYYV</sub>  
<div id="lkyyv">

For a `TLBI *IS*` instruction executed at EL1, if the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.VTLBIDEn is 1, the TLBID field is transformed by the configured values in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-231-VTLBID-n--EL2--Virtual-TLBI-Domain-Registers--n---0---3?lang=en#reg_aarch64_vtlbidn_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-231-VTLBID-n--EL2--Virtual-TLBI-Domain-Registers--n---0---3?lang=en#reg_aarch64_vtlbidn_el2">VTLBID&lt;n&gt;_EL2</a> registers according to the following algorithm:

1.  An unsigned integer *d* is determined as follows:

    - If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1">TLBIDIDR_EL1</a>.NVIS is 0, the TLBID field is ignored, and *d* is 0.

    - Otherwise, *d* is the unsigned integer represented by bits \[*v*:0\] of the TLBID field, where *v* is (<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1">TLBIDIDR_EL1</a>.NVIS - 1).

2.  The value of *s* is determined as follows:

    - If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1">TLBIDIDR_EL1</a>.NIS is less than or equal to 8, *s* is 8.

    - If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1">TLBIDIDR_EL1</a>.NIS is greater than 8, *s* is 4.

3.  The indices *n* and *m* are determined as follows:

    - *n* is *d* / *s*.

    - *m* is *d* % *s*.

4.  The physical target domain *t* is the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-231-VTLBID-n--EL2--Virtual-TLBI-Domain-Registers--n---0---3?lang=en#reg_aarch64_vtlbidn_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-231-VTLBID-n--EL2--Virtual-TLBI-Domain-Registers--n---0---3?lang=en#reg_aarch64_vtlbidn_el2">VTLBID&lt;n&gt;_EL2</a>.TD\<m\>.

5.  The TLBI operation is broadcast to TLBI Domain *t*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QZCCD</sub>  
<div id="qzccd">

For a `TLBI *OS*` instruction executed at EL1, if the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.VTLBIDOSEn is 0, the TLBID field determines which TLBI Domain the resulting TLBI operation is broadcast to.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VRHXS</sub>  
<div id="vrhxs">

For a `TLBI *OS*` instruction executed at EL1, if the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.VTLBIDOSEn is 1, the TLBID field is transformed by the configured values in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-232-VTLBIDOS-n--EL2--Virtual-TLBI-Domain-Outer-Shareable-Registers--n---0---3?lang=en#reg_aarch64_vtlbidosn_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-232-VTLBIDOS-n--EL2--Virtual-TLBI-Domain-Outer-Shareable-Registers--n---0---3?lang=en#reg_aarch64_vtlbidosn_el2">VTLBIDOS&lt;n&gt;_EL2</a> registers according to the following algorithm:

1.  An unsigned integer *d* is determined as follows:

    - If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1">TLBIDIDR_EL1</a>.NVOS is 0, the TLBID field is ignored, and *d* is 0.

    - Otherwise, *d* is the unsigned integer represented by bits \[*v*:0\] of the TLBID field, where *v* is (<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1">TLBIDIDR_EL1</a>.NVOS - 1).

2.  The value of *s* is determined as follows:

    - If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1">TLBIDIDR_EL1</a>.NOS is less than or equal to 8, *s* is 8.

    - If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1">TLBIDIDR_EL1</a>.NOS is greater than 8, *s* is 4.

3.  The indices *n* and *m* are determined as follows:

    - *n* is *d* / *s*.

    - *m* is *d* % *s*.

4.  The physical target domain *t* is the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-232-VTLBIDOS-n--EL2--Virtual-TLBI-Domain-Outer-Shareable-Registers--n---0---3?lang=en#reg_aarch64_vtlbidosn_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-232-VTLBIDOS-n--EL2--Virtual-TLBI-Domain-Outer-Shareable-Registers--n---0---3?lang=en#reg_aarch64_vtlbidosn_el2">VTLBIDOS&lt;n&gt;_EL2</a>.TD\<m\>.

5.  The TLBI operation is broadcast to TLBI Domain *t*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WRQXS</sub>  
<div id="wrqxs">

For a `TLBI` instruction without an `IS` or `OS` qualifier executed at EL1, if the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.FB is 1 and the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.FNB is 0, then the TLBI domain is determined in the same way as it would be for a `TLBI *IS*` instruction with a TLBID value of zero.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KZRYV</sub>  
<div id="kzryv">

For a `TLBI` instruction with an `IS` qualifier executed at EL1, if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.FB is 1 and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.FNB is 1, then the value of TLBID is ignored.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DYKCM</sub>  
<div id="dykcm">

If the Effective value of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr2_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr2_elx">SCTLR2_ELx</a>.TLBOSNIS is 0, and a `TLBI *OS*` instruction is executed with a TLBID value greater than the supported value described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-208-TLBIDIDR-EL1--TLBI-Domains-Identification-Register--EL1-?lang=en#reg_aarch64_tlbididr_el1">TLBIDIDR_EL1</a>.NIS, then no TLBs in the Inner Shareable domain are guaranteed to be affected by the TLBI operation.

</div>

</div>
