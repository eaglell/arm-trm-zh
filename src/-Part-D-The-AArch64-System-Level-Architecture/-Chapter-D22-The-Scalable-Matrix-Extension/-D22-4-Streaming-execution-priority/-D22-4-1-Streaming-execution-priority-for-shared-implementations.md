##### ​D22.4.1 Streaming execution priority for
shared implementations

##### D22.4.1 Streaming execution priority for shared implementations

<div class="documents-inline-definition-list">

I <sub>YYRZQ</sub>  
<div id="yyrzq">

Execution of certain instructions by a PE in *Streaming SVE mode* might experience a performance dependency on other PEs in the system that are also executing instructions in *Streaming SVE mode*. For example, this might occur when an SMCU is shared between PEs.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WPQVV</sub>  
<div id="wpqvv">

The architecture provides a mechanism to control the streaming execution priority of a PE, in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a>. The streaming execution priority of a PE is relative to the streaming execution priority of other PEs, when a performance dependency exists between PEs executing in *Streaming SVE mode*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KTYTD</sub>  
<div id="ktytd">

An implementation that does not share SMCUs or has no performance dependency between PEs might not need to limit or prioritize execution of one PE relative to another.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HQXBH</sub>  
<div id="hqxbh">

The streaming execution priority mechanism is optional.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>DGRTS</sub>  
<div id="dgrts">

All PEs that share a given SMCU form a *Priority domain*.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>YQFWM</sub>  
<div id="yqfwm">

Different *Priority domains* represent unrelated SMCUs.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WPVQK</sub>  
<div id="wpvqk">

All PEs in a *Priority domain* have the same value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-192-SMIDR-EL1--Streaming-Mode-Identification-Register?lang=en#reg_aarch64_smidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-192-SMIDR-EL1--Streaming-Mode-Identification-Register?lang=en#reg_aarch64_smidr_el1">SMIDR_EL1</a>.Affinity and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-192-SMIDR-EL1--Streaming-Mode-Identification-Register?lang=en#reg_aarch64_smidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-192-SMIDR-EL1--Streaming-Mode-Identification-Register?lang=en#reg_aarch64_smidr_el1">SMIDR_EL1</a>.Affinity2.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CVLSF</sub>  
<div id="cvlsf">

PEs in different *Priority domains* have different values of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-192-SMIDR-EL1--Streaming-Mode-Identification-Register?lang=en#reg_aarch64_smidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-192-SMIDR-EL1--Streaming-Mode-Identification-Register?lang=en#reg_aarch64_smidr_el1">SMIDR_EL1</a>.Affinity or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-192-SMIDR-EL1--Streaming-Mode-Identification-Register?lang=en#reg_aarch64_smidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-192-SMIDR-EL1--Streaming-Mode-Identification-Register?lang=en#reg_aarch64_smidr_el1">SMIDR_EL1</a>.Affinity2.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GGDRC</sub>  
<div id="ggdrc">

The streaming execution priority in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a> affects execution of a PE relative to all other PEs in the same *Priority domain.*

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SBCRG</sub>  
<div id="sbcrg">

All SMCUs in the system have a consistent interpretation of the streaming execution priority values.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RQXFC</sub>  
<div id="rqxfc">

The streaming execution priority mechanism affects the execution of instructions by a shared SMCU when the PE is in *Streaming SVE mode* and does not directly control the execution of other types of instruction.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BLMYK</sub>  
<div id="blmyk">

If system software does not support differentiation of streaming execution priority of threads, it is safe to use a value of 0 for all threads.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YBQNW</sub>  
<div id="ybqnw">

The architecture considers *Priority domain* to be non-overlapping sets, meaning that in a shared-SMCU system, a PE is associated with at most one SMCU.

</div>

</div>

###### D22.4.1.1 Streaming execution context management

<div class="documents-inline-definition-list">

I <sub>PRNMJ</sub>  
<div id="prnmj">

Arm expects that the SVE and SME instructions used by save, restore, and clear routines for the *Streaming SVE mode* SVE registers, the ZA storage, and the ZT0 register when <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> is implemented, are limited to using the following SME and SVE instructions:

- SME <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-157-LDR--array-vector-?lang=en#isa_ldr_za_ri" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-157-LDR--array-vector-?lang=en#isa_ldr_za_ri"><code>LDR (array vector)</code></a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-270-STR--array-vector-?lang=en#isa_str_za_ri" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-270-STR--array-vector-?lang=en#isa_str_za_ri"><code>STR (array vector)</code></a> instructions.

- SME2 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-158-LDR--table-?lang=en#isa_ldr_zt_br" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-158-LDR--table-?lang=en#isa_ldr_zt_br"><code>LDR (table)</code></a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-271-STR--table-?lang=en#isa_str_zt_br" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-271-STR--table-?lang=en#isa_str_zt_br"><code>STR (table)</code></a> instructions.

- SVE <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-442-LDR--vector-?lang=en#isa_ldr_z_bi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-442-LDR--vector-?lang=en#isa_ldr_z_bi"><code>LDR (vector)</code></a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-789-STR--vector-?lang=en#isa_str_z_bi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-789-STR--vector-?lang=en#isa_str_z_bi"><code>STR (vector)</code></a> instructions.

- SVE <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-441-LDR--predicate-?lang=en#isa_ldr_p_bi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-441-LDR--predicate-?lang=en#isa_ldr_p_bi"><code>LDR (predicate)</code></a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-788-STR--predicate-?lang=en#isa_str_p_bi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-788-STR--predicate-?lang=en#isa_str_p_bi"><code>STR (predicate)</code></a> instructions.

- SME <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-350-ZERO--tiles-?lang=en#isa_zero_za_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-350-ZERO--tiles-?lang=en#isa_zero_za_i"><code>ZERO (tiles)</code></a> instruction.

- SME2 <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-351-ZERO--table-?lang=en#isa_zero_zt_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-351-ZERO--table-?lang=en#isa_zero_zt_i"><code>ZERO (table)</code></a> instruction.

- SVE <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-131-DUP--immediate-?lang=en#isa_dup_z_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-131-DUP--immediate-?lang=en#isa_dup_z_i"><code>DUP (immediate)</code></a> instruction with zero immediate.

- SVE <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-511-PFALSE?lang=en#isa_pfalse_p" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-511-PFALSE?lang=en#isa_pfalse_p"><code>PFALSE</code></a> instruction.

For implementations with a shared SMCU, PEs are expected to execute these instructions in a way that experiences a reduced effect of contention for the SMCU from other PEs, compared to other SME and SVE instructions executed in *Streaming SVE mode*.

</div>

</div>

###### D22.4.1.2 Streaming execution priority control

<div class="documents-inline-definition-list">

I <sub>RMDCP</sub>  
<div id="rmdcp">

The streaming execution priority is controlled by a 4-bit priority value. When the streaming execution priority mechanism is not supported, the priority value is ignored.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FJQRG</sub>  
<div id="fjqrg">

A higher priority value corresponds to a higher streaming execution priority. Priority value `15` is the highest priority.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QHKWP</sub>  
<div id="qhkwp">

The behavior of any given priority value relative to that of another PE is <span class="small">IMPLEMENTATION DEFINED</span>.

</div>

</div>

###### D22.4.1.3 Streaming execution priority virtualization

<div class="documents-inline-definition-list">

I <sub>SQBCZ</sub>  
<div id="sqbcz">

The Effective streaming execution priority is either the value configured in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a> or, if EL2 is implemented and enabled in the current Security state, the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-194-SMPRI-EL1--Streaming-Mode-Priority-Register?lang=en#reg_aarch64_smpri_el1">SMPRI_EL1</a> mapped into a new value by indexing the fields in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-193-SMPRIMAP-EL2--Streaming-Mode-Priority-Mapping-Register?lang=en#reg_aarch64_smprimap_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-193-SMPRIMAP-EL2--Streaming-Mode-Priority-Mapping-Register?lang=en#reg_aarch64_smprimap_el2">SMPRIMAP_EL2</a>. This choice is affected by the current Exception level, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.SMPME configuration.

</div>

</div>
