##### ​D17.9.1
UNPREDICTABLE behavior

##### D17.9.1 <span class="small">UNPREDICTABLE</span> behavior

<div class="documents-inline-definition-list">

R <sub>PVRNK</sub>  
<div id="pvrnk">

In the absence of correct Context synchronization events, it is <span class="small">UNPREDICTABLE</span> whether an indirect read of a System register made by a profiling operation will return the old or the new values.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SXWCP</sub>  
<div id="sxwcp">

If the indirect reads mean that <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-61-ProfilingBufferEnabled?lang=en#asl_func_profilingbufferenabled_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-61-ProfilingBufferEnabled?lang=en#asl_func_profilingbufferenabled_0"><code>ProfilingBufferEnabled</code></a>`()` returns FALSE when a sample record or records are about to be written to memory, then it is further <span class="small">CONSTRAINED UNPREDICTABLE</span> which of the following occurs for each byte of the sample record or records:

- The byte is written to memory.

- The byte is silently discarded and not written to memory.

- The byte is discarded and not written to memory, and an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-8-Profiling-Buffer-management/-D17-8-5-Access-not-allowed?lang=en#cacgebgeg0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-8-Profiling-Buffer-management/-D17-8-5-Access-not-allowed?lang=en#cacgebgeg0">Access Not Allowed</a> Profiling Buffer management event is generated.

Because different behaviors can occur for different bytes, the sample records can be corrupt.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VCYWL</sub>  
<div id="vcywl">

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.{NSE, NS} does not match the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-7-The-Profiling-Buffer/-D17-7-5-The-owning-translation-regime?lang=en#spe_owning_ss" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-7-The-Profiling-Buffer/-D17-7-5-The-owning-translation-regime?lang=en#spe_owning_ss">owning Security state</a>, then it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the sample record or records:

- Are written to memory using an address formed using the identity of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-7-The-Profiling-Buffer/-D17-7-5-The-owning-translation-regime?lang=en#spe_owning_tr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-7-The-Profiling-Buffer/-D17-7-5-The-owning-translation-regime?lang=en#spe_owning_tr">owning translation regime</a>.

- Are written to memory using an address formed using the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a>s of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.{NSE, NS}.

- Are silently discarded and not written to memory.

- Are discarded and not written to memory, and an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-8-Profiling-Buffer-management/-D17-8-5-Access-not-allowed?lang=en#cacgebgeg0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-8-Profiling-Buffer-management/-D17-8-5-Access-not-allowed?lang=en#cacgebgeg0">Access Not Allowed</a> Profiling Buffer management event is generated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QJWVQ</sub>  
<div id="qjwvq">

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3">MDCR_EL3</a>.{NSPB, NSPBE} selects a reserved value, then it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the sample record or records:

- Are written to memory using an address formed using any implemented Security state.

- Are silently discarded and not written to memory.

- Are discarded and not written to memory, and an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-8-Profiling-Buffer-management/-D17-8-5-Access-not-allowed?lang=en#cacgebgeg0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-8-Profiling-Buffer-management/-D17-8-5-Access-not-allowed?lang=en#cacgebgeg0">Access Not Allowed</a> Profiling Buffer management event is generated.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PDDCL</sub>  
<div id="pddcl">

Software must execute a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-321-PSB?lang=en#isa_psb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-321-PSB?lang=en#isa_psb"><code>PSB</code></a> instruction to force any sample records to be written to the Profiling Buffer before changing context.

</div>

</div>
