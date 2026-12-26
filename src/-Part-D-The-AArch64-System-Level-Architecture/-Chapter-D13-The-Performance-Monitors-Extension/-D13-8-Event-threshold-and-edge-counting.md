#### ​D13.8 Event threshold and edge
counting

#### D13.8 Event threshold and edge counting

<div class="documents-inline-definition-list">

I <sub>CJGPM</sub>  
<div id="cjgpm">

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_th" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_th">FEAT_PMUv3_TH</a> is implemented, software can program an event counter to only count when the event described by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a> meets a threshold condition. The supported threshold conditions are:

- Less-than.

- Greater-than-or-equal-to.

- Not-equals.

- Equal-to.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NJMGF</sub>  
<div id="njmgf">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3_edge" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3_edge">FEAT_PMUv3_EDGE</a> is an optional extension to <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_th" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_th">FEAT_PMUv3_TH</a> that adds edge-detection logic to support counting threshold crossing events.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VBVHX</sub>  
<div id="vbvhx">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2">FEAT_PMUv3_TH2</a> is an optional extension to <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_th" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_th">FEAT_PMUv3_TH</a> and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3_edge" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3_edge">FEAT_PMUv3_EDGE</a> that adds additional controls for event counter linking.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HVGCV</sub>  
<div id="hvgcv">

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_th" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_th">FEAT_PMUv3_TH</a> is implemented:

- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TC is not `0b000` or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TH is nonzero, then <span id="mdterm_pmu_th_counting">threshold counting</span> for event counter \<n\> is <span id="mdterm_pmu_th_enabled">enabled</span>.

- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TC is `0b000` and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TH is zero, then threshold counting for event counter \<n\> is <span id="mdterm_pmu_th_disabled">disabled</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QVYDV</sub>  
<div id="qvydv">

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_th" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_th">FEAT_PMUv3_TH</a> is not implemented, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective values</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.{TC, TH} are {`0b000`, 0}.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GWTCZ</sub>  
<div id="gwtcz">

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3_edge" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3_edge">FEAT_PMUv3_EDGE</a> is implemented:

- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TE is 1, <span id="mdterm_pmu_edge_counting">edge counting</span> for event counter \<n\> is <span id="mdterm_pmu_edge_enabled">enabled</span>.

- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TE is 0, edge counting for event counter \<n\> is <span id="mdterm_pmu_edge_disabled">disabled</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SGLNM</sub>  
<div id="sglnm">

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3_edge" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3_edge">FEAT_PMUv3_EDGE</a> is not implemented, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TE is 0.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HXHZC</sub>  
<div id="hxhzc">

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2">FEAT_PMUv3_TH2</a> is implemented, for each odd-numbered event counter \<n\>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TLC controls linking event counter \<n\> to event counter \<n-1\>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MRPVL</sub>  
<div id="mrpvl">

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2">FEAT_PMUv3_TH2</a> is not implemented or \<n\> is even, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TLC is zero.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JJRJQ</sub>  
<div id="jjrjq">

The values *V*<sub>*B*</sub>\[*n*\], *C*<sub>*T*</sub>\[*n*\], *V*<sub>*T*</sub>\[*n*\], *C*<sub>*P*</sub>\[*n*\], *C*<sub>*E*</sub>\[*n*\], *V*<sub>*E*</sub>\[*n*\], and *V*\[*n*\] for an event counter \<n\> are defined as follows:

- *V*<sub>*B*</sub>\[*n*\] is the (base) value the counter increments by when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_th_counting" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_th_counting">threshold counting</a> is <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_th_disabled" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_th_disabled">disabled</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_edge_counting" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_edge_counting">edge counting</a> is <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_edge_disabled" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_edge_disabled">disabled</a> for the event counter \<n\>.

- *C*<sub>*T*</sub>\[*n*\] is the result of evaluating the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_th_condition" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_th_condition">threshold condition</a>. *C*<sub>*T*</sub>\[*n*\] is always one (TRUE) or zero (FALSE).

- *V*<sub>*T*</sub>\[*n*\] is the value that results from applying the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_th_condition" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_th_condition">threshold condition</a>:

  - When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2">FEAT_PMUv3_TH2</a> is not implemented or *n* is even, *V*<sub>*T*</sub>\[*n*\] is one of *V*<sub>*B*</sub>\[*n*\], one, or zero.

  - When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2">FEAT_PMUv3_TH2</a> is implemented and *n* is odd, *V*<sub>*T*</sub>\[*n*\] is one of *V*\[*n* − 1\], *V*<sub>*B*</sub>\[*n*\], one, or zero.

- *C*<sub>*P*</sub>\[*n*\] is the value *C*<sub>*T*</sub>\[*n*\] took on the previous cycle if counting the event was allowed on the previous cycle, and zero otherwise. *C*<sub>*P*</sub>\[*n*\] is always one (TRUE) or zero (FALSE).

- *C*<sub>*E*</sub>\[*n*\] is the result of evaluating the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_edge_condition" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_edge_condition">edge condition</a>. *C*<sub>*E*</sub>\[*n*\] is always one (TRUE) or zero (FALSE).

- *V*<sub>*E*</sub>\[*n*\] is the value that results from applying the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_edge_condition" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_edge_condition">edge condition</a>:

  - When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2">FEAT_PMUv3_TH2</a> is not implemented or *n* is even, *V*<sub>*E*</sub>\[*n*\] is always *C*<sub>*E*</sub>\[*n*\], that is, one (TRUE) or zero (FALSE).

  - When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2">FEAT_PMUv3_TH2</a> is implemented and *n* is odd, *V*<sub>*E*</sub>\[*n*\] is one of *V*\[*n* − 1\], one, or zero.

- *V*\[*n*\] is the value that results from applying both the threshold and edge conditions. *V*\[*n*\] is one of *V*<sub>*E*</sub>\[*n*\], *V*<sub>*T*</sub>\[*n*\], or *V*<sub>*B*</sub>\[*n*\], depending on the configuration of counter \<n\>.

If an event counter \<m\> is disabled, then *V*<sub>*B*</sub>\[*m*\], *C*<sub>*T*</sub>\[*m*\], *V*<sub>*T*</sub>\[*m*\], and *V*\[*m*\] are all zero.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LQXJZ</sub>  
<div id="lqxjz">

For even-numbered event counters, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TLC is <span class="small">RES0</span>. For odd-numbered event counters, the following combinations of values are reserved:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TLC\[1:0\] is `0b11`.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.{TC\[0\], TE, TLC\[1:0\]} is {1, 0, `0b10`}.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.{TE, TLC\[1:0\]} is {1, `0b01`}.

For all event counters, the following combination is reserved:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.{TC\[1:0\], TE} is {`0b00`, 1}.

The effect of setting <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.{TC, TE, TLC} to reserved values is <span class="small">CONSTRAINED UNPREDICTABLE</span>. See <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-19-Reserved-values-in-System-and-memory-mapped-registers-and-translation-table-entries?lang=en#cegfjdfd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-19-Reserved-values-in-System-and-memory-mapped-registers-and-translation-table-entries?lang=en#cegfjdfd">Reserved values in System and memory-mapped registers and translation table entries</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WXVGN</sub>  
<div id="wxvgn">

The <span id="mdterm_pmu_th_condition">threshold condition</span> for event counter \<n\>, denoted by the value *C*<sub>*T*</sub>\[*n*\], is controlled by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.{TC, TH}.

*C*<sub>*T*</sub>\[*n*\] is defined as follows, where **TC** and **TH** are the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective values</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.{TC, TH} respectively:

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a96b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a96b" />

</div>

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HNHNC</sub>  
<div id="hnhnc">

> <span class="documents-figcap"> Example D13-4 Incrementing event counter *n* by *V*<sub>*B*</sub>\[*n*\] when *V*<sub>*B*</sub>\[*n*\] meets the threshold condition </span>
>
> <div>
>
> </div>
>
> When all of the following are true, the event counter *n* will increment by four:
>
> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TC is `0b010`, equals, meaning threshold counting for event counter *n* is enabled.
>
> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TH is 4.
>
> - <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#cihhcaec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#cihhcaec">PMEVTYPER&lt;n&gt;</a>.evtCount is `0x003F`, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x003F--STALL-SLOT--No-operation-sent-for-execution-on-a-Slot?lang=en#event_stall_slot" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x003F--STALL-SLOT--No-operation-sent-for-execution-on-a-Slot?lang=en#event_stall_slot">STALL_SLOT</a>.
>
> - There are exactly four operation <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacjfaad" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacjfaad">Slot</a>s not occupied by an operation <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-4-Attributability?lang=en#babiidig" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-4-Attributability?lang=en#babiidig">Attributable</a> to the PE on the cycle.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NXPYM</sub>  
<div id="nxpym">

The <span id="mdterm_pmu_edge_condition">edge condition</span> for event counter \<n\>, denoted by the value *C*<sub>*E*</sub>\[*n*\], is controlled by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TC\[0\].

*C*<sub>*E*</sub>\[*n*\] is defined as follows, where **TC** is the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TC:

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a325?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a325" />

</div>

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XFGYS</sub>  
<div id="xfgys">

When \<n\> is odd, the result of applying the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_th_condition" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_th_condition">threshold condition</a> for event counter \<n\>, denoted by the value *V*<sub>*T*</sub>\[*n*\], is controlled by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.{TC, TLC}.

*V*<sub>*T*</sub>\[*n*\] for an odd counter \<n\> is defined as follows, where **TC** and **TLC** are the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective values</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.{TC, TLC} respectively:

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab80?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab80" />

</div>

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FLGYG</sub>  
<div id="flgyg">

When \<n\> is odd, the result of applying the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_edge_condition" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_edge_condition">edge condition</a> for event counter \<n\>, denoted by the value *V*<sub>*E*</sub>\[*n*\], is controlled by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TLC.

*V*<sub>*E*</sub>\[*n*\] for an odd counter \<n\> is defined as follows, where **TLC** is the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TLC:

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a68d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a68d" />

</div>

</div>

> #### Note
>
> The input *V*\[*n* − 1\] from event counter \<n-1\> to the functions for event counter \<n\> in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#xfgys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#xfgys">R<sub>XFGYS</sub></a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#flgyg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#flgyg">R<sub>FLGYG</sub></a> is the *result* of applying the threshold and edge conditions to event counter \<n-1\> defined by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#hbwbb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#hbwbb">R<sub>HBWBB</sub></a>, and *not* the base value for event counter \<n-1\>, *V*<sub>*B*</sub>\[*n* − 1\].

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YKFCB</sub>  
<div id="ykfcb">

When \<n\> is even, the result of applying the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_th_condition" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_th_condition">threshold condition</a> for event counter \<n\>, denoted by value *V*<sub>*T*</sub>\[*n*\], is controlled by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TC.

*V*<sub>*T*</sub>\[*n*\] for an even counter \<n\> is defined as follows, where **TC** is the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TC:

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c30?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c30" />

</div>

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BGDTJ</sub>  
<div id="bgdtj">

When \<n\> is even, the result of applying the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_edge_condition" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_edge_condition">edge condition</a> for event counter \<n\>, denoted by the value *V*<sub>*E*</sub>\[*n*\], is as defined as follows:

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed899f5?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed899f5" />

</div>

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HZBBG</sub>  
<div id="hzbbg">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#ykfcb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#ykfcb">R<sub>YKFCB</sub></a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#bgdtj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#bgdtj">R<sub>BGDTJ</sub></a> are subsets of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#xfgys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#xfgys">R<sub>XFGYS</sub></a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#flgyg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#flgyg">R<sub>FLGYG</sub></a>, respectively, that apply when the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TLC is zero, and therefore also apply when <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2">FEAT_PMUv3_TH2</a> is not implemented, regardless of whether \<n\> is even or odd.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HBWBB</sub>  
<div id="hbwbb">

The value of *V*\[*n*\] for event counter \<n\> is defined as follows, where **TC**, **TH**, and **TE** are the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective values</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.{TC, TH, TE} respectively:

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bda?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bda" />

</div>

</div>

The pseudocode function <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-123-PMUCountValue?lang=en#asl_func_pmucountvalue_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-123-PMUCountValue?lang=en#asl_func_pmucountvalue_3"><code>PMUCountValue</code></a>`()` in <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode?lang=en#chap_pseudocode" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode?lang=en#chap_pseudocode">A-profile Architecture Pseudocode</a> describes this.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GNYJH</sub>  
<div id="gnyjh">

> <span class="documents-figcap"> Example D13-5 Using edge counting without threshold counting </span>
>
> <div>
>
> </div>
>
> To use edge counting without threshold counting, for example for a single-bit event (that is, <span id="babbbbigd1">*V*<sub>B</sub>\[n\]</span> is either 0 or 1):
>
> - Set <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TH to 0.
>
> - Set <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TE to 1.
>
> - Set <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.TC to:
>
>   - `0b001` for a leading edge (zero to nonzero) count.
>
>   - `0b011` for a falling edge (nonzero to zero) count.
>
>   - `0b010` to count both edges.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XWZRM</sub>  
<div id="xwzrm">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#xfgys" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#xfgys">R<sub>XFGYS</sub></a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#flgyg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#flgyg">R<sub>FLGYG</sub></a> describe the following permitted combinations for an event counter \<n\> when <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2">FEAT_PMUv3_TH2</a> is implemented and \<n\> is odd:

<div>

|       | TLC    | TC\[0\] | If *C*<sub>*T*</sub>\[*n*\] is TRUE, count by | If *C*<sub>*T*</sub>\[*n*\] is FALSE, count by |
|-------|--------|---------|-----------------------------------------------|------------------------------------------------|
| \(A\) | `0b00` | 0       | *V*<sub>*B*</sub>\[*n*\]                      | 0                                              |
| \(B\) | `0b00` | 1       | 1                                             | 0                                              |
| \(C\) | `0b01` | 0       | *V*<sub>*B*</sub>\[*n*\]                      | *V*\[*n* − 1\]                                 |
| \(D\) | `0b01` | 1       | 1                                             | *V*\[*n* − 1\]                                 |
| \(E\) | `0b10` | 0       | *V*\[*n* − 1\]                                | 0                                              |

Table D13-3 Count value when PMEVTYPER\<n\>\_EL0.TE is 0, FEAT_PMUv3_TH2 is implemented, and \<n\> is odd

</div>

<div>

|       | TLC    | TC\[0\] | If *C*<sub>*E*</sub>\[*n*\] is TRUE, count by | If *C*<sub>*E*</sub>\[*n*\] is FALSE, count by |
|-------|--------|---------|-----------------------------------------------|------------------------------------------------|
| \(F\) | `0b00` | 1       | 1                                             | 0                                              |
| \(G\) | `0b10` | 1       | *V*\[*n* − 1\]                                | 0                                              |

Table D13-4 Count value when PMEVTYPER\<n\>\_EL0.TE is 1, FEAT_PMUv3_TH2 is implemented, and \<n\> is odd

</div>

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#ykfcb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#ykfcb">R<sub>YKFCB</sub></a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#bgdtj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#bgdtj">R<sub>BGDTJ</sub></a> describe the following permitted combinations for an event counter \<n\> when <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2">FEAT_PMUv3_TH2</a> is not implemented or \<n\> is even:

<div>

|       | TC\[0\] | If *C*<sub>*T*</sub>\[*n*\] is TRUE, count by | If *C*<sub>*T*</sub>\[*n*\] is FALSE, count by |
|-------|---------|-----------------------------------------------|------------------------------------------------|
| \(A\) | 0       | *V*<sub>*B*</sub>\[*n*\]                      | 0                                              |
| \(B\) | 1       | 1                                             | 0                                              |

Table D13-5 Count value when PMEVTYPER\<n\>\_EL0.TE is 0, and FEAT_PMUv3_TH2 is not implemented or \<n\> is even

</div>

<div>

|       | TC\[0\] | If *C*<sub>*E*</sub>\[*n*\] is TRUE, count by | If *C*<sub>*E*</sub>\[*n*\] is FALSE, count by |
|-------|---------|-----------------------------------------------|------------------------------------------------|
| \(F\) | 1       | 1                                             | 0                                              |

Table D13-6 Count value when PMEVTYPER\<n\>\_EL0.TE is 1, and FEAT_PMUv3_TH2 is not implemented or \<n\> is even

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GBTTP</sub>  
<div id="gbttp">

> <span class="documents-figcap"> Example D13-6 Using linking to count the logical combination of the inputs to two other counters </span>
>
> <div>
>
> </div>
>
> <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pmuv3_th2">FEAT_PMUv3_TH2</a> allows the following linking functions to be defined, when using a threshold value of zero:
>
> <div>
>
> |       | **Function**                                                  | **Equivalent function**                  | **Use** |
> |-------|---------------------------------------------------------------|------------------------------------------|---------|
> | (1a)  | *V*<sub>*B*</sub>\[*n*\] AND *V*<sub>*B*</sub>\[*n* − 1\]     | `if V_B[n] == 0 then V[n-1] or 0`        | \(E\)   |
> | (1b)  | *V*<sub>*B*</sub>\[*n*\] AND *V*<sub>*B*</sub>\[*n* − 1\]     | `if V_B[n] == 0 then V_B[n] else V[n-1]` | \(C\)   |
> | \(2\) | *V*<sub>*B*</sub>\[*n*\] OR *V*<sub>*B*</sub>\[*n* − 1\]      | `if V_B[n] != 0 then 1 else V[n-1]`      | \(D\)   |
> | \(3\) | *V*<sub>*B*</sub>\[*n*\] OR *V*<sub>*B*</sub>\[*n* − 1\]      | `if V_B[n] != 0 then V_B[n] else V[n-1]` | \(C\)   |
> | \(4\) | NOT *V*<sub>*B*</sub>\[*n*\] AND *V*<sub>*B*</sub>\[*n* − 1\] | `if V_B[n] == 0 then V[n-1] else 0`      | \(E\)   |
> | \(5\) | NOT *V*<sub>*B*</sub>\[*n*\] OR *V*<sub>*B*</sub>\[*n* − 1\]  | `if V_B[n] == 0 then 1 else V[n-1]`      | \(D\)   |
>
> </div>
>
> How event counter \<n-1\> is configured also affects the output, as the results for (C), (D), and (E) depend on *V*\[*n* − 1\], and not *V*<sub>*B*</sub>\[*n* − 1\]. For example:
>
> - In examples (2) and (5), event counter \<n-1\> might need to be configured such that its threshold mechanism delivers *V*\[*n* − 1\] as zero or one. That is, using configuration (B).
>
> - Event counter \<n-1\> might be configured so that *V*\[*n* − 1\] is zero when *V*<sub>*B*</sub>\[*n* − 1\] is nonzero, and one otherwise.
>
> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_th_counting" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_th_counting">Threshold counting</a> might be disabled on event counter \<n-1\> meaning the counter counts the base value for event counter \<n-1\> is counted when the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_th_condition" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_th_condition">threshold condition</a> on event counter \<n\> is not met.
>
> Other threshold values can be used to define richer functions. For example, increment the counter by *V*<sub>*B*</sub>\[*n* − 1\] only if *V*<sub>*B*</sub>\[*n*\] ≥ *X*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MRLWN</sub>  
<div id="mrlwn">

Two PMU events are <span id="mdterm_pmu_coincident">coincident</span> if they are synchronous in the implementation, meaning they are counted at the same time. It is <span class="small">IMPLEMENTATION DEFINED</span> which events are <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_coincident" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_coincident">coincident</a>.

> #### Note
>
> An implementation typically includes a pipeline for executing instructions. An instruction might generate events at any stage in the pipeline. Unless the implementation explicitly synchronizes these events, which is unlikely in the general case due to the implementation cost, these events would not be <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_coincident" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_coincident">coincident</a> despite being generated by the same instruction.
>
> Two events generated by different instructions might be <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_coincident" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_coincident">coincident</a> due to instruction-level parallelism.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YTVPB</sub>  
<div id="ytvpb">

Linked PMU event counters can only be meaningfully used with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_coincident" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-8-Event-threshold-and-edge-counting?lang=en#mdterm_pmu_coincident">coincident</a> events.

</div>

</div>
