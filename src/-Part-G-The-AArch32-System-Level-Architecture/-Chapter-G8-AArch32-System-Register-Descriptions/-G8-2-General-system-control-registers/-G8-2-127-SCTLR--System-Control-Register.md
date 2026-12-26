##### ​G8.2.127
SCTLR, System Control Register

##### G8.2.127 SCTLR, System Control Register

The SCTLR characteristics are:

Purpose  
Provides the top-level control of the system, including its memory system.

<!-- -->

Configuration  
This register is banked between SCTLR and SCTLR_S and SCTLR_NS.

AArch32 System register SCTLR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1">SCTLR_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to SCTLR are <span class="small">UNDEFINED</span>.

Some bits in the register are read-only. These bits relate to non-configurable features of an implementation, and are provided for compatibility with previous versions of the architecture.

<!-- -->

Attributes  
SCTLR is a 32-bit register.

This register has the following instances:

- SCTLR, when EL3 is not implemented or FEAT_AA64 is implemented.
- SCTLR_S, when FEAT_AA32EL3 is implemented.
- SCTLR_NS, when FEAT_AA32EL3 is implemented.

###### Field descriptions

<div id="aarch32_sctlr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b30a?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b30a" />

</div>

<span id="fieldset_aarch32_sctlr_fieldset_0_dssbs">DSSBS, bit \[31\]</span>  
<span id="field_aarch32_sctlr_fieldset_0_dssbs_dssbs">When FEAT_SSBS is implemented:</span>  
Default PSTATE.SSBS value on Exception Entry. The defined values are:

| **DSSBS** | **Meaning**                                                                                |
|-----------|--------------------------------------------------------------------------------------------|
| `'0'`     | PSTATE.SSBS is set to 0 on an exception to any mode in this security state except Hyp mode |
| `'1'`     | PSTATE.SSBS is set to 1 on an exception to any mode in this security state except Hyp mode |

> #### Note
>
> When EL3 is implemented and is using AArch32, this bit is banked between the two Security states.

The reset behavior of this field is:

- On a Warm reset, this field resets to an <span class="small">IMPLEMENTATION DEFINED</span> value.

<span id="field_aarch32_sctlr_fieldset_0_dssbs_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_sctlr_fieldset_0_te">TE, bit \[30\]</span>  
T32 Exception Enable. This bit controls whether exceptions to an Exception level that is executing at PL1 are taken to A32 or T32 state:

| **TE** | **Meaning**                                      |
|--------|--------------------------------------------------|
| `'0'`  | Exceptions, including reset, taken to A32 state. |
| `'1'`  | Exceptions, including reset, taken to T32 state. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an <span class="small">IMPLEMENTATION DEFINED</span> value.

<!-- -->

<span id="field_aarch32_sctlr_fieldset_0_afe">AFE, bit \[29\]</span>  
Access Flag Enable. When using the Short-descriptor translation table format for the PL1&0 translation regime, this bit enables use of the AP\[0\] bit in the translation descriptors as the Access flag, and restricts access permissions in the translation descriptors to the simplified model.

| **AFE** | **Meaning**                                                                                                                                                   |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | In the Translation table descriptors, AP\[0\] is an access permissions bit. The full range of access permissions is supported. No Access flag is implemented. |
| `'1'`   | In the Translation table descriptors, AP\[0\] is the Access flag. Only the simplified model for access permissions is supported.                              |

When using the Long-descriptor translation table format, the VMSA behaves as if this bit is set to 1, regardless of the value of this bit.

The AFE bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="field_aarch32_sctlr_fieldset_0_tre">TRE, bit \[28\]</span>  
TEX remap enable. This bit enables remapping of the TEX\[2:1\] bits in the PL1&0 translation regime for use as two translation table bits that can be managed by the operating system. Enabling this remapping also changes the scheme used to describe the memory region attributes in the VMSA.

| **TRE** | **Meaning**                                                                                                                                                                                                |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | TEX remap disabled. TEX\[2:0\] are used, with the C and B bits, to describe the memory region attributes.                                                                                                  |
| `'1'`   | TEX remap enabled. TEX\[2:1\] are reassigned for use as bits managed by the operating system. The TEX\[0\], C, and B bits are used to describe the memory region attributes, with the MMU remap registers. |

When the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr">TTBCR</a>.EAE is 1, this bit is <span class="small">RES1</span>.

The TRE bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="field_aarch32_sctlr_fieldset_0_reserved">Bits \[27:26\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_sctlr_fieldset_0_ee">EE, bit \[25\]</span>  
The value of the PSTATE.E bit on branch to an exception vector or coming out of reset, and the endianness of stage 1 translation table walks in the PL1&0 translation regime.

| **EE** | **Meaning**                                                                                                                                                               |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | Little-endian. PSTATE.E is cleared to 0 on taking an exception or coming out of reset. Stage 1 translation table walks in the PL1&0 translation regime are little-endian. |
| `'1'`  | Big-endian. PSTATE.E is set to 1 on taking an exception or coming out of reset. Stage 1 translation table walks in the PL1&0 translation regime are big-endian.           |

If an implementation does not provide Big-endian support for data accesses at Exception levels higher than EL0, this bit is <span class="small">RES0</span>.

If an implementation does not provide Little-endian support for data accesses at Exception levels higher than EL0, this bit is <span class="small">RES1</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an <span class="small">IMPLEMENTATION DEFINED</span> value.

<!-- -->

<span id="field_AArch32_SCTLR_fieldset_0_Reserved">Bit \[24\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_sctlr_fieldset_0_span">SPAN, bit \[23\]</span>  
<span id="field_aarch32_sctlr_fieldset_0_span_span">When FEAT_PAN is implemented:</span>  
Set Privileged Access Never, on taking an exception to EL1 from either Secure or Non-secure state, or to EL3 from Secure state when EL3 is using AArch32.

<table>
<thead>
<tr class="header">
<th><strong>SPAN</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>PSTATE.PAN is set to 1 in the following situations:</p>
<ul>
<li>In Non-secure state, on taking an exception to EL1.</li>
<li>In Secure state, when EL3 is using AArch64, on taking an exception to EL1.</li>
<li>In Secure state, when EL3 is using AArch32, on taking an exception to EL3.</li>
</ul></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>The value of PSTATE.PAN is left unchanged on taking an exception to EL1.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_sctlr_fieldset_0_span_reserved">Otherwise:</span>  
Reserved, <span class="small">RES1</span>.

<!-- -->

Bit \[22\]  
Reserved, <span class="small">RES1</span>.

<!-- -->

Bit \[21\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_sctlr_fieldset_0_uwxn">UWXN, bit \[20\]</span>  
Unprivileged write permission implies PL1 XN (Execute-never). This bit can force all memory regions that are writable at PL0 to be treated as XN for accesses from software executing at PL1.

| **UWXN** | **Meaning**                                                                                  |
|----------|----------------------------------------------------------------------------------------------|
| `'0'`    | This control has no effect on memory access permissions.                                     |
| `'1'`    | Any region that is writable at PL0 forced to XN for accesses from software executing at PL1. |

The UWXN bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="field_aarch32_sctlr_fieldset_0_wxn">WXN, bit \[19\]</span>  
Write permission implies XN (Execute-never). For the PL1&0 translation regime, this bit can force all memory regions that are writable to be treated as XN.

| **WXN** | **Meaning**                                                                                                                     |
|---------|---------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | This control has no effect on memory access permissions.                                                                        |
| `'1'`   | Any region that is writable in the PL1&0 translation regime is forced to XN for accesses from software executing at PL1 or PL0. |

This bit applies only when SCTLR.M bit is set.

The WXN bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="field_aarch32_sctlr_fieldset_0_ntwe">nTWE, bit \[18\]</span>  
Traps EL0 execution of WFE instructions to Undefined mode.

| **nTWE** | **Meaning**                                                                                                                                                     |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | Any attempt to execute a WFE instruction at EL0 is trapped to Undefined mode, if the instruction would otherwise have caused the PE to enter a low-power state. |
| `'1'`    | This control does not cause any instructions to be trapped.                                                                                                     |

The attempted execution of a conditional WFE instruction is only trapped if the instruction passes its condition code check.

> #### Note
>
> Since a WFE or WFI can complete at any time, even without a Wakeup event, the traps on WFE of WFI are not guaranteed to be taken, even if the WFE or WFI is executed when there is no Wakeup event. The only guarantee is that if the instruction does not complete in finite time in the absence of a Wakeup event, the trap will be taken.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'1'`.

<!-- -->

Bit \[17\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_sctlr_fieldset_0_ntwi">nTWI, bit \[16\]</span>  
Traps EL0 execution of WFI instructions to Undefined mode.

| **nTWI** | **Meaning**                                                                                                                                                     |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | Any attempt to execute a WFI instruction at EL0 is trapped to Undefined mode, if the instruction would otherwise have caused the PE to enter a low-power state. |
| `'1'`    | This control does not cause any instructions to be trapped.                                                                                                     |

The attempted execution of a conditional WFI instruction is only trapped if the instruction passes its condition code check.

> #### Note
>
> Since a WFE or WFI can complete at any time, even without a Wakeup event, the traps on WFE of WFI are not guaranteed to be taken, even if the WFE or WFI is executed when there is no Wakeup event. The only guarantee is that if the instruction does not complete in finite time in the absence of a Wakeup event, the trap will be taken.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'1'`.

<!-- -->

Bits \[15:14\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_sctlr_fieldset_0_v">V, bit \[13\]</span>  
Vectors bit. This bit selects the base address of the exception vectors for exceptions taken to a PE mode other than Monitor mode or Hyp mode:

| **V** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'` | Normal exception vectors. Base address is held in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar">VBAR</a>. |
| `'1'` | High exception vectors (Hivecs), base address `0xFFFF0000`. This base address cannot be remapped.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

The reset behavior of this field is:

- On a Warm reset, this field resets to an <span class="small">IMPLEMENTATION DEFINED</span> value.

<!-- -->

<span id="field_aarch32_sctlr_fieldset_0_i">I, bit \[12\]</span>  
Instruction access Cacheability control, for accesses at EL1 and EL0:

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
<td><p>All instruction access to Normal memory from PL1 and PL0 are Non-cacheable for all levels of instruction and unified cache.</p>
<p>If the value of SCTLR.M is 0, instruction accesses from stage 1 of the PL1&amp;0 translation regime are to Normal, Outer Shareable, Inner Non-cacheable, Outer Non-cacheable memory.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>All instruction access to Normal memory from PL1 and PL0 can be cached at all levels of instruction and unified cache.</p>
<p>If the value of SCTLR.M is 0, instruction accesses from stage 1 of the PL1&amp;0 translation regime are to Normal, Outer Shareable, Inner Write-Through, Outer Write-Through memory.</p></td>
</tr>
</tbody>
</table>

Instruction accesses to Normal memory from EL1 and EL0 are Cacheable regardless of the value of the SCTLR.I bit if either:

- EL2 is using AArch32 and the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.DC is 1.
- EL2 is using AArch64 and the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.DC is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

Bit \[11\]  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="fieldset_aarch32_sctlr_fieldset_0_enrctx">EnRCTX, bit \[10\]</span>  
<span id="field_aarch32_sctlr_fieldset_0_enrctx_enrctx">When FEAT_SPECRES is implemented:</span>  
Enable EL0 access to the following System instructions:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-26-CFPRCTX--Control-Flow-Prediction-Restriction-by-Context?lang=en#reg_aarch32_cfprctx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-26-CFPRCTX--Control-Flow-Prediction-Restriction-by-Context?lang=en#reg_aarch32_cfprctx">CFPRCTX</a>.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-51-DVPRCTX--Data-Value-Prediction-Restriction-by-Context?lang=en#reg_aarch32_dvprctx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-51-DVPRCTX--Data-Value-Prediction-Restriction-by-Context?lang=en#reg_aarch32_dvprctx">DVPRCTX</a>.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-35-CPPRCTX--Cache-Prefetch-Prediction-Restriction-by-Context?lang=en#reg_aarch32_cpprctx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-35-CPPRCTX--Cache-Prefetch-Prediction-Restriction-by-Context?lang=en#reg_aarch32_cpprctx">CPPRCTX</a>.
- If FEAT_SPECRES2 is implemented, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-29-COSPRCTX--Clear-Other-Speculative-Prediction-Restriction-by-Context?lang=en#reg_aarch32_cosprctx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-29-COSPRCTX--Clear-Other-Speculative-Prediction-Restriction-by-Context?lang=en#reg_aarch32_cosprctx">COSPRCTX</a>.

| **EnRCTX** | **Meaning**                                                                              |
|------------|------------------------------------------------------------------------------------------|
| `'0'`      | EL0 access to these instructions is disabled, and these instructions are trapped to EL1. |
| `'1'`      | EL0 access to these instructions is enabled.                                             |

> #### Note
>
> When EL3 is implemented and is using AArch32, this bit is banked between the two Security states.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_sctlr_fieldset_0_enrctx_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[9\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_sctlr_fieldset_0_sed">SED, bit \[8\]</span>  
SETEND instruction disable. Disables SETEND instructions at PL0 and PL1.

| **SED** | **Meaning**                                                                  |
|---------|------------------------------------------------------------------------------|
| `'0'`   | SETEND instruction execution is enabled at PL0 and PL1.                      |
| `'1'`   | SETEND instructions are <span class="small">UNDEFINED</span> at PL0 and PL1. |

If the implementation does not support mixed-endian operation at any Exception level, this bit is <span class="small">RES1</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="field_aarch32_sctlr_fieldset_0_itd">ITD, bit \[7\]</span>  
IT Disable. Disables some uses of IT instructions at PL1 and PL0.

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
<td><p>All IT instruction functionality is enabled at PL1 and PL0.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Any attempt at PL1 or PL0 to execute any of the following is <span class="small">UNDEFINED</span>:</p>
<ul>
<li>All encodings of the IT instruction with hw1[3:0]!=1000.</li>
<li>All encodings of the subsequent instruction with the following values for hw1:
<ul>
<li><code>'11xxxxxxxxxxxxxx'</code>: All 32-bit instructions, and the 16-bit instructions B, UDF, SVC, LDM, and STM.</li>
<li><code>'1011xxxxxxxxxxxx'</code>: All instructions in <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-4-Miscellaneous-16-bit-instructions?lang=en#t32_encoding_index_misc16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-4-Miscellaneous-16-bit-instructions?lang=en#t32_encoding_index_misc16">‘Miscellaneous 16-bit instructions’</a>.</li>
<li><code>'10100xxxxxxxxxxx'</code>: ADD Rd, PC, #imm</li>
<li><code>'01001xxxxxxxxxxx'</code>: LDR Rd, [PC, #imm]</li>
<li><code>'0100x1xxx1111xxx'</code>: ADD Rdn, PC; CMP Rn, PC; MOV Rd, PC; BX PC; BLX PC.</li>
<li><code>'010001xx1xxxx111'</code>: ADD PC, Rm; CMP PC, Rm; MOV PC, Rm. This pattern also covers unpredictable cases with BLX Rn.</li>
</ul></li>
</ul>
<p>These instructions are always <span class="small">UNDEFINED</span>, regardless of whether they would pass or fail the condition code check that applies to them as a result of being in an IT block.</p>
<p>It is <span class="small">IMPLEMENTATION DEFINED</span> whether the IT instruction is treated as:</p>
<ul>
<li>A 16-bit instruction, that can only be followed by another 16-bit instruction.</li>
<li>The first half of a 32-bit instruction.</li>
</ul>
<p>This means that, for the situations that are <span class="small">UNDEFINED</span>, either the second 16-bit instruction or the 32-bit instruction is <span class="small">UNDEFINED</span>.</p>
<p>An implementation might vary dynamically as to whether IT is treated as a 16-bit instruction or the first half of a 32-bit instruction.</p></td>
</tr>
</tbody>
</table>

If an instruction in an active IT block that would be disabled by this field sets this field to 1, then behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span>. For more information see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-4-Process-state--PSTATE?lang=en#cjahcdba" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-4-Process-state--PSTATE?lang=en#cjahcdba">‘Changes to an ITD control by an instruction in an IT block’</a>.

ITD is optional, but if it is implemented in the SCTLR, then it must also be implemented in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1">SCTLR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2">SCTLR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-73-HSCTLR--Hyp-System-Control-Register?lang=en#reg_aarch32_hsctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-73-HSCTLR--Hyp-System-Control-Register?lang=en#reg_aarch32_hsctlr">HSCTLR</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

When an implementation does not implement ITD, access to this field is RAZ/WI.

<!-- -->

<span id="field_aarch32_sctlr_fieldset_0_unk">UNK, bit \[6\]</span>  
Writes to this bit are <span class="small">IGNORED</span>. Reads of this bit return an <span class="small"><span class="small">UNKNOWN</span></span> value.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_sctlr_fieldset_0_cp15ben">CP15BEN, bit \[5\]</span>  
System instruction memory barrier enable. Enables accesses to the DMB, DSB, and ISB System instructions in the (coproc==`'1111'`) encoding space from PL1 and PL0:

| **CP15BEN** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`       | PL0 and PL1 execution of the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-30-CP15DMB--Data-Memory-Barrier-System-instruction?lang=en#reg_aarch32_cp15dmb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-30-CP15DMB--Data-Memory-Barrier-System-instruction?lang=en#reg_aarch32_cp15dmb">CP15DMB</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-31-CP15DSB--Data-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-31-CP15DSB--Data-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15dsb">CP15DSB</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-32-CP15ISB--Instruction-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15isb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-32-CP15ISB--Instruction-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15isb">CP15ISB</a> instructions is <span class="small">UNDEFINED</span>. |
| `'1'`       | PL0 and PL1 execution of the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-30-CP15DMB--Data-Memory-Barrier-System-instruction?lang=en#reg_aarch32_cp15dmb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-30-CP15DMB--Data-Memory-Barrier-System-instruction?lang=en#reg_aarch32_cp15dmb">CP15DMB</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-31-CP15DSB--Data-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-31-CP15DSB--Data-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15dsb">CP15DSB</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-32-CP15ISB--Instruction-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15isb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-32-CP15ISB--Instruction-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15isb">CP15ISB</a> instructions is enabled.                              |

CP15BEN is optional, but if it is implemented in the SCTLR, then it must also be implemented in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1">SCTLR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2">SCTLR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-73-HSCTLR--Hyp-System-Control-Register?lang=en#reg_aarch32_hsctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-73-HSCTLR--Hyp-System-Control-Register?lang=en#reg_aarch32_hsctlr">HSCTLR</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'1'`.

When an implementation does not implement CP15BEN, access to this field is RAO/WI.

<!-- -->

<span id="fieldset_aarch32_sctlr_fieldset_0_lsmaoe">LSMAOE, bit \[4\]</span>  
<span id="field_aarch32_sctlr_fieldset_0_lsmaoe_lsmaoe">When FEAT_LSMAOC is implemented:</span>  
Load Multiple and Store Multiple Atomicity and Ordering Enable.

| **LSMAOE** | **Meaning**                                                                                                                                                                                                  |
|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | For all memory accesses at EL1 or EL0, T32 and A32 Load Multiple and Store Multiple can have an interrupt taken during the sequence memory accesses, and the memory accesses are not required to be ordered. |
| `'1'`      | The ordering and interrupt behavior of T32 and A32 Load Multiple and Store Multiple at EL1 or EL0 is as defined for Armv8.0.                                                                                 |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'1'`.

<span id="field_aarch32_sctlr_fieldset_0_lsmaoe_reserved">Otherwise:</span>  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="fieldset_aarch32_sctlr_fieldset_0_ntlsmd">nTLSMD, bit \[3\]</span>  
<span id="field_aarch32_sctlr_fieldset_0_ntlsmd_ntlsmd">When FEAT_LSMAOC is implemented:</span>  
No Trap Load Multiple and Store Multiple to Device-nGRE/Device-nGnRE/Device-nGnRnE memory.

| **nTLSMD** | **Meaning**                                                                                                                                                                                                       |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | All memory accesses by T32 and A32 Load Multiple and Store Multiple at EL1 or EL0 that are marked at stage 1 as Device-nGRE/Device-nGnRE/Device-nGnRnE memory are trapped and generate a stage 1 Alignment fault. |
| `'1'`      | All memory accesses by T32 and A32 Load Multiple and Store Multiple at EL1 or EL0 that are marked at stage 1 as Device-nGRE/Device-nGnRE/Device-nGnRnE memory are not trapped.                                    |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'1'`.

<span id="field_aarch32_sctlr_fieldset_0_ntlsmd_reserved">Otherwise:</span>  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="field_aarch32_sctlr_fieldset_0_c">C, bit \[2\]</span>  
Cacheability control, for data accesses at EL1 and EL0:

| **C** | **Meaning**                                                                                                                                                              |
|-------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'` | All data access to Normal memory from PL1 and PL0, and all accesses to the PL1&0 stage 1 translation tables, are Non-cacheable for all levels of data and unified cache. |
| `'1'` | All data access to Normal memory from PL1 and PL0, and all accesses to the PL1&0 stage 1 translation tables, can be cached at all levels of data and unified cache.      |

The PE ignores SCTLR.C, and data accesses to Normal memory from EL1 and EL0 are Cacheable, if either:

- EL2 is using AArch32 and the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.DC is 1.
- EL2 is using AArch64 and the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.DC is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="field_aarch32_sctlr_fieldset_0_a">A, bit \[1\]</span>  
Alignment check enable. This is the enable bit for Alignment fault checking at PL1 and PL0:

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
<td><p>Alignment fault checking disabled when executing at PL1 or PL0.</p>
<p>Instructions that load or store one or more registers, other than load/store exclusive and load-acquire/store-release, do not check that the address being accessed is aligned to the size of the data element(s) being accessed.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Alignment fault checking enabled when executing at PL1 or PL0.</p>
<p>All instructions that load or store one or more registers have an alignment check that the address being accessed is aligned to the size of the data element(s) being accessed. If this check fails it causes an Alignment fault, which is taken as a Data Abort exception.</p></td>
</tr>
</tbody>
</table>

Load/store exclusive and load-acquire/store-release instructions have an alignment check regardless of the value of the A bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="field_aarch32_sctlr_fieldset_0_m">M, bit \[0\]</span>  
MMU enable for EL1 and EL0 stage 1 address translation. Possible values of this bit are:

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
<td><p>EL1 and EL0 stage 1 address translation disabled.</p>
<p>See the SCTLR.I field for the behavior of instruction accesses to Normal memory.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>EL1 and EL0 stage 1 address translation enabled.</p></td>
</tr>
</tbody>
</table>

The PE behaves as if the value of the SCTLR.M field is 0 for all purposes other than returning the value of a direct read of the field if either:

- EL2 is using AArch32 and the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.{DC, TGE} is not {0, 0}.
- EL2 is using AArch64 and the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{DC, TGE} is not {0, 0}.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

###### Accessing SCTLR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0001'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TRVM == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TRVM == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            R(t) = DirectReadSCTLR_NS();
        else
            R(t) = DirectReadSCTLR();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && ELUsingAArch32(EL3) then
            R(t) = DirectReadSCTLR_NS();
        else
            R(t) = DirectReadSCTLR();
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            R(t) = DirectReadSCTLR_S();
        else
            R(t) = DirectReadSCTLR_NS();
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0001'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TVM == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TVM == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            DirectWriteSCTLR_NS(R(t));
        else
            DirectWriteSCTLR(R(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && ELUsingAArch32(EL3) then
            DirectWriteSCTLR_NS(R(t));
        else
            DirectWriteSCTLR(R(t));
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' && CP15SDISABLE == HIGH then
            Undefined();
        elsif SCR().NS == '0' && CP15SDISABLE2 == HIGH then
            Undefined();
        else
            if SCR().NS == '0' then
                DirectWriteSCTLR_S(R(t));
            else
                DirectWriteSCTLR_NS(R(t));
            end;
        end;
    end;
