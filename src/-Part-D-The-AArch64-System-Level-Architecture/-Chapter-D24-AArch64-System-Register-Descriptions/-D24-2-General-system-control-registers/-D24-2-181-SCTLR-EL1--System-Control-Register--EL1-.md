##### ​D24.2.181
SCTLR_EL1, System Control Register (EL1)

##### D24.2.181 SCTLR_EL1, System Control Register (EL1)

The SCTLR_EL1 characteristics are:

Purpose  
Provides top-level control of the system, including its memory system, at EL1 and EL0.

<!-- -->

Configuration  
AArch64 System register SCTLR_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr">SCTLR[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to SCTLR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
SCTLR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_sctlr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab4e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab4e" />

</div>

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_tidcp">TIDCP, bit \[63\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_tidcp_tidcp">When FEAT_TIDCP1 is implemented:</span>  
Trap <span class="small">IMPLEMENTATION DEFINED</span> functionality. When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is not {1, 1}, traps EL0 accesses to the encodings reserved for <span class="small">IMPLEMENTATION DEFINED</span> functionality to EL1.

<table>
<thead>
<tr class="header">
<th><strong>TIDCP</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>No instructions accessing the System register or System instruction spaces are trapped by this mechanism.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Instructions accessing the following System register or System instruction spaces are trapped to EL1 by this mechanism:</p>
<ul>
<li><p>In AArch64 state, EL0 access to the encodings in the following reserved encoding spaces are trapped:</p>
<ul>
<li><p><span class="small">IMPLEMENTATION DEFINED</span> System instructions, which are accessed using SYS and SYSL, with CRn == {11, 15}, and are reported using EC syndrome value <code>0x18</code>.</p></li>
<li><p><span class="small">IMPLEMENTATION DEFINED</span> System instructions, which are accessed using SYSP, with CRn == {11, 15}, and are reported using EC syndrome value <code>0x14</code>.</p></li>
<li><p><span class="small">IMPLEMENTATION DEFINED</span> System registers, which are accessed using MRS and MSR with the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-172-S3--op1---Cn---Cm---op2---IMPLEMENTATION-DEFINED-Registers?lang=en#reg_aarch64_s3_op1_cn_cm_op2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-172-S3--op1---Cn---Cm---op2---IMPLEMENTATION-DEFINED-Registers?lang=en#reg_aarch64_s3_op1_cn_cm_op2">S3_&lt;op1&gt;_&lt;Cn&gt;_&lt;Cm&gt;_&lt;op2&gt;</a> register name, and are reported using EC syndrome value <code>0x18</code>.</p></li>
<li><p><span class="small">IMPLEMENTATION DEFINED</span> System registers, which are accessed using MRRS and MSRR with the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-172-S3--op1---Cn---Cm---op2---IMPLEMENTATION-DEFINED-Registers?lang=en#reg_aarch64_s3_op1_cn_cm_op2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-172-S3--op1---Cn---Cm---op2---IMPLEMENTATION-DEFINED-Registers?lang=en#reg_aarch64_s3_op1_cn_cm_op2">S3_&lt;op1&gt;_&lt;Cn&gt;_&lt;Cm&gt;_&lt;op2&gt;</a> register name, and are reported using EC syndrome value <code>0x14</code>.</p></li>
</ul></li>
<li><p>In AArch32 state, EL0 MCR and MRC access to the following encodings are trapped and reported using EC syndrome value <code>0x03</code>:</p>
<ul>
<li><p>All coproc==p15, CRn==c9, opc1 == {0-7}, CRm == {c0-c2, c5-c8}, opc2 == {0-7}.</p></li>
<li><p>All coproc==p15, CRn==c10, opc1 =={0-7}, CRm == {c0, c1, c4, c8}, opc2 == {0-7}.</p></li>
<li><p>All coproc==p15, CRn==c11, opc1=={0-7}, CRm == {c0-c8, c15}, opc2 == {0-7}.</p></li>
</ul></li>
</ul></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.TIDCP == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_tidcp_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_spintmask">SPINTMASK, bit \[62\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_spintmask_spintmask">When FEAT_NMI is implemented:</span>  
SP Interrupt Mask enable. Controls the value of PSTATE.ALLINT on taking an exception to EL1, and, when SCTLR_EL1.NMI is 1, controls whether PSTATE.SP acts as an interrupt mask.

<table>
<thead>
<tr class="header">
<th><strong>SPINTMASK</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>PSTATE.ALLINT is set to 1 on taking an exception to EL1.</p>
<p>The value of PSTATE.SP does not have any effect on whether an IRQ or FIQ interrupt that is targeted to EL1 is masked.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>PSTATE.ALLINT is set to 0 on taking an exception to EL1.</p>
<p>When SCTLR_EL1.NMI is 1, PSTATE.SP is 1, and execution is at EL1, an IRQ or FIQ interrupt that is targeted to EL1 is masked regardless of any indication of Superpriority.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.SPINTMASK == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_spintmask_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_nmi">NMI, bit \[61\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_nmi_nmi">When FEAT_NMI is implemented:</span>  
Non-maskable Interrupt enable.

<table>
<thead>
<tr class="header">
<th><strong>NMI</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>This control does not affect interrupt masking behavior.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>This control enables all of the following:</p>
<ul>
<li><p>The use of the PSTATE.ALLINT interrupt mask.</p></li>
<li><p>IRQ and FIQ interrupts to have Superpriority as an additional attribute.</p></li>
<li><p>PSTATE.SP to be used as an interrupt mask.</p></li>
</ul></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.NMI == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_nmi_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_entp2">EnTP2, bit \[60\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_entp2_entp2">When FEAT_SME is implemented:</span>  
Traps instructions executed at EL0 that access <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-209-TPIDR2-EL0--EL0-Read-Write-Software-Thread-ID-Register-2?lang=en#reg_aarch64_tpidr2_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-209-TPIDR2-EL0--EL0-Read-Write-Software-Thread-ID-Register-2?lang=en#reg_aarch64_tpidr2_el0">TPIDR2_EL0</a> to EL1, or to EL2 when EL2 is implemented and enabled for the current Security state and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1. The exception is reported using EC syndrome value `0x18`.

| **EnTP2** | **Meaning**                                                               |
|-----------|---------------------------------------------------------------------------|
| `'0'`     | This control causes execution of these instructions at EL0 to be trapped. |
| `'1'`     | This control does not cause execution of any instructions to be trapped.  |

If the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this field has no effect on execution at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.EnTP2 == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_entp2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_tcso">TCSO, bit \[59\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_tcso_tcso">When FEAT_MTE_STORE_ONLY is implemented:</span>  
Tag Checking Store Only.

| **TCSO** | **Meaning**                                                                               |
|----------|-------------------------------------------------------------------------------------------|
| `'0'`    | This field has no effect on Tag checking.                                                 |
| `'1'`    | Explicit Memory Read Effects generated by instructions executed in EL1 are Tag Unchecked. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.TCSO == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_tcso_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_tcso0">TCSO0, bit \[58\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_tcso0_tcso0">When FEAT_MTE_STORE_ONLY is implemented:</span>  
When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is not {1, 1}, Tag Checking Store Only in EL0.

| **TCSO0** | **Meaning**                                                                               |
|-----------|-------------------------------------------------------------------------------------------|
| `'0'`     | This field has no effect on Tag checking.                                                 |
| `'1'`     | Explicit Memory Read Effects generated by instructions executed in EL0 are Tag Unchecked. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.TCSO0 == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_tcso0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_epan">EPAN, bit \[57\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_epan_epan">When FEAT_PAN3 is implemented:</span>  
Enhanced Privileged Access Never. When PSTATE.PAN is 1, determines whether an EL1 data access to a page with stage 1 EL0 instruction access permission generates a Permission fault as a result of the Privileged Access Never mechanism.

<table>
<thead>
<tr class="header">
<th><strong>EPAN</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>No additional Permission faults are generated by this mechanism.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>An EL1 data access to a page with stage 1 EL0 data access permission or stage 1 EL0 instruction access permission generates a Permission fault.</p>
<p>Any speculative data accesses that would generate a Permission fault as a result of PSTATE.PAN = 1 if the accesses were not speculative, will not cause an allocation into a cache.</p>
<p>When executing at EL1, this does not prevent unprivileged speculative accesses generated from the EL0 hardware-defined context from causing allocation into a cache.</p></td>
</tr>
</tbody>
</table>

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.EPAN == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_epan_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_enals">EnALS, bit \[56\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_enals_enals">When FEAT_LS64 is implemented:</span>  
When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is not {1, 1}, traps execution of the following instructions at EL0 to EL1:

- `LD64B` or `ST64B`.

| **EnALS** | **Meaning**                                                        |
|-----------|--------------------------------------------------------------------|
| `'0'`     | Execution of the specified instructions at EL0 are trapped to EL1. |
| `'1'`     | This control does not cause any instructions to be trapped.        |

A trap of an `LD64B` or `ST64B` instruction is reported using EC syndrome value `0x0A`, with an ISS code of `0x0000002`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.EnALS == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_enals_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_enas0">EnAS0, bit \[55\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_enas0_enas0">When FEAT_LS64_ACCDATA is implemented:</span>  
When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is not {1, 1}, traps execution of the following instructions at EL0 to EL1:

- `ST64BV0`.

| **EnAS0** | **Meaning**                                                        |
|-----------|--------------------------------------------------------------------|
| `'0'`     | Execution of the specified instructions at EL0 are trapped to EL1. |
| `'1'`     | This control does not cause any instructions to be trapped.        |

A trap of an `ST64BV0` instruction is reported using EC syndrome value `0x0A`, with an ISS code of `0x0000001`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.EnAS0 == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_enas0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_enasr">EnASR, bit \[54\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_enasr_enasr">When FEAT_LS64_V is implemented:</span>  
When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is not {1, 1}, traps execution of the following instructions at EL0 to EL1:

- `ST64BV`.

| **EnASR** | **Meaning**                                                        |
|-----------|--------------------------------------------------------------------|
| `'0'`     | Execution of the specified instructions at EL0 are trapped to EL1. |
| `'1'`     | This control does not cause any instructions to be trapped.        |

A trap of an `ST64BV` instruction is reported using EC syndrome value `0x0A`, with an ISS code of `0x0000000`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.EnASR == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_enasr_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_sctlr_el1_fieldset_0_reserved">Bits \[53:50\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_twedel">TWEDEL, bits \[49:46\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_twedel_twedel">When FEAT_TWED is implemented:</span>  
TWE Delay. A 4-bit unsigned number that, when SCTLR_EL1.TWEDEn is 1, encodes the minimum delay in taking a trap of WFE\* caused by SCTLR_EL1.nTWE as 2<sup>(TWEDEL + 8)</sup> cycles.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.TWEDEL == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_twedel_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_tweden">TWEDEn, bit \[45\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_tweden_tweden">When FEAT_TWED is implemented:</span>  
TWE Delay Enable. Enables a configurable delayed trap of the WFE\* instruction caused by SCTLR_EL1.nTWE.

| **TWEDEn** | **Meaning**                                                                                 |
|------------|---------------------------------------------------------------------------------------------|
| `'0'`      | The delay for taking the trap is <span class="small">IMPLEMENTATION DEFINED</span>.         |
| `'1'`      | The delay for taking the trap is at least the number of cycles defined in SCTLR_EL1.TWEDEL. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.TWEDEn == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_tweden_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_dssbs">DSSBS, bit \[44\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_dssbs_dssbs">When FEAT_SSBS is implemented:</span>  
Default PSTATE.SSBS value on Exception Entry.

| **DSSBS** | **Meaning**                                     |
|-----------|-------------------------------------------------|
| `'0'`     | PSTATE.SSBS is set to 0 on an exception to EL1. |
| `'1'`     | PSTATE.SSBS is set to 1 on an exception to EL1. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an <span class="small">IMPLEMENTATION DEFINED</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.DSSBS == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_dssbs_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_ata">ATA, bit \[43\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_ata_ata">When FEAT_MTE2 is implemented:</span>  
Allocation Tag Access at EL1.

Controls use of Memory tagging at EL1.

| **ATA** | **Meaning**                               |
|---------|-------------------------------------------|
| `'0'`   | Use of Memory tagging is disabled at EL1. |
| `'1'`   | Use of Memory tagging is enabled at EL1.  |

The Effective value of this field is 0 if any of the following are true:

- The Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.ATA is 0.
- The Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.ATA is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.ATA == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_ata_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_ata0">ATA0, bit \[42\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_ata0_ata0">When FEAT_MTE2 is implemented:</span>  
Unprivileged Allocation Tag Accesses

Controls unprivileged access to Allocation Tags and Tag Check operations when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H,TGE} is not {1,1}.

| **ATA0** | **Meaning**                               |
|----------|-------------------------------------------|
| `'0'`    | Use of Memory tagging is disabled at EL0. |
| `'1'`    | Use of Memory tagging is enabled at EL0.  |

The Effective value of this field is 0 if any of the following are true:

- The Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.ATA is 0.
- The Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.ATA is 0.

> #### Note
>
> Software may change this control bit on a context switch.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.ATA0 == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_ata0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_tcf">TCF, bits \[41:40\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_tcf_tcf">When FEAT_MTE2 is implemented:</span>  
Tag Check Fault at EL1. Controls the effect of Tag Check Faults due to Loads and Stores at EL1.

| **TCF** | **Meaning**                                                                                            | **Applies when**                        |
|---------|--------------------------------------------------------------------------------------------------------|-----------------------------------------|
| `'00'`  | Tag Check Faults have no effect on the PE.                                                             |                                         |
| `'01'`  | Tag Check Faults cause a synchronous exception.                                                        |                                         |
| `'10'`  | Tag Check Faults are asynchronously accumulated.                                                       |                                         |
| `'11'`  | Tag Check Faults cause a synchronous exception on reads, and are asynchronously accumulated on writes. | When FEAT_MTE_ASYM_FAULT is implemented |

If FEAT_MTE3 is not implemented, the value `'11'` is reserved.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.TCF == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_tcf_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_tcf0">TCF0, bits \[39:38\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_tcf0_tcf0">When FEAT_MTE2 is implemented:</span>  
Tag Check Fault at EL0. When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is not {1, 1}, controls the effect of Tag Check Faults due to Loads and Stores at EL0.

| **TCF0** | **Meaning**                                                                                            | **Applies when**                        |
|----------|--------------------------------------------------------------------------------------------------------|-----------------------------------------|
| `'00'`   | Tag Check Faults have no effect on the PE.                                                             |                                         |
| `'01'`   | Tag Check Faults cause a synchronous exception.                                                        |                                         |
| `'10'`   | Tag Check Faults are asynchronously accumulated.                                                       |                                         |
| `'11'`   | Tag Check Faults cause a synchronous exception on reads, and are asynchronously accumulated on writes. | When FEAT_MTE_ASYM_FAULT is implemented |

If FEAT_MTE3 is not implemented, the value `'11'` is reserved.

> #### Note
>
> Software may change this control bit on a context switch.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.TCF0 == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_tcf0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_itfsb">ITFSB, bit \[37\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_itfsb_itfsb">When FEAT_MTE_ASYNC is implemented:</span>  
This field controls whether on exception entry into EL1, all indirect writes to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-204-TFSRE0-EL1--Tag-Fault-Status-Register--EL0--?lang=en#reg_aarch64_tfsre0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-204-TFSRE0-EL1--Tag-Fault-Status-Register--EL0--?lang=en#reg_aarch64_tfsre0_el1">TFSRE0_EL1</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-205-TFSR-EL1--Tag-Fault-Status-Register--EL1-?lang=en#reg_aarch64_tfsr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-205-TFSR-EL1--Tag-Fault-Status-Register--EL1-?lang=en#reg_aarch64_tfsr_el1">TFSR_EL1</a> registers due to Tag Check Faults caused by instructions executed before exception entry are complete.

| **ITFSB** | **Meaning**                                                                  |
|-----------|------------------------------------------------------------------------------|
| `'0'`     | Indirect writes due to Tag Check Faults may not be complete on entry to EL1. |
| `'1'`     | Indirect writes due to Tag Check Faults are complete on entry to EL1.        |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.ITFSB == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_itfsb_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_bt1">BT1, bit \[36\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_bt1_bt1">When FEAT_BTI is implemented:</span>  
Configures the Branch Type compatibility of the implicit BTI behavior for the following instructions at EL1:

- `PACIASP`.
- `PACIBSP`.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr">FEAT_PAuth_LR</a> is implemented, `PACIASPPC`.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr">FEAT_PAuth_LR</a> is implemented, `PACIBSPPC`.

| **BT1** | **Meaning**                                                                                                                                               |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | When the PE is executing at EL1, when the specified instructions have an implicit BTI behavior, they are compatible with the same BTYPE values as BTI.jc. |
| `'1'`   | When the PE is executing at EL1, when the specified instructions have an implicit BTI behavior, they are compatible with the same BTYPE values as BTI.c.  |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.BT1 == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_bt1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_bt0">BT0, bit \[35\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_bt0_bt0">When FEAT_BTI is implemented:</span>  
Configures the Branch Type compatibility of the implicit BTI behavior for the following instructions at EL0:

- `PACIASP`.
- `PACIBSP`.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr">FEAT_PAuth_LR</a> is implemented, `PACIASPPC`.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr">FEAT_PAuth_LR</a> is implemented, `PACIBSPPC`.

| **BT0** | **Meaning**                                                                                                                                               |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | When the PE is executing at EL0, when the specified instructions have an implicit BTI behavior, they are compatible with the same BTYPE values as BTI.jc. |
| `'1'`   | When the PE is executing at EL0, when the specified instructions have an implicit BTI behavior, they are compatible with the same BTYPE values as BTI.c.  |

When the value of the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, the value of SCTLR_EL1.BT0 has no effect on execution at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.BT0 == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_bt0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_enfpm">EnFPM, bit \[34\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_enfpm_enfpm">When FEAT_FPMR is implemented:</span>  
Enables direct and indirect accesses to <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a> from EL0.

When accesses to <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a> are disabled by this control:

- Direct accesses to <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a> from EL0 are trapped to EL1, or to EL2 when EL2 is implemented and enabled in the current Security state and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1. These exceptions are reported using EC syndrome value `0x18`.
- Execution of FP8 data-processing instructions that indirectly access <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a> is <span class="small">UNDEFINED</span> at EL0.

| **EnFPM** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | Direct and indirect accesses to <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-9-FPMR--Floating-point-Mode-Register?lang=en#reg_aarch64_fpmr">FPMR</a> are disabled at EL0. |
| `'1'`     | This control does not cause any instructions to be trapped.                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

Traps are not taken if there is a higher priority exception generated by the access.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on execution at EL0, and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2">SCTLR_EL2</a>.EnFPM control is used for this purpose.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.EnFPM == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_enfpm_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_mscen">MSCEn, bit \[33\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_mscen_mscen">When FEAT_MOPS is implemented:</span>  
Memory Copy and Memory Set instructions Enable. Enables execution of the Memory Copy and Memory Set instructions at EL0.

| **MSCEn** | **Meaning**                                                                                              |
|-----------|----------------------------------------------------------------------------------------------------------|
| `'0'`     | Execution of the Memory Copy and Memory Set instructions is <span class="small">UNDEFINED</span> at EL0. |
| `'1'`     | This control does not cause any instructions to be <span class="small">UNDEFINED</span>.                 |

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, the Effective value of this bit is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.MSCEn == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_mscen_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_cmow">CMOW, bit \[32\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_cmow_cmow">When FEAT_CMOW is implemented:</span>  
Controls the required permissions for the following cache maintenance instructions executed at EL0:

- Any DC instruction that operates by VA and performs a clean and invalidate operation.
- Any IC instruction that operates by VA.

| **CMOW** | **Meaning**                                                                                                                              |
|----------|------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | This control does not cause any instruction to generate a stage 1 Permission fault.                                                      |
| `'1'`    | For these instructions, when executed at EL0, the absence of stage 1 unprivileged write permission generates a stage 1 permission fault. |

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on execution at EL0.

For more information, see:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_permissions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-1-Stage-1-permissions?lang=en#mdsec_stage_1_permissions">Stage 1 permissions</a>.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_implications_of_enabling_the_dirty_state_management_mechanism" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-5-Hardware-updates-to-the-translation-tables/-D8-5-2-The-dirty-state?lang=en#mdsec_implications_of_enabling_the_dirty_state_management_mechanism">Implications of enabling the dirty state management mechanism</a>.

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.CMOW == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_cmow_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_enia">EnIA, bit \[31\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_enia_enia">When FEAT_PAuth_EnhCtl is implemented:</span>  
Controls enabling of pointer authentication of instruction addresses, using the APIAKey_EL1 key, at EL1 and at EL0 in the EL1&0 translation regime.

<table>
<thead>
<tr class="header">
<th><strong>EnIA</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>For execution at EL1, pointer authentication of instruction addresses using the APIAKey_EL1 key, is not enabled.</p>
<p>For execution at EL0 in the EL1&amp;0 translation regime, pointer authentication of instruction addresses using the APIAKey_EL1 key, is controlled by a combination of this field and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1">SCTLR2_EL1</a>.EnIA2.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>For execution at EL1, pointer authentication of instruction addresses using the APIAKey_EL1 key, is enabled.</p>
<p>For execution at EL0 in the EL1&amp;0 translation regime, pointer authentication of instruction addresses using the APIAKey_EL1 key, is controlled by a combination of this field and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1">SCTLR2_EL1</a>.EnIA2.</p></td>
</tr>
</tbody>
</table>

> #### Note
>
> This field controls the behavior of the `AddPACIA()` and `AuthIA()` pseudocode functions. When pointer authentication is enabled, `AddPACIA()` returns a copy of a pointer to which a pointer authentication code has been added, and `AuthIA()` returns an authenticated copy of a pointer. When pointer authentication is disabled, both of these functions are NOP.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.EnIA == `'1'`.

<span id="field_AArch64_SCTLR_EL1_fieldset_0_EnIA_EnIA">When FEAT_PAuth is implemented:</span>  
Controls enabling of pointer authentication of instruction addresses, using the APIAKey_EL1 key, at EL1 and at EL0 in the EL1&0 translation regime.

| **EnIA** | **Meaning**                                                                                                                                   |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | Pointer authentication of instruction addresses at EL1 and at EL0 in the EL1&0 translation regime, using the APIAKey_EL1 key, is not enabled. |
| `'1'`    | Pointer authentication of instruction addresses at EL1 and at EL0 in the EL1&0 translation regime, using the APIAKey_EL1 key, is enabled.     |

> #### Note
>
> This field controls the behavior of the `AddPACIA()` and `AuthIA()` pseudocode functions. When pointer authentication is enabled, `AddPACIA()` returns a copy of a pointer to which a pointer authentication code has been added, and `AuthIA()` returns an authenticated copy of a pointer. When pointer authentication is disabled, both of these functions are NOP.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.EnIA == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_enia_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_enib">EnIB, bit \[30\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_enib_enib">When FEAT_PAuth_EnhCtl is implemented:</span>  
Controls enabling of pointer authentication of instruction addresses, using the APIBKey_EL1 key, at EL1 and at EL0 in the EL1&0 translation regime.

<table>
<thead>
<tr class="header">
<th><strong>EnIB</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>For execution at EL1, pointer authentication of instruction addresses using the APIBKey_EL1 key, is not enabled.</p>
<p>For execution at EL0 in the EL1&amp;0 translation regime, pointer authentication of instruction addresses using the APIBKey_EL1 key, is controlled by a combination of this field and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1">SCTLR2_EL1</a>.EnIB2.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>For execution at EL1, pointer authentication of instruction addresses using the APIBKey_EL1 key, is enabled.</p>
<p>For execution at EL0 in the EL1&amp;0 translation regime, pointer authentication of instruction addresses using the APIBKey_EL1 key, is controlled by a combination of this field and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1">SCTLR2_EL1</a>.EnIB2.</p></td>
</tr>
</tbody>
</table>

> #### Note
>
> This field controls the behavior of the `AddPACIB()` and `AuthIB()` pseudocode functions. When pointer authentication is enabled, `AddPACIB()` returns a copy of a pointer to which a pointer authentication code has been added, and `AuthIB()` returns an authenticated copy of a pointer. When pointer authentication is disabled, both of these functions are NOP.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.EnIB == `'1'`.

<span id="field_AArch64_SCTLR_EL1_fieldset_0_EnIB_EnIB">When FEAT_PAuth is implemented:</span>  
Controls enabling of pointer authentication of instruction addresses, using the APIBKey_EL1 key, at EL1 and at EL0 in the EL1&0 translation regime.

| **EnIB** | **Meaning**                                                                                                                                   |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | Pointer authentication of instruction addresses at EL1 and at EL0 in the EL1&0 translation regime, using the APIBKey_EL1 key, is not enabled. |
| `'1'`    | Pointer authentication of instruction addresses at EL1 and at EL0 in the EL1&0 translation regime, using the APIBKey_EL1 key, is enabled.     |

> #### Note
>
> This field controls the behavior of the `AddPACIB()` and `AuthIB()` pseudocode functions. When pointer authentication is enabled, `AddPACIB()` returns a copy of a pointer to which a pointer authentication code has been added, and `AuthIB()` returns an authenticated copy of a pointer. When pointer authentication is disabled, both of these functions are NOP.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.EnIB == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_enib_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_lsmaoe">LSMAOE, bit \[29\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_lsmaoe_lsmaoe">When FEAT_LSMAOC is implemented:</span>  
Load Multiple and Store Multiple Atomicity and Ordering Enable.

| **LSMAOE** | **Meaning**                                                                                                                                                                                           |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | For all memory accesses at EL0, T32 and A32 Load Multiple and Store Multiple can have an interrupt taken during the sequence memory accesses, and the memory accesses are not required to be ordered. |
| `'1'`      | The ordering and interrupt behavior of T32 and A32 Load Multiple and Store Multiple at EL0 is as defined for Armv8.0.                                                                                 |

This bit is permitted to be cached in a TLB.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on execution at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.LSMAOE == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_lsmaoe_reserved">Otherwise:</span>  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_ntlsmd">nTLSMD, bit \[28\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_ntlsmd_ntlsmd">When FEAT_LSMAOC is implemented:</span>  
No Trap Load Multiple and Store Multiple to Device-nGRE/Device-nGnRE/Device-nGnRnE memory.

| **nTLSMD** | **Meaning**                                                                                                                                                                                                |
|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | All memory accesses by T32 and A32 Load Multiple and Store Multiple at EL0 that are marked at stage 1 as Device-nGRE/Device-nGnRE/Device-nGnRnE memory are trapped and generate a stage 1 Alignment fault. |
| `'1'`      | All memory accesses by T32 and A32 Load Multiple and Store Multiple at EL0 that are marked at stage 1 as Device-nGRE/Device-nGnRE/Device-nGnRnE memory are not trapped.                                    |

This bit is permitted to be cached in a TLB.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on execution at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.nTLSMD == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_ntlsmd_reserved">Otherwise:</span>  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_enda">EnDA, bit \[27\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_enda_enda">When FEAT_PAuth_EnhCtl is implemented:</span>  
Controls enabling of pointer authentication of data addresses, using the APDAKey_EL1 key, at EL1 and at EL0 in the EL1&0 translation regime.

<table>
<thead>
<tr class="header">
<th><strong>EnDA</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>For execution at EL1, pointer authentication of data addresses using the APDAKey_EL1 key, is not enabled.</p>
<p>For execution at EL0 in the EL1&amp;0 translation regime, pointer authentication of data addresses using the APDAKey_EL1 key, is controlled by a combination of this field and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1">SCTLR2_EL1</a>.EnDA2.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>For execution at EL1, pointer authentication of data addresses using the APDAKey_EL1 key, is enabled.</p>
<p>For execution at EL0 in the EL1&amp;0 translation regime, pointer authentication of data addresses using the APDAKey_EL1 key, is controlled by a combination of this field and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1">SCTLR2_EL1</a>.EnDA2.</p></td>
</tr>
</tbody>
</table>

> #### Note
>
> This field controls the behavior of the `AddPACDA()` and `AuthDA()` pseudocode functions. When pointer authentication is enabled, `AddPACDA()` returns a copy of a pointer to which a pointer authentication code has been added, and `AuthDA()` returns an authenticated copy of a pointer. When pointer authentication is disabled, both of these functions are NOP.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.EnDA == `'1'`.

<span id="field_AArch64_SCTLR_EL1_fieldset_0_EnDA_EnDA">When FEAT_PAuth is implemented:</span>  
Controls enabling of pointer authentication of data addresses, using the APDAKey_EL1 key, at EL1 and at EL0 in the EL1&0 translation regime.

| **EnDA** | **Meaning**                                                                                                                            |
|----------|----------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | Pointer authentication of data addresses at EL1 and at EL0 in the EL1&0 translation regime, using the APDAKey_EL1 key, is not enabled. |
| `'1'`    | Pointer authentication of data addresses at EL1 and at EL0 in the EL1&0 translation regime, using the APDAKey_EL1 key, is enabled.     |

> #### Note
>
> This field controls the behavior of the `AddPACDA()` and `AuthDA()` pseudocode functions. When pointer authentication is enabled, `AddPACDA()` returns a copy of a pointer to which a pointer authentication code has been added, and `AuthDA()` returns an authenticated copy of a pointer. When pointer authentication is disabled, both of these functions are NOP.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.EnDA == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_enda_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_sctlr_el1_fieldset_0_uci">UCI, bit \[26\]</span>  
Traps EL0 execution of cache maintenance instructions, to EL1, or to EL2 when it is implemented and enabled in the current Security state and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1, from AArch64 state only, reported using EC syndrome value `0x18`, as follows:

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-29-DC-CVAU--Data-or-unified-Cache-line-Clean-by-VA-to-PoU?lang=en#reg_aarch64_dc_cvau" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-29-DC-CVAU--Data-or-unified-Cache-line-Clean-by-VA-to-PoU?lang=en#reg_aarch64_dc_cvau">DC CVAU</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-21-DC-CIVAC--Data-or-unified-Cache-line-Clean-and-Invalidate-by-VA-to-PoC?lang=en#reg_aarch64_dc_civac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-21-DC-CIVAC--Data-or-unified-Cache-line-Clean-and-Invalidate-by-VA-to-PoC?lang=en#reg_aarch64_dc_civac">DC CIVAC</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-25-DC-CVAC--Data-or-unified-Cache-line-Clean-by-VA-to-PoC?lang=en#reg_aarch64_dc_cvac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-25-DC-CVAC--Data-or-unified-Cache-line-Clean-by-VA-to-PoC?lang=en#reg_aarch64_dc_cvac">DC CVAC</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-43-IC-IVAU--Instruction-Cache-line-Invalidate-by-VA-to-PoU?lang=en#reg_aarch64_ic_ivau" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-43-IC-IVAU--Instruction-Cache-line-Invalidate-by-VA-to-PoU?lang=en#reg_aarch64_ic_ivau">IC IVAU</a>.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte">FEAT_MTE</a> is implemented, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-17-DC-CIGVAC--Clean-and-Invalidate-of-Allocation-Tags-by-VA-to-PoC?lang=en#reg_aarch64_dc_cigvac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-17-DC-CIGVAC--Clean-and-Invalidate-of-Allocation-Tags-by-VA-to-PoC?lang=en#reg_aarch64_dc_cigvac">DC CIGVAC</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-13-DC-CIGDVAC--Clean-and-Invalidate-of-Data-and-Allocation-Tags-by-VA-to-PoC?lang=en#reg_aarch64_dc_cigdvac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-13-DC-CIGDVAC--Clean-and-Invalidate-of-Data-and-Allocation-Tags-by-VA-to-PoC?lang=en#reg_aarch64_dc_cigdvac">DC CIGDVAC</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-7-DC-CGVAC--Clean-of-Allocation-Tags-by-VA-to-PoC?lang=en#reg_aarch64_dc_cgvac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-7-DC-CGVAC--Clean-of-Allocation-Tags-by-VA-to-PoC?lang=en#reg_aarch64_dc_cgvac">DC CGVAC</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-2-DC-CGDVAC--Clean-of-Data-and-Allocation-Tags-by-VA-to-PoC?lang=en#reg_aarch64_dc_cgdvac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-2-DC-CGDVAC--Clean-of-Data-and-Allocation-Tags-by-VA-to-PoC?lang=en#reg_aarch64_dc_cgdvac">DC CGDVAC</a>.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_dpb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_dpb">FEAT_DPB</a> is implemented, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-26-DC-CVADP--Data-or-unified-Cache-line-Clean-by-VA-to-PoDP?lang=en#reg_aarch64_dc_cvadp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-26-DC-CVADP--Data-or-unified-Cache-line-Clean-by-VA-to-PoDP?lang=en#reg_aarch64_dc_cvadp">DC CVAP</a>.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_dpb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_dpb">FEAT_DPB</a> and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte">FEAT_MTE</a> are implemented, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-9-DC-CGVAP--Clean-of-Allocation-Tags-by-VA-to-PoP?lang=en#reg_aarch64_dc_cgvap" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-9-DC-CGVAP--Clean-of-Allocation-Tags-by-VA-to-PoP?lang=en#reg_aarch64_dc_cgvap">DC CGVAP</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-5-DC-CGDVAP--Clean-of-Data-and-Allocation-Tags-by-VA-to-PoP?lang=en#reg_aarch64_dc_cgdvap" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-5-DC-CGDVAP--Clean-of-Data-and-Allocation-Tags-by-VA-to-PoP?lang=en#reg_aarch64_dc_cgdvap">DC CGDVAP</a>.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_dpb2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_dpb2">FEAT_DPB2</a> is implemented, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-26-DC-CVADP--Data-or-unified-Cache-line-Clean-by-VA-to-PoDP?lang=en#reg_aarch64_dc_cvadp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-26-DC-CVADP--Data-or-unified-Cache-line-Clean-by-VA-to-PoDP?lang=en#reg_aarch64_dc_cvadp">DC CVADP</a>.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_dpb2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_dpb2">FEAT_DPB2</a> and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte">FEAT_MTE</a> are implemented, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-8-DC-CGVADP--Clean-of-Allocation-Tags-by-VA-to-PoDP?lang=en#reg_aarch64_dc_cgvadp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-8-DC-CGVADP--Clean-of-Allocation-Tags-by-VA-to-PoDP?lang=en#reg_aarch64_dc_cgvadp">DC CGVADP</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-3-DC-CGDVADP--Clean-of-Data-and-Allocation-Tags-by-VA-to-PoDP?lang=en#reg_aarch64_dc_cgdvadp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-3-DC-CGDVADP--Clean-of-Data-and-Allocation-Tags-by-VA-to-PoDP?lang=en#reg_aarch64_dc_cgdvadp">DC CGDVADP</a>.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_occmo" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_occmo">FEAT_OCCMO</a> is implemented, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-22-DC-CIVAOC--Data-or-unified-Cache-line-Clean-and-Invalidate-by-VA-to-Outer-Cache-level?lang=en#reg_aarch64_dc_civaoc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-22-DC-CIVAOC--Data-or-unified-Cache-line-Clean-and-Invalidate-by-VA-to-Outer-Cache-level?lang=en#reg_aarch64_dc_civaoc">DC CIVAOC</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-14-DC-CIGDVAOC--Clean-and-Invalidate-of-Data-and-Allocation-Tags-by-VA-to-Outer-Cache-level?lang=en#reg_aarch64_dc_cigdvaoc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-14-DC-CIGDVAOC--Clean-and-Invalidate-of-Data-and-Allocation-Tags-by-VA-to-Outer-Cache-level?lang=en#reg_aarch64_dc_cigdvaoc">DC CIGDVAOC</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-27-DC-CVAOC--Data-or-unified-Cache-line-Clean-by-VA-to-Outer-Cache-level?lang=en#reg_aarch64_dc_cvaoc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-27-DC-CVAOC--Data-or-unified-Cache-line-Clean-by-VA-to-Outer-Cache-level?lang=en#reg_aarch64_dc_cvaoc">DC CVAOC</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-4-DC-CGDVAOC--Clean-of-Data-and-Allocation-Tags-by-VA-to-Outer-Cache-level?lang=en#reg_aarch64_dc_cgdvaoc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-4-DC-CGDVAOC--Clean-of-Data-and-Allocation-Tags-by-VA-to-Outer-Cache-level?lang=en#reg_aarch64_dc_cgdvaoc">DC CGDVAOC</a>.

| **UCI** | **Meaning**                                                                                                                         |
|---------|-------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | For each of the specified instructions, if the execution of the instruction can be trapped, access at EL0 using AArch64 is trapped. |
| `'1'`   | This control does not cause any instructions to be trapped.                                                                         |

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on execution at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.UCI == `'1'`.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_ee">EE, bit \[25\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_ee_ee">When FEAT_MixedEnd is implemented:</span>  
Endianness of data accesses at EL1, and stage 1 translation table walks in the EL1&0 translation regime.

| **EE** | **Meaning**                                                                                                           |
|--------|-----------------------------------------------------------------------------------------------------------------------|
| `'0'`  | Explicit data accesses at EL1, and stage 1 translation table walks in the EL1&0 translation regime are little-endian. |
| `'1'`  | Explicit data accesses at EL1, and stage 1 translation table walks in the EL1&0 translation regime are big-endian.    |

The EE bit is permitted to be cached in a TLB.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on the PE.

The reset behavior of this field is:

- On a Warm reset, this field resets to an <span class="small">IMPLEMENTATION DEFINED</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.EE == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_ee_reserved">When FEAT_BigEnd is implemented:</span>  
Explicit data accesses at EL1, and stage 1 translation table walks in the EL1&0 translation regime are big-endian.

Reserved, <span class="small">RES1</span>.

<span id="field_AArch64_SCTLR_EL1_fieldset_0_EE_Reserved">Otherwise:</span>  
Explicit data accesses at EL1, and stage 1 translation table walks in the EL1&0 translation regime are little-endian.

Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_e0e">E0E, bit \[24\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_e0e_e0e">When FEAT_MixedEndEL0 is implemented:</span>  
Endianness of data accesses at EL0.

| **E0E** | **Meaning**                                      |
|---------|--------------------------------------------------|
| `'0'`   | Explicit data accesses at EL0 are little-endian. |
| `'1'`   | Explicit data accesses at EL0 are big-endian.    |

This bit has no effect on the endianness of Explicit Memory Effects generated by unprivileged memory access instructions executed at EL1.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on execution at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.E0E == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_e0e_reserved">When FEAT_BigEndEL0 is implemented:</span>  
Explicit data accesses at EL0 are big-endian.

Reserved, <span class="small">RES1</span>.

<span id="field_AArch64_SCTLR_EL1_fieldset_0_E0E_Reserved">Otherwise:</span>  
Explicit data accesses at EL0 are little-endian.

Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_span">SPAN, bit \[23\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_span_span">When FEAT_PAN is implemented:</span>  
Set Privileged Access Never, on taking an exception to EL1.

| **SPAN** | **Meaning**                                                              |
|----------|--------------------------------------------------------------------------|
| `'0'`    | PSTATE.PAN is set to 1 on taking an exception to EL1.                    |
| `'1'`    | The value of PSTATE.PAN is left unchanged on taking an exception to EL1. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.SPAN == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_span_reserved">Otherwise:</span>  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_eis">EIS, bit \[22\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_eis_eis">When FEAT_ExS is implemented:</span>  
Exception Entry is a context synchronization event.

| **EIS** | **Meaning**                                                               |
|---------|---------------------------------------------------------------------------|
| `'0'`   | The taking of an exception to EL1 is not a context synchronization event. |
| `'1'`   | The taking of an exception to EL1 is a context synchronization event.     |

If SCTLR_EL1.EIS is 0:

- Indirect writes to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-44-ESR-EL1--Exception-Syndrome-Register--EL1-?lang=en#reg_aarch64_esr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-44-ESR-EL1--Exception-Syndrome-Register--EL1-?lang=en#reg_aarch64_esr_el1">ESR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-47-FAR-EL1--Fault-Address-Register--EL1-?lang=en#reg_aarch64_far_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-47-FAR-EL1--Fault-Address-Register--EL1-?lang=en#reg_aarch64_far_el1">FAR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-21-SPSR-EL1--Saved-Program-Status-Register--EL1-?lang=en#reg_aarch64_spsr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-21-SPSR-EL1--Saved-Program-Status-Register--EL1-?lang=en#reg_aarch64_spsr_el1">SPSR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-5-ELR-EL1--Exception-Link-Register--EL1-?lang=en#reg_aarch64_elr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-5-ELR-EL1--Exception-Link-Register--EL1-?lang=en#reg_aarch64_elr_el1">ELR_EL1</a> are synchronized on exception entry to EL1, so that a direct read of the register after exception entry sees the indirectly written value caused by the exception entry.
- Memory transactions, including instruction fetches, from an Exception level always use the translation resources associated with that translation regime.
- Exception Catch debug events are synchronous debug events.
- DCPS\* and DRPS instructions are context synchronization events.
- Some exception entries reported are not considered IFBEs per the memory model.

The following are not affected by the value of SCTLR_EL1.EIS:

- Changes to the PSTATE information on entry to EL1.
- Behavior of accessing the banked copies of the stack pointer using the SP register name for loads, stores and data processing instructions.
- The memory model requirement for exception entry to generate an Instruction Fetch Barrier Effect for some exception entries. See <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#beiciieg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model/-B2-3-1-Basic-definitions?lang=en#beiciieg">Basic definitions</a> for the list of exception entries.
- Exit from Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.EIS == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_eis_reserved">Otherwise:</span>  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_iesb">IESB, bit \[21\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_iesb_iesb">When FEAT_IESB is implemented:</span>  
Implicit Error Synchronization event enable. Possible values are:

<table>
<thead>
<tr class="header">
<th><strong>IESB</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>Disabled.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>An implicit error synchronization event is added:</p>
<ul>
<li>At each exception taken to EL1.</li>
<li>Before the operational pseudocode of each Exception Return instruction executed at EL1.</li>
</ul></td>
</tr>
</tbody>
</table>

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_doublefault2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_doublefault2">FEAT_DoubleFault2</a> is implemented, the PE is in Non-debug state, and the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1">SCTLR2_EL1</a>.NMEA is 1, then SCTLR_EL1.IESB is ignored and the PE behaves as if SCTLR_EL1.IESB is 1 for all purposes other than direct read of the register.

The value of this field is ignored in Debug state and treated as zero.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.IESB == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_iesb_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_tscxt">TSCXT, bit \[20\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_tscxt_tscxt">When FEAT_CSV2_2 is implemented or FEAT_CSV2_1p2 is implemented:</span>  
Trap EL0 Access to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-185-SCXTNUM-EL0--EL0-Read-Write-Software-Context-Number?lang=en#reg_aarch64_scxtnum_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-185-SCXTNUM-EL0--EL0-Read-Write-Software-Context-Number?lang=en#reg_aarch64_scxtnum_el0">SCXTNUM_EL0</a> register, when EL0 is using AArch64.

<table>
<thead>
<tr class="header">
<th><strong>TSCXT</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>EL0 access to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-185-SCXTNUM-EL0--EL0-Read-Write-Software-Context-Number?lang=en#reg_aarch64_scxtnum_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-185-SCXTNUM-EL0--EL0-Read-Write-Software-Context-Number?lang=en#reg_aarch64_scxtnum_el0">SCXTNUM_EL0</a> is not disabled by this mechanism.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>EL0 access to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-185-SCXTNUM-EL0--EL0-Read-Write-Software-Context-Number?lang=en#reg_aarch64_scxtnum_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-185-SCXTNUM-EL0--EL0-Read-Write-Software-Context-Number?lang=en#reg_aarch64_scxtnum_el0">SCXTNUM_EL0</a> is disabled, causing an exception to EL1, or to EL2 when it is implemented and enabled for the current Security state and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1.</p>
<p>The value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-185-SCXTNUM-EL0--EL0-Read-Write-Software-Context-Number?lang=en#reg_aarch64_scxtnum_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-185-SCXTNUM-EL0--EL0-Read-Write-Software-Context-Number?lang=en#reg_aarch64_scxtnum_el0">SCXTNUM_EL0</a> is treated as 0.</p></td>
</tr>
</tbody>
</table>

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on execution at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.TSCXT == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_tscxt_reserved">Otherwise:</span>  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="field_aarch64_sctlr_el1_fieldset_0_wxn">WXN, bit \[19\]</span>  
Write permission implies XN (Execute-never). For the EL1&0 translation regime, this bit can restrict execute permissions on writable pages.

| **WXN** | **Meaning**                                                                                                                                                |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | This control has no effect on memory access permissions.                                                                                                   |
| `'1'`   | In the EL1&0 translation regime, any region of memory that is writable at EL1 is XN at EL1, and any region of memory that is writable at EL0 is XN at EL0. |

This bit applies only when SCTLR_EL1.M bit is set.

The WXN bit is permitted to be cached in a TLB.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on the PE.

This field is <span class="small">RES0</span> if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-196-TCR2-EL1--Extended-Translation-Control-Register--EL1-?lang=en#reg_aarch64_tcr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-196-TCR2-EL1--Extended-Translation-Control-Register--EL1-?lang=en#reg_aarch64_tcr2_el1">TCR2_EL1</a>.PIE is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.WXN == `'1'`.

<!-- -->

<span id="field_aarch64_sctlr_el1_fieldset_0_ntwe">nTWE, bit \[18\]</span>  
Traps EL0 execution of WFE instructions to EL1, or to EL2 when it is implemented and enabled for the current Security state and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1, from both Execution states, reported using EC syndrome value `0x01`.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_wfxt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_wfxt">FEAT_WFxT</a> is implemented, this trap also applies to the WFET instruction.

| **nTWE** | **Meaning**                                                                                                                                   |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | Any attempt to execute a WFE instruction at EL0 is trapped, if the instruction would otherwise have caused the PE to enter a low-power state. |
| `'1'`    | This control does not cause any instructions to be trapped.                                                                                   |

In AArch32 state, the attempted execution of a conditional WFE instruction is only trapped if the instruction passes its condition code check.

> #### Note
>
> Since a WFE or WFI can complete at any time, even without a Wakeup event, the traps on WFE of WFI are not guaranteed to be taken, even if the WFE or WFI is executed when there is no Wakeup event. The only guarantee is that if the instruction does not complete in finite time in the absence of a Wakeup event, the trap will be taken.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on execution at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.nTWE == `'1'`.

<!-- -->

<span id="field_AArch64_SCTLR_EL1_fieldset_0_Reserved">Bit \[17\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_sctlr_el1_fieldset_0_ntwi">nTWI, bit \[16\]</span>  
Traps EL0 execution of WFI instructions to EL1, or to EL2 when it is implemented and enabled for the current Security state and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1, from both Execution states, reported using EC syndrome value `0x01`.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_wfxt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_wfxt">FEAT_WFxT</a> is implemented, this trap also applies to the WFIT instruction.

| **nTWI** | **Meaning**                                                                                                                                   |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | Any attempt to execute a WFI instruction at EL0 is trapped, if the instruction would otherwise have caused the PE to enter a low-power state. |
| `'1'`    | This control does not cause any instructions to be trapped.                                                                                   |

In AArch32 state, the attempted execution of a conditional WFI instruction is only trapped if the instruction passes its condition code check.

> #### Note
>
> Since a WFE or WFI can complete at any time, even without a Wakeup event, the traps on WFE of WFI are not guaranteed to be taken, even if the WFE or WFI is executed when there is no Wakeup event. The only guarantee is that if the instruction does not complete in finite time in the absence of a Wakeup event, the trap will be taken.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on execution at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.nTWI == `'1'`.

<!-- -->

<span id="field_aarch64_sctlr_el1_fieldset_0_uct">UCT, bit \[15\]</span>  
Traps EL0 accesses to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a> to EL1, or to EL2 when it is implemented and enabled for the current Security state and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1, from AArch64 state only, reported using EC syndrome value `0x18`.

| **UCT** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Accesses to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a> from EL0 using AArch64 are trapped. |
| `'1'`   | This control does not cause any instructions to be trapped.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on execution at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.UCT == `'1'`.

<!-- -->

<span id="field_aarch64_sctlr_el1_fieldset_0_dze">DZE, bit \[14\]</span>  
Traps EL0 execution of the following instructions to EL1, or to EL2 when it is implemented and enabled for the current Security state and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1, from AArch64 state only, reported using EC syndrome value `0x18`:

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-40-DC-ZVA--Data-Cache-Zero-by-VA?lang=en#reg_aarch64_dc_zva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-40-DC-ZVA--Data-Cache-Zero-by-VA?lang=en#reg_aarch64_dc_zva">DC ZVA</a>.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte">FEAT_MTE</a> is implemented, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-31-DC-GVA--Data-Cache-set-Allocation-Tag-by-VA?lang=en#reg_aarch64_dc_gva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-31-DC-GVA--Data-Cache-set-Allocation-Tag-by-VA?lang=en#reg_aarch64_dc_gva">DC GVA</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-32-DC-GZVA--Data-Cache-set-Allocation-Tags-and-Zero-by-VA?lang=en#reg_aarch64_dc_gzva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-32-DC-GZVA--Data-Cache-set-Allocation-Tags-and-Zero-by-VA?lang=en#reg_aarch64_dc_gzva">DC GZVA</a>.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_mtetc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_mtetc">FEAT_MTETC</a> is implemented, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-30-DC-GBVA--Data-Cache-set-Allocation-Tag-block-by-VA?lang=en#reg_aarch64_dc_gbva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-30-DC-GBVA--Data-Cache-set-Allocation-Tag-block-by-VA?lang=en#reg_aarch64_dc_gbva">DC GBVA</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-39-DC-ZGBVA--Data-Cache-Zero-Allocation-tag-block-by-VA?lang=en#reg_aarch64_dc_zgbva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-39-DC-ZGBVA--Data-Cache-Zero-Allocation-tag-block-by-VA?lang=en#reg_aarch64_dc_zgbva">DC ZGBVA</a>.

<table>
<thead>
<tr class="header">
<th><strong>DZE</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>Any attempt to execute an instruction that this trap applies to at EL0 using AArch64 is trapped.</p>
<p>Reading <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-43-DCZID-EL0--Data-Cache-Zero-ID-Register?lang=en#reg_aarch64_dczid_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-43-DCZID-EL0--Data-Cache-Zero-ID-Register?lang=en#reg_aarch64_dczid_el0">DCZID_EL0</a>.DZP from EL0 returns 1, indicating that the instructions this trap applies to are not supported.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>This control does not cause any instructions to be trapped.</p></td>
</tr>
</tbody>
</table>

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on execution at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.DZE == `'1'`.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_endb">EnDB, bit \[13\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_endb_endb">When FEAT_PAuth_EnhCtl is implemented:</span>  
Controls enabling of pointer authentication of data addresses, using the APDBKey_EL1 key, at EL1 and at EL0 in the EL1&0 translation regime.

<table>
<thead>
<tr class="header">
<th><strong>EnDB</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>For execution at EL1, pointer authentication of data addresses using the APDBKey_EL1 key, is not enabled.</p>
<p>For execution at EL0 in the EL1&amp;0 translation regime, pointer authentication of data addresses using the APDBKey_EL1 key, is controlled by a combination of this field and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1">SCTLR2_EL1</a>.EnDB2.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>For execution at EL1, pointer authentication of data addresses using the APDBKey_EL1 key, is enabled.</p>
<p>For execution at EL0 in the EL1&amp;0 translation regime, pointer authentication of data addresses using the APDBKey_EL1 key, is controlled by a combination of this field and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-176-SCTLR2-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr2_el1">SCTLR2_EL1</a>.EnDB2.</p></td>
</tr>
</tbody>
</table>

> #### Note
>
> This field controls the behavior of the `AddPACDB()` and `AuthDB()` pseudocode functions. When pointer authentication is enabled, `AddPACDB()` returns a copy of a pointer to which a pointer authentication code has been added, and `AuthDB()` returns an authenticated copy of a pointer. When pointer authentication is disabled, both of these functions are NOP.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.EnDB == `'1'`.

<span id="field_AArch64_SCTLR_EL1_fieldset_0_EnDB_EnDB">When FEAT_PAuth is implemented:</span>  
Controls enabling of pointer authentication of data addresses, using the APDBKey_EL1 key, at EL1 and at EL0 in the EL1&0 translation regime.

| **EnDB** | **Meaning**                                                                                                                            |
|----------|----------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | Pointer authentication of data addresses at EL1 and at EL0 in the EL1&0 translation regime, using the APDBKey_EL1 key, is not enabled. |
| `'1'`    | Pointer authentication of data addresses at EL1 and at EL0 in the EL1&0 translation regime, using the APDBKey_EL1 key, is enabled.     |

> #### Note
>
> This field controls the behavior of the `AddPACDB()` and `AuthDB()` pseudocode functions. When pointer authentication is enabled, `AddPACDB()` returns a copy of a pointer to which a pointer authentication code has been added, and `AuthDB()` returns an authenticated copy of a pointer. When pointer authentication is disabled, both of these functions are NOP.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.EnDB == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_endb_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_sctlr_el1_fieldset_0_i">I, bit \[12\]</span>  
Stage 1 instruction access Cacheability control, for accesses at EL0 and EL1:

<table>
<thead>
<tr class="header">
<th><strong>I</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>All instruction access to Stage 1 Normal memory from EL0 and EL1 are Stage 1 Non-cacheable.</p>
<p>If the value of SCTLR_EL1.M is 0, instruction accesses from stage 1 of the EL1&amp;0 translation regime are to Normal, Outer Shareable, Inner Non-cacheable, Outer Non-cacheable memory.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>This control has no effect on the Stage 1 Cacheability of instruction access to Stage 1 Normal memory from EL0 and EL1.</p>
<p>If the value of SCTLR_EL1.M is 0, instruction accesses from stage 1 of the EL1&amp;0 translation regime are to Normal, Outer Shareable, Inner Write-Through, Outer Write-Through memory.</p></td>
</tr>
</tbody>
</table>

When the value of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.DC bit is 1, then instruction access to Normal memory from EL0 and EL1 are Cacheable regardless of the value of the SCTLR_EL1.I bit.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on the PE.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.I == `'1'`.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_eos">EOS, bit \[11\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_eos_eos">When FEAT_ExS is implemented:</span>  
Exception Exit is a context synchronization event.

| **EOS** | **Meaning**                                                         |
|---------|---------------------------------------------------------------------|
| `'0'`   | An exception return from EL1 is not a context synchronization event |
| `'1'`   | An exception return from EL1 is a context synchronization event     |

If SCTLR_EL1.EOS is set to 0:

- Memory transactions, including instruction fetches, from an Exception level always use the translation resources associated with that translation regime.
- Exception Catch debug events are synchronous debug events.
- DCPS\* and DRPS instructions are context synchronization events.

The following are not affected by the value of SCTLR_EL1.EOS:

- The indirect write of the PSTATE and PC values from <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-21-SPSR-EL1--Saved-Program-Status-Register--EL1-?lang=en#reg_aarch64_spsr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-21-SPSR-EL1--Saved-Program-Status-Register--EL1-?lang=en#reg_aarch64_spsr_el1">SPSR_EL1</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-5-ELR-EL1--Exception-Link-Register--EL1-?lang=en#reg_aarch64_elr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-5-ELR-EL1--Exception-Link-Register--EL1-?lang=en#reg_aarch64_elr_el1">ELR_EL1</a> on exception return is synchronized.
- Behavior of accessing the banked copies of the stack pointer using the SP register name for loads, stores and data processing instructions.
- Exit from Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.EOS == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_eos_reserved">Otherwise:</span>  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_enrctx">EnRCTX, bit \[10\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_enrctx_enrctx">When FEAT_SPECRES is implemented:</span>  
Enable EL0 access to the following System instructions:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-26-CFPRCTX--Control-Flow-Prediction-Restriction-by-Context?lang=en#reg_aarch32_cfprctx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-26-CFPRCTX--Control-Flow-Prediction-Restriction-by-Context?lang=en#reg_aarch32_cfprctx">CFPRCTX</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-51-DVPRCTX--Data-Value-Prediction-Restriction-by-Context?lang=en#reg_aarch32_dvprctx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-51-DVPRCTX--Data-Value-Prediction-Restriction-by-Context?lang=en#reg_aarch32_dvprctx">DVPRCTX</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-35-CPPRCTX--Cache-Prefetch-Prediction-Restriction-by-Context?lang=en#reg_aarch32_cpprctx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-35-CPPRCTX--Cache-Prefetch-Prediction-Restriction-by-Context?lang=en#reg_aarch32_cpprctx">CPPRCTX</a> instructions.
- If FEAT_SPECRES2 is implemented, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-29-COSPRCTX--Clear-Other-Speculative-Prediction-Restriction-by-Context?lang=en#reg_aarch32_cosprctx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-29-COSPRCTX--Clear-Other-Speculative-Prediction-Restriction-by-Context?lang=en#reg_aarch32_cosprctx">COSPRCTX</a>.
- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-6-A64-System-instructions-for-prediction-restriction/-C5-6-1-CFP-RCTX--Control-Flow-Prediction-Restriction-by-Context?lang=en#reg_aarch64_cfp_rctx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-6-A64-System-instructions-for-prediction-restriction/-C5-6-1-CFP-RCTX--Control-Flow-Prediction-Restriction-by-Context?lang=en#reg_aarch64_cfp_rctx">CFP RCTX</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-6-A64-System-instructions-for-prediction-restriction/-C5-6-4-DVP-RCTX--Data-Value-Prediction-Restriction-by-Context?lang=en#reg_aarch64_dvp_rctx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-6-A64-System-instructions-for-prediction-restriction/-C5-6-4-DVP-RCTX--Data-Value-Prediction-Restriction-by-Context?lang=en#reg_aarch64_dvp_rctx">DVP RCTX</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-6-A64-System-instructions-for-prediction-restriction/-C5-6-3-CPP-RCTX--Cache-Prefetch-Prediction-Restriction-by-Context?lang=en#reg_aarch64_cpp_rctx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-6-A64-System-instructions-for-prediction-restriction/-C5-6-3-CPP-RCTX--Cache-Prefetch-Prediction-Restriction-by-Context?lang=en#reg_aarch64_cpp_rctx">CPP RCTX</a> instructions.
- If FEAT_SPECRES2 is implemented, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-6-A64-System-instructions-for-prediction-restriction/-C5-6-2-COSP-RCTX--Clear-Other-Speculative-Prediction-Restriction-by-Context?lang=en#reg_aarch64_cosp_rctx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-6-A64-System-instructions-for-prediction-restriction/-C5-6-2-COSP-RCTX--Clear-Other-Speculative-Prediction-Restriction-by-Context?lang=en#reg_aarch64_cosp_rctx">COSP RCTX</a>.

| **EnRCTX** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | EL0 access to these instructions is disabled, and these instructions are trapped to EL1, or to EL2 when it is implemented and enabled for the current Security state and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1. |
| `'1'`      | EL0 access to these instructions is enabled.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on execution at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.EnRCTX == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_enrctx_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_sctlr_el1_fieldset_0_uma">UMA, bit \[9\]</span>  
User Mask Access. Traps EL0 execution of MSR and MRS instructions that access the PSTATE.{D, A, I, F} masks to EL1, or to EL2 when it is implemented and enabled for the current Security state and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1, from AArch64 state only, reported using EC syndrome value `0x18`.

| **UMA** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Any attempt at EL0 using AArch64 to execute an `MRS`, `MSR(register)`, or `MSR(immediate)` instruction that accesses the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-3-DAIF--Interrupt-Mask-Bits?lang=en#reg_aarch64_daif" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-3-DAIF--Interrupt-Mask-Bits?lang=en#reg_aarch64_daif">DAIF</a> is trapped. |
| `'1'`   | This control does not cause any instructions to be trapped.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, the value of this bit is treated as 0 for all purposes other than reading the value of the register.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.UMA == `'1'`.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_sed">SED, bit \[8\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_sed_sed">When FEAT_AA32EL0 is implemented:</span>  
SETEND instruction disable. Disables SETEND instructions at EL0 using AArch32.

| **SED** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | SETEND instruction execution is enabled at EL0 using AArch32.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `'1'`   | SETEND instructions are <span class="small">UNDEFINED</span> at EL0 using AArch32 and any attempt at EL0 to access a SETEND instruction generates an exception to EL1, or to EL2 when it is implemented and enabled for the current Security state and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1, reported using EC syndrome value `0x00`. |

If the implementation does not support mixed-endian operation at any Exception level, this bit is <span class="small">RES1</span>.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on execution at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.SED == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_sed_reserved">Otherwise:</span>  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_itd">ITD, bit \[7\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_itd_itd">When FEAT_AA32EL0 is implemented:</span>  
IT Disable. Disables some uses of IT instructions at EL0 using AArch32.

<table>
<thead>
<tr class="header">
<th><strong>ITD</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>All IT instruction functionality is enabled at EL0 using AArch32.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Any attempt at EL0 using AArch32 to execute any of the following is <span class="small">UNDEFINED</span> and generates an exception, reported using EC syndrome value <code>0x00</code>, to EL1 or to EL2 when it is implemented and enabled for the current Security state and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1:</p>
<ul>
<li><p>All encodings of the IT instruction with hw1[3:0]!=1000.</p></li>
<li><p>All encodings of the subsequent instruction with the following values for hw1:</p>
<ul>
<li><p><code>'11xxxxxxxxxxxxxx'</code>: All 32-bit instructions, and the 16-bit instructions B, UDF, SVC, LDM, and STM.</p></li>
<li><p><code>'1011xxxxxxxxxxxx'</code>: All instructions in <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-4-Miscellaneous-16-bit-instructions?lang=en#t32_encoding_index_misc16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-4-Miscellaneous-16-bit-instructions?lang=en#t32_encoding_index_misc16">‘Miscellaneous 16-bit instructions’</a>.</p></li>
<li><p><code>'10100xxxxxxxxxxx'</code>: ADD Rd, PC, #imm</p></li>
<li><p><code>'01001xxxxxxxxxxx'</code>: LDR Rd, [PC, #imm]</p></li>
<li><p><code>'0100x1xxx1111xxx'</code>: ADD Rdn, PC; CMP Rn, PC; MOV Rd, PC; BX PC; BLX PC.</p></li>
<li><p><code>'010001xx1xxxx111'</code>: ADD PC, Rm; CMP PC, Rm; MOV PC, Rm. This pattern also covers unpredictable cases with BLX Rn.</p></li>
</ul></li>
</ul>
<p>These instructions are always <span class="small">UNDEFINED</span>, regardless of whether they would pass or fail the condition code check that applies to them as a result of being in an IT block.</p>
<p>It is <span class="small">IMPLEMENTATION DEFINED</span> whether the IT instruction is treated as:</p>
<ul>
<li><p>A 16-bit instruction, that can only be followed by another 16-bit instruction.</p></li>
<li><p>The first half of a 32-bit instruction.</p></li>
</ul>
<p>This means that, for the situations that are <span class="small">UNDEFINED</span>, either the second 16-bit instruction or the 32-bit instruction is <span class="small">UNDEFINED</span>.</p>
<p>An implementation might vary dynamically as to whether IT is treated as a 16-bit instruction or the first half of a 32-bit instruction.</p></td>
</tr>
</tbody>
</table>

If an instruction in an active IT block that would be disabled by this field sets this field to 1, then behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span>. For more information, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-4-Process-state--PSTATE?lang=en#cjahcdba" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-4-Process-state--PSTATE?lang=en#cjahcdba">‘Changes to an ITD control by an instruction in an IT block’</a>.

ITD is optional, but if it is implemented in the SCTLR_EL1, then it must also be implemented in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2">SCTLR_EL2</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-73-HSCTLR--Hyp-System-Control-Register?lang=en#reg_aarch32_hsctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-73-HSCTLR--Hyp-System-Control-Register?lang=en#reg_aarch32_hsctlr">HSCTLR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr">SCTLR</a>.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on execution at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When an implementation does not implement ITD, access to this field is RAZ/WI.
- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.ITD == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_itd_reserved">Otherwise:</span>  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_naa">nAA, bit \[6\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_naa_naa">When FEAT_LSE2 is implemented:</span>  
Non-aligned access. This bit controls generation of Alignment faults at EL1 and EL0 under certain conditions.

The following instructions generate an Alignment fault if all bytes being accessed are not within a single naturally aligned 16-byte quantity, for access:

- `LDAPR`, `LDAPRH`, `LDAPUR`, `LDAPURH`, `LDAPURSH`, `LDAPURSW`, `LDAR`, `LDARH`, `LDLAR`, `LDLARH`.
- `STLLR`, `STLLRH`, `STLR`, `STLRH`, `STLUR`, and `STLURH`.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_lrcpc3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_lrcpc3">FEAT_LRCPC3</a> is implemented, the post index versions of `LDAPR` and the pre index versions of `STLR`.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_lrcpc3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_lrcpc3">FEAT_LRCPC3</a> and Advanced SIMD and floating-point instructions are implemented, `LDAPUR` (SIMD&FP), `LDAP1` (SIMD&FP), `STLUR` (SIMD&FP), and `STL1` (SIMD&FP).
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lscp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lscp">FEAT_LSCP</a> is implemented, `LDAP`, `LDAPP`, and `STLP`.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_lrcpc3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_lrcpc3">FEAT_LRCPC3</a> is implemented, the following instructions generate an Alignment fault if all bytes being accessed for a single register are not within a single naturally aligned 16-byte quantity, for access:

- `LDIAPP`, `STILP`.

| **nAA** | **Meaning**                                                                   |
|---------|-------------------------------------------------------------------------------|
| `'0'`   | Unaligned accesses by the specified instructions generate an Alignment fault. |
| `'1'`   | This control does not generate Alignment faults.                              |

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on execution at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.nAA == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_naa_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_sctlr_el1_fieldset_0_cp15ben">CP15BEN, bit \[5\]</span>  
<span id="field_aarch64_sctlr_el1_fieldset_0_cp15ben_cp15ben">When FEAT_AA32EL0 is implemented:</span>  
System instruction memory barrier enable. Enables accesses to the DMB, DSB, and ISB System instructions in the (coproc==`'1111'`) encoding space from EL0:

| **CP15BEN** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`       | EL0 using AArch32: EL0 execution of the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-30-CP15DMB--Data-Memory-Barrier-System-instruction?lang=en#reg_aarch32_cp15dmb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-30-CP15DMB--Data-Memory-Barrier-System-instruction?lang=en#reg_aarch32_cp15dmb">CP15DMB</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-31-CP15DSB--Data-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-31-CP15DSB--Data-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15dsb">CP15DSB</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-32-CP15ISB--Instruction-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15isb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-32-CP15ISB--Instruction-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15isb">CP15ISB</a> instructions is <span class="small">UNDEFINED</span> and generates an exception to EL1, or to EL2 when it is implemented and enabled for the current Security state and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1. The exception is reported using EC syndrome value `0x00`. |
| `'1'`       | EL0 using AArch32: EL0 execution of the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-30-CP15DMB--Data-Memory-Barrier-System-instruction?lang=en#reg_aarch32_cp15dmb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-30-CP15DMB--Data-Memory-Barrier-System-instruction?lang=en#reg_aarch32_cp15dmb">CP15DMB</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-31-CP15DSB--Data-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-31-CP15DSB--Data-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15dsb">CP15DSB</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-32-CP15ISB--Instruction-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15isb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-32-CP15ISB--Instruction-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15isb">CP15ISB</a> instructions is enabled.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |

CP15BEN is optional, but if it is implemented in the SCTLR_EL1, then it must also be implemented in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2">SCTLR_EL2</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-73-HSCTLR--Hyp-System-Control-Register?lang=en#reg_aarch32_hsctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-73-HSCTLR--Hyp-System-Control-Register?lang=en#reg_aarch32_hsctlr">HSCTLR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr">SCTLR</a>.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on execution at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When an implementation does not implement CP15BEN, access to this field is RAO/WI.
- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.CP15BEN == `'1'`.

<span id="field_aarch64_sctlr_el1_fieldset_0_cp15ben_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_sctlr_el1_fieldset_0_sa0">SA0, bit \[4\]</span>  
SP Alignment check enable for EL0. When set to 1, if a load or store instruction executed at EL0 uses the SP as the base address and the SP is not aligned to a 16-byte boundary, then an SP alignment fault exception is generated. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-10-Program-Counter-and-stack-pointer-alignment?lang=en#mdsec_sp_alignment_checking" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-10-Program-Counter-and-stack-pointer-alignment?lang=en#mdsec_sp_alignment_checking">‘SP alignment checking’</a>.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on execution at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.SA0 == `'1'`.

<!-- -->

<span id="field_aarch64_sctlr_el1_fieldset_0_sa">SA, bit \[3\]</span>  
SP Alignment check enable. When set to 1, if a load or store instruction executed at EL1 uses the SP as the base address and the SP is not aligned to a 16-byte boundary, then an SP alignment fault exception is generated. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-10-Program-Counter-and-stack-pointer-alignment?lang=en#mdsec_sp_alignment_checking" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-10-Program-Counter-and-stack-pointer-alignment?lang=en#mdsec_sp_alignment_checking">‘SP alignment checking’</a>.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on the PE.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.SA == `'1'`.

<!-- -->

<span id="field_aarch64_sctlr_el1_fieldset_0_c">C, bit \[2\]</span>  
Stage 1 Cacheability control, for data accesses.

<table>
<thead>
<tr class="header">
<th><strong>C</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>All data access to Stage 1 Normal memory from EL0 and EL1, and all Normal memory accesses from unified cache to the EL1&amp;0 Stage 1 translation tables, are treated as Stage 1 Non-cacheable.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>This control has no effect on the Stage 1 Cacheability of:</p>
<ul>
<li>Data access to Normal memory from EL0 and EL1.</li>
<li>Normal memory accesses to the EL1&amp;0 Stage 1 translation tables.</li>
</ul></td>
</tr>
</tbody>
</table>

When the Effective value of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.DC bit in the current Security state is 1, the PE ignores SCTLR_EL1.C. This means that EL0 and EL1 data accesses to Normal memory are Cacheable.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on the PE.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.C == `'1'`.

<!-- -->

<span id="field_aarch64_sctlr_el1_fieldset_0_a">A, bit \[1\]</span>  
Alignment check enable. This is the enable bit for Alignment fault checking at EL1 and EL0.

<table>
<thead>
<tr class="header">
<th><strong>A</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>Alignment fault checking is disabled when executing at EL1 or EL0.</p>
<p>Alignment checks on some instructions are not disabled by this control. For more information, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-8-Alignment-support/-B2-8-2-Alignment-of-data-accesses?lang=en#chdffegj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-8-Alignment-support/-B2-8-2-Alignment-of-data-accesses?lang=en#chdffegj">‘Alignment of data accesses’</a>.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Alignment fault checking is enabled when executing at EL1 or EL0.</p>
<p>All instructions that load or store one or more registers have an alignment check that the address being accessed is aligned to the size of the data element(s) being accessed. If this check fails it causes an Alignment fault, which is taken as a Data Abort exception.</p></td>
</tr>
</tbody>
</table>

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, the value of this bit is treated as 0 for all purposes other than reading the value of the register.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.A == `'1'`.

<!-- -->

<span id="field_aarch64_sctlr_el1_fieldset_0_m">M, bit \[0\]</span>  
MMU enable for EL1&0 stage 1 address translation.

<table>
<thead>
<tr class="header">
<th><strong>M</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>EL1&amp;0 stage 1 address translation disabled.</p>
<p>See the SCTLR_EL1.I field for the behavior of instruction accesses to Normal memory.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>EL1&amp;0 stage 1 address translation enabled.</p></td>
</tr>
</tbody>
</table>

If the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{DC, TGE} in the current Security state is not {0, 0}, then the PE behaves as if the value of the SCTLR_EL1.M field is 0 for all purposes other than returning the value of a direct read of the field.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this bit has no effect on the PE.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL1 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL1).
  - SCTLRMASK_EL1.M == `'1'`.

###### Accessing SCTLR_EL1

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, without explicit synchronization, accesses from EL3 using the accessor name `SCTLR_EL1` or `SCTLR_EL12` are not guaranteed to be ordered with respect to accesses using the other accessor name.

If FEAT_SRMASK is implemented, accesses to SCTLR_EL1 are masked by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-180-SCTLRMASK-EL1--System-Control-Masking-Register--EL1-?lang=en#reg_aarch64_sctlrmask_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-180-SCTLRMASK-EL1--System-Control-Masking-Register--EL1-?lang=en#reg_aarch64_sctlrmask_el1">SCTLRMASK_EL1</a>.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SCTLR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0001'` | `'0000'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TRVM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().SCTLR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            X{64}(t) = NVMem(0x110);
        else
            X{64}(t) = DirectReadSCTLR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            X{64}(t) = DirectReadSCTLR_EL2();
        else
            X{64}(t) = DirectReadSCTLR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadSCTLR_EL1();
    end;

###### `MSR SCTLR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0001'` | `'0000'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TVM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().SCTLR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            NVMem(0x110) = X{64}(t);
        else
            DirectWriteSCTLR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            DirectWriteSCTLR_EL2(X{64}(t));
        else
            DirectWriteSCTLR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteSCTLR_EL1(X{64}(t));
    end;

###### `When FEAT_VHE is implemented MRS <Xt>, SCTLR_EL12`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'0001'` | `'0000'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_VHE) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '101' then
            X{64}(t) = NVMem(0x110);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            X{64}(t) = DirectReadSCTLR_EL1();
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            X{64}(t) = DirectReadSCTLR_EL1();
        else
            Undefined();
        end;
    end;

###### `When FEAT_VHE is implemented MSR SCTLR_EL12, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'0001'` | `'0000'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_VHE) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '101' then
            NVMem(0x110) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            DirectWriteSCTLR_EL1(X{64}(t));
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            DirectWriteSCTLR_EL1(X{64}(t));
        else
            Undefined();
        end;
    end;

###### `When FEAT_SRMASK is implemented MRS <Xt>, SCTLRALIAS_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0001'` | `'0100'` | `'110'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TRVM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HFGRTR2_EL2().nSCTLRALIAS_EL1 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            X{64}(t) = NVMem(0x110);
        else
            X{64}(t) = DirectReadSCTLR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            X{64}(t) = DirectReadSCTLR_EL2();
        else
            X{64}(t) = DirectReadSCTLR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadSCTLR_EL1();
    end;

###### `When FEAT_SRMASK is implemented MSR SCTLRALIAS_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0001'` | `'0100'` | `'110'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TVM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HFGWTR2_EL2().nSCTLRALIAS_EL1 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            NVMem(0x110) = X{64}(t);
        else
            DirectWriteSCTLR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            DirectWriteSCTLR_EL2(X{64}(t));
        else
            DirectWriteSCTLR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteSCTLR_EL1(X{64}(t));
    end;
