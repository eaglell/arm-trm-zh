##### ​G8.2.126
SCR, Secure Configuration Register

##### G8.2.126 SCR, Secure Configuration Register

The SCR characteristics are:

Purpose  
When EL3 is implemented and can use AArch32, defines the configuration of the current Security state. It specifies:

- The Security state, either Secure or Non-secure.
- What mode the PE branches to if an IRQ, FIQ, or External abort occurs.
- Whether the PSTATE.F or PSTATE.A bits can be modified when SCR.NS==1.

<!-- -->

Configuration  
This register is present only when FEAT_AA32EL3 is implemented. Otherwise, direct accesses to SCR are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
SCR is a 32-bit register.

###### Field descriptions

<div id="aarch32_scr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0b5?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0b5" />

</div>

<span id="field_aarch32_scr_fieldset_0_reserved">Bits \[31:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_scr_fieldset_0_terr">TERR, bit \[15\]</span>  
<span id="field_aarch32_scr_fieldset_0_terr_terr">When FEAT_RAS is implemented:</span>  
Trap Error record accesses. Generate a Monitor Trap exception on MRC, MCR, MRRC, or MCRR accesses to the following registers from modes other than Monitor mode, reported using EC syndrome values `0x03` and `0x04`:

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-2-ERRIDR--Error-Record-ID-Register?lang=en#reg_aarch32_erridr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-2-ERRIDR--Error-Record-ID-Register?lang=en#reg_aarch32_erridr">ERRIDR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-3-ERRSELR--Error-Record-Select-Register?lang=en#reg_aarch32_errselr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-3-ERRSELR--Error-Record-Select-Register?lang=en#reg_aarch32_errselr">ERRSELR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-4-ERXADDR--Selected-Error-Record-Address-Register?lang=en#reg_aarch32_erxaddr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-4-ERXADDR--Selected-Error-Record-Address-Register?lang=en#reg_aarch32_erxaddr">ERXADDR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-5-ERXADDR2--Selected-Error-Record-Address-Register-2?lang=en#reg_aarch32_erxaddr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-5-ERXADDR2--Selected-Error-Record-Address-Register-2?lang=en#reg_aarch32_erxaddr2">ERXADDR2</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-6-ERXCTLR--Selected-Error-Record-Control-Register?lang=en#reg_aarch32_erxctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-6-ERXCTLR--Selected-Error-Record-Control-Register?lang=en#reg_aarch32_erxctlr">ERXCTLR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-7-ERXCTLR2--Selected-Error-Record-Control-Register-2?lang=en#reg_aarch32_erxctlr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-7-ERXCTLR2--Selected-Error-Record-Control-Register-2?lang=en#reg_aarch32_erxctlr2">ERXCTLR2</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-8-ERXFR--Selected-Error-Record-Feature-Register?lang=en#reg_aarch32_erxfr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-8-ERXFR--Selected-Error-Record-Feature-Register?lang=en#reg_aarch32_erxfr">ERXFR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-9-ERXFR2--Selected-Error-Record-Feature-Register-2?lang=en#reg_aarch32_erxfr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-9-ERXFR2--Selected-Error-Record-Feature-Register-2?lang=en#reg_aarch32_erxfr2">ERXFR2</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-10-ERXMISC0--Selected-Error-Record-Miscellaneous-Register-0?lang=en#reg_aarch32_erxmisc0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-10-ERXMISC0--Selected-Error-Record-Miscellaneous-Register-0?lang=en#reg_aarch32_erxmisc0">ERXMISC0</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-11-ERXMISC1--Selected-Error-Record-Miscellaneous-Register-1?lang=en#reg_aarch32_erxmisc1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-11-ERXMISC1--Selected-Error-Record-Miscellaneous-Register-1?lang=en#reg_aarch32_erxmisc1">ERXMISC1</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-12-ERXMISC2--Selected-Error-Record-Miscellaneous-Register-2?lang=en#reg_aarch32_erxmisc2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-12-ERXMISC2--Selected-Error-Record-Miscellaneous-Register-2?lang=en#reg_aarch32_erxmisc2">ERXMISC2</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-13-ERXMISC3--Selected-Error-Record-Miscellaneous-Register-3?lang=en#reg_aarch32_erxmisc3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-13-ERXMISC3--Selected-Error-Record-Miscellaneous-Register-3?lang=en#reg_aarch32_erxmisc3">ERXMISC3</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-18-ERXSTATUS--Selected-Error-Record-Primary-Status-Register?lang=en#reg_aarch32_erxstatus" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-18-ERXSTATUS--Selected-Error-Record-Primary-Status-Register?lang=en#reg_aarch32_erxstatus">ERXSTATUS</a>. When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_rasv1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_rasv1p1">FEAT_RASv1p1</a> is implemented, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-14-ERXMISC4--Selected-Error-Record-Miscellaneous-Register-4?lang=en#reg_aarch32_erxmisc4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-14-ERXMISC4--Selected-Error-Record-Miscellaneous-Register-4?lang=en#reg_aarch32_erxmisc4">ERXMISC4</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-15-ERXMISC5--Selected-Error-Record-Miscellaneous-Register-5?lang=en#reg_aarch32_erxmisc5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-15-ERXMISC5--Selected-Error-Record-Miscellaneous-Register-5?lang=en#reg_aarch32_erxmisc5">ERXMISC5</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-16-ERXMISC6--Selected-Error-Record-Miscellaneous-Register-6?lang=en#reg_aarch32_erxmisc6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-16-ERXMISC6--Selected-Error-Record-Miscellaneous-Register-6?lang=en#reg_aarch32_erxmisc6">ERXMISC6</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-17-ERXMISC7--Selected-Error-Record-Miscellaneous-Register-7?lang=en#reg_aarch32_erxmisc7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-6-RAS-registers/-G8-6-17-ERXMISC7--Selected-Error-Record-Miscellaneous-Register-7?lang=en#reg_aarch32_erxmisc7">ERXMISC7</a>.

| **TERR** | **Meaning**                                                                                               |
|----------|-----------------------------------------------------------------------------------------------------------|
| `'0'`    | This control does not cause any instructions to be trapped.                                               |
| `'1'`    | Accesses to the specified registers from modes other than Monitor mode generate a Monitor Trap exception. |

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

<span id="field_aarch32_scr_fieldset_0_terr_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch32_SCR_fieldset_0_Reserved">Bit \[14\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_scr_fieldset_0_twe">TWE, bit \[13\]</span>  
Traps WFE instructions to Monitor mode.

<table>
<thead>
<tr class="header">
<th><strong>TWE</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>This control does not cause any instructions to be trapped.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Any attempt to execute a WFE instruction in any mode other than Monitor mode is trapped to Monitor mode, if the instruction would otherwise have caused the PE to enter a low-power state and the attempted execution does not generate an exception that is taken to EL1 or EL2 by <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr">SCTLR</a>.nTWE or <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.TWE.</p>
<p>Any exception that is taken to EL1 or to EL2 has priority over this trap.</p></td>
</tr>
</tbody>
</table>

The attempted execution of a conditional WFE instruction is only trapped if the instruction passes its condition code check.

> #### Note
>
> Since a WFE or WFI can complete at any time, even without a Wakeup event, the traps on WFE of WFI are not guaranteed to be taken, even if the WFE or WFI is executed when there is no Wakeup event. The only guarantee is that if the instruction does not complete in finite time in the absence of a Wakeup event, the trap will be taken.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

<!-- -->

<span id="field_aarch32_scr_fieldset_0_twi">TWI, bit \[12\]</span>  
Traps WFI instructions to Monitor mode.

<table>
<thead>
<tr class="header">
<th><strong>TWI</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>This control does not cause any instructions to be trapped.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Any attempt to execute a WFI instruction in any mode other than Monitor mode is trapped to Monitor mode, if the instruction would otherwise have caused the PE to enter a low-power state and the attempted execution does not generate an exception that is taken to EL1 or EL2 by <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr">SCTLR</a>.nTWI or <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.TWI.</p>
<p>Any exception that is taken to EL1 or to EL2 has priority over this trap.</p></td>
</tr>
</tbody>
</table>

The attempted execution of a conditional WFI instruction is only trapped if the instruction passes its condition code check.

> #### Note
>
> Since a WFE or WFI can complete at any time, even without a Wakeup event, the traps on WFE of WFI are not guaranteed to be taken, even if the WFE or WFI is executed when there is no Wakeup event. The only guarantee is that if the instruction does not complete in finite time in the absence of a Wakeup event, the trap will be taken.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

<!-- -->

Bits \[11:10\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_scr_fieldset_0_sif">SIF, bit \[9\]</span>  
Secure instruction fetch. When the PE is in Secure state, this bit disables instruction execution from Non-secure memory.

| **SIF** | **Meaning**                                                                 |
|---------|-----------------------------------------------------------------------------|
| `'0'`   | Secure state instruction execution from Non-secure memory is permitted.     |
| `'1'`   | Secure state instruction execution from Non-secure memory is not permitted. |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

<!-- -->

<span id="field_aarch32_scr_fieldset_0_hce">HCE, bit \[8\]</span>  
Hypervisor Call instruction enable. If EL2 is implemented, enables execution of HVC instructions at Non-secure EL1 and EL2.

<table>
<thead>
<tr class="header">
<th><strong>HCE</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>HVC instructions are:</p>
<ul>
<li><span class="small">UNDEFINED</span> at Non-secure EL1. The Undefined Instruction exception is taken from PL1 to PL1.</li>
<li><span class="small">UNPREDICTABLE</span> at EL2. Behavior is one of the following:
<ul>
<li>The instruction is <span class="small">UNDEFINED</span>.</li>
<li>The instruction executes as a NOP.</li>
</ul></li>
</ul></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>HVC instructions are enabled at Non-secure EL1 and EL2.</p></td>
</tr>
</tbody>
</table>

> #### Note
>
> HVC instructions are always <span class="small">UNDEFINED</span> at EL0 and in Secure state.

If EL2 is not implemented, this bit is <span class="small">RES0</span> and HVC is <span class="small">UNDEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

<!-- -->

<span id="field_aarch32_scr_fieldset_0_scd">SCD, bit \[7\]</span>  
Secure Monitor Call disable. Disables SMC instructions.

<table>
<thead>
<tr class="header">
<th><strong>SCD</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>SMC instructions are enabled.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>In Non-secure state, SMC instructions are <span class="small">UNDEFINED</span>. The Undefined Instruction exception is taken from the current Exception level to the current Exception level.</p>
<p>In Secure state, behavior is one of the following:</p>
<ul>
<li>The instruction is <span class="small">UNDEFINED</span>.</li>
<li>The instruction executes as a NOP.</li>
</ul></td>
</tr>
</tbody>
</table>

> #### Note
>
> SMC instructions are always <span class="small">UNDEFINED</span> at PL0.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

<!-- -->

<span id="field_aarch32_scr_fieldset_0_net">nET, bit \[6\]</span>  
Not Early Termination. This bit disables early termination.

| **nET** | **Meaning**                                                                                                                  |
|---------|------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Early termination permitted. Execution time of data operations can depend on the data values.                                |
| `'1'`   | Disable early termination. The number of cycles required for data operations is forced to be independent of the data values. |

This <span class="small">IMPLEMENTATION DEFINED</span> mechanism can disable data dependent timing optimizations from multiplies and data operations. It can provide system support against information leakage that might be exploited by timing correlation types of attack.

On implementations that do not support early termination or do not support disabling early termination, this bit is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

<!-- -->

<span id="field_aarch32_scr_fieldset_0_aw">AW, bit \[5\]</span>  
When the value of SCR.EA is 1 and the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.AMO is 0, this bit controls whether PSTATE.A masks an External abort taken from Non-secure state.

<table>
<thead>
<tr class="header">
<th><strong>AW</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>External aborts taken from Non-secure state are not masked by PSTATE.A, and are taken to EL3.</p>
<p>External aborts taken from Secure state are masked by PSTATE.A.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>External aborts taken from either Security state are masked by PSTATE.A. When PSTATE.A is 0, the abort is taken to EL3.</p></td>
</tr>
</tbody>
</table>

When SCR.EA is 0 or <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.AMO is 1, this bit has no effect.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

<!-- -->

<span id="field_aarch32_scr_fieldset_0_fw">FW, bit \[4\]</span>  
When the value of SCR.FIQ is 1 and the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.FMO is 0, this bit controls whether PSTATE.F masks an FIQ interrupt taken from Non-secure state.

<table>
<thead>
<tr class="header">
<th><strong>FW</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>An FIQ taken from Non-secure state is not masked by PSTATE.F, and is taken to EL3.</p>
<p>An FIQ taken from Secure state is masked by PSTATE.F.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>An FIQ taken from either Security state is masked by PSTATE.F. When PSTATE.F is 0, the FIQ is taken to EL3.</p></td>
</tr>
</tbody>
</table>

When SCR.FIQ is 0 or <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.FMO is 1, this bit has no effect.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

<!-- -->

<span id="field_aarch32_scr_fieldset_0_ea">EA, bit \[3\]</span>  
External Abort handler. This bit controls which mode takes External aborts and SError exceptions.

| **EA** | **Meaning**                            |
|--------|----------------------------------------|
| `'0'`  | External aborts taken to Abort mode.   |
| `'1'`  | External aborts taken to Monitor mode. |

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

<!-- -->

<span id="field_aarch32_scr_fieldset_0_fiq">FIQ, bit \[2\]</span>  
FIQ handler. This bit controls which mode takes FIQ exceptions.

| **FIQ** | **Meaning**                 |
|---------|-----------------------------|
| `'0'`   | FIQs taken to FIQ mode.     |
| `'1'`   | FIQs taken to Monitor mode. |

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

<!-- -->

<span id="field_aarch32_scr_fieldset_0_irq">IRQ, bit \[1\]</span>  
IRQ handler. This bit controls which mode takes IRQ exceptions.

| **IRQ** | **Meaning**                 |
|---------|-----------------------------|
| `'0'`   | IRQs taken to IRQ mode.     |
| `'1'`   | IRQs taken to Monitor mode. |

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

<!-- -->

<span id="field_aarch32_scr_fieldset_0_ns">NS, bit \[0\]</span>  
Non-secure bit. Except when the PE is in Monitor mode, this bit determines the Security state of the PE:

| **NS** | **Meaning**                |
|--------|----------------------------|
| `'0'`  | PE is in Secure state.     |
| `'1'`  | PE is in Non-secure state. |

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - PSTATE.M == M32_Svc.
  - HCR().TGE == `'1'`.
  - SCR().NS == `'0'`.

###### Accessing SCR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0001'` | `'0001'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL3) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsCurrentSecurityState(SS_Secure) then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && IsCurrentSecurityState(SS_Secure) then
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadSCR();
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0001'` | `'0001'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL3) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsCurrentSecurityState(SS_Secure) then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && IsCurrentSecurityState(SS_Secure) then
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        DirectWriteSCR(R(t));
    end;
