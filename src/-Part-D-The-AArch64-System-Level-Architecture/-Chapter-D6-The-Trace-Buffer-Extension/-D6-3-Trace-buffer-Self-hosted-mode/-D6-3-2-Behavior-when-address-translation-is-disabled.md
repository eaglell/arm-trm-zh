##### ​D6.3.2 Behavior when address translation is
disabled

##### D6.3.2 Behavior when address translation is disabled

<div class="documents-inline-definition-list">

R <sub>PBZRZ</sub>  
<div id="pbzrz">

If the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1">TRBLIMITR_EL1</a>.nVM is 1, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-1-About-the-Trace-Buffer-Extension/-D6-1-1-The-trace-buffer-pointers?lang=en#chdhagiii9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-1-About-the-Trace-Buffer-Extension/-D6-1-1-The-trace-buffer-pointers?lang=en#chdhagiii9"><em>Base pointer</em></a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-1-About-the-Trace-Buffer-Extension/-D6-1-1-The-trace-buffer-pointers?lang=en#chdfdibgj3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-1-About-the-Trace-Buffer-Extension/-D6-1-1-The-trace-buffer-pointers?lang=en#chdfdibgj3"><em>Limit pointer</em></a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-1-About-the-Trace-Buffer-Extension/-D6-1-1-The-trace-buffer-pointers?lang=en#chdciahcf5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-1-About-the-Trace-Buffer-Extension/-D6-1-1-The-trace-buffer-pointers?lang=en#chdciahcf5"><em>current write pointer</em></a> are:

- Physical addresses in the owning Security state if the owning translation regime has no stage 2 translation.

- Intermediate physical addresses (IPAs) in the owning Security state if the owning translation regime has stage 2 translations.

These addresses are output directly by stage 1 without any address translation. Stage 1 translation is disabled for writes to the trace buffer made by the Trace Buffer Unit.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FJKLW</sub>  
<div id="fjklw">

If the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1">TRBLIMITR_EL1</a>.nVM is 1, then unless overridden by stage 2 controls, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-4-TRBMAR-EL1--Trace-Buffer-Memory-Attribute-Register?lang=en#reg_aarch64_trbmar_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-4-TRBMAR-EL1--Trace-Buffer-Memory-Attribute-Register?lang=en#reg_aarch64_trbmar_el1">TRBMAR_EL1</a> defines the memory type, and, as applicable, Cacheability, Shareability, and Device type attributes, for the stage 1 output addresses.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GLNHS</sub>  
<div id="glnhs">

If the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1">TRBLIMITR_EL1</a>.nVM is 1, the values of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.{C, M} for the owning translation regime are ignored for the purposes of determining the trace buffer Cacheability attributes.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>ZMPXW</sub>  
<div id="zmpxw">

If the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1">TRBLIMITR_EL1</a>.nVM is 1 it is possible to generate mismatched attributes for a location from within the same stage 1 translation regime, using <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-4-TRBMAR-EL1--Trace-Buffer-Memory-Attribute-Register?lang=en#reg_aarch64_trbmar_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-4-TRBMAR-EL1--Trace-Buffer-Memory-Attribute-Register?lang=en#reg_aarch64_trbmar_el1">TRBMAR_EL1</a>.

Software must be aware of the consequences of and permitted behaviors when accessing a memory location with mismatched attributes. For more information, including a full definition of *mismatched attributes* and the permitted behaviors, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-11-Mismatched-memory-attributes?lang=en#chdghffd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-11-Mismatched-memory-attributes?lang=en#chdghffd">Mismatched memory attributes</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MXRFD</sub>  
<div id="mxrfd">

If the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1">TRBLIMITR_EL1</a>.nVM is 1, `OAMax` is greater than or equal to `AArch64_PAMax``()`, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-6-TRBPTR-EL1--Trace-Buffer-Write-Pointer-Register?lang=en#reg_aarch64_trbptr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-6-TRBPTR-EL1--Trace-Buffer-Write-Pointer-Register?lang=en#reg_aarch64_trbptr_el1">TRBPTR_EL1</a>\[`OAMax`:`AArch64_PAMax``()`\] is nonzero, then a stage 1 Address Size fault is generated when the Trace Buffer Unit attempts to write to memory, where:

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_d128" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_d128">FEAT_D128</a> is implemented, then `OAMax` is 56.

- Otherwise, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lpa">FEAT_LPA</a> is implemented or <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_lpa2">FEAT_LPA2</a> is implemented, then `OAMax` is 52.

- Otherwise, `OAMax` is 48.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BRRRK</sub>  
<div id="brrrk">

If the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-3-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_aarch64_trblimitr_el1">TRBLIMITR_EL1</a>.nVM is 1 and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-6-TRBPTR-EL1--Trace-Buffer-Write-Pointer-Register?lang=en#reg_aarch64_trbptr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-6-TRBPTR-EL1--Trace-Buffer-Write-Pointer-Register?lang=en#reg_aarch64_trbptr_el1">TRBPTR_EL1</a>\[63:(`OAMax`+1)\] is nonzero when the Trace Buffer Unit attempts to write to the trace buffer, then one of the following occurs, and it is <span class="small">CONSTRAINED UNPREDICTABLE</span> which:

- A stage 1 Address Size fault is generated.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-6-TRBPTR-EL1--Trace-Buffer-Write-Pointer-Register?lang=en#reg_aarch64_trbptr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-6-TRBPTR-EL1--Trace-Buffer-Write-Pointer-Register?lang=en#reg_aarch64_trbptr_el1">TRBPTR_EL1</a>\[63:(`OAMax`+1)\] are ignored and treated as zero.

The value of `OAMax` is as defined by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-3-Trace-buffer-Self-hosted-mode/-D6-3-2-Behavior-when-address-translation-is-disabled?lang=en#mxrfd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-3-Trace-buffer-Self-hosted-mode/-D6-3-2-Behavior-when-address-translation-is-disabled?lang=en#mxrfd">R<sub>MXRFD</sub></a>.

</div>

</div>
