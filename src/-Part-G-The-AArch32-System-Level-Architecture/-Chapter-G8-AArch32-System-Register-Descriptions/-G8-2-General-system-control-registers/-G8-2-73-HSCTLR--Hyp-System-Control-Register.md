##### ​G8.2.73
HSCTLR, Hyp System Control Register

##### G8.2.73 HSCTLR, Hyp System Control Register

The HSCTLR characteristics are:

Purpose  
Provides top-level control of the system operation in Hyp mode.

<!-- -->

Configuration  
AArch32 System register HSCTLR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2">SCTLR_EL2[31:0]</a>.

This register is present only when FEAT_AA32EL2 is implemented. Otherwise, direct accesses to HSCTLR are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
HSCTLR is a 32-bit register.

###### Field descriptions

<div id="aarch32_hsctlr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a302?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a302" />

</div>

<span id="fieldset_aarch32_hsctlr_fieldset_0_dssbs">DSSBS, bit \[31\]</span>  
<span id="field_aarch32_hsctlr_fieldset_0_dssbs_dssbs">When FEAT_SSBS is implemented:</span>  
Default PSTATE.SSBS value on Exception Entry. The defined values are:

| **DSSBS** | **Meaning**                                          |
|-----------|------------------------------------------------------|
| `'0'`     | PSTATE.SSBS is set to 0 on an exception to Hyp mode. |
| `'1'`     | PSTATE.SSBS is set to 1 on an exception to Hyp mode. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an <span class="small">IMPLEMENTATION DEFINED</span> value.

<span id="field_aarch32_hsctlr_fieldset_0_dssbs_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_hsctlr_fieldset_0_te">TE, bit \[30\]</span>  
T32 Exception Enable. This bit controls whether exceptions to EL2 are taken to A32 or T32 state:

| **TE** | **Meaning**                                      |
|--------|--------------------------------------------------|
| `'0'`  | Exceptions, including reset, taken to A32 state. |
| `'1'`  | Exceptions, including reset, taken to T32 state. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an <span class="small">IMPLEMENTATION DEFINED</span> value.

<!-- -->

<span id="field_aarch32_hsctlr_fieldset_0_reserved">Bits \[29:28\]</span>  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="field_AArch32_HSCTLR_fieldset_0_Reserved">Bits \[27:26\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_hsctlr_fieldset_0_ee">EE, bit \[25\]</span>  
<span id="field_aarch32_hsctlr_fieldset_0_ee_ee">When FEAT_MixedEnd is implemented:</span>  
The value of the PSTATE.E bit on entry to Hyp mode, the endianness of stage 1 translation table walks in the EL2 translation regime, and the endianness of stage 2 translation table walks in the PL1&0 translation regime.

| **EE** | **Meaning**                                                                                                                                                                                                         |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | Little-endian. PSTATE.E is cleared to 0 on entry to Hyp mode. Stage 1 translation table walks in the EL2 translation regime, and stage 2 translation table walks in the PL1&0 translation regime are little-endian. |
| `'1'`  | Big-endian. PSTATE.E is set to 1 on entry to Hyp mode. Stage 1 translation table walks in the EL2 translation regime, and stage 2 translation table walks in the PL1&0 translation regime are big-endian.           |

The reset behavior of this field is:

- On a Warm reset, this field resets to an <span class="small">IMPLEMENTATION DEFINED</span> value.

<span id="field_aarch32_hsctlr_fieldset_0_ee_reserved">When FEAT_BigEnd is implemented:</span>  
Explicit data accesses at EL1, and stage 1 translation table walks in the EL1&0 translation regime are big-endian.

Reserved, <span class="small">RES1</span>.

<span id="field_AArch32_HSCTLR_fieldset_0_EE_Reserved">Otherwise:</span>  
Explicit data accesses at EL1, and stage 1 translation table walks in the EL1&0 translation regime are little-endian.

Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[24\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[23:22\]  
Reserved, <span class="small">RES1</span>.

<!-- -->

Bits \[21:20\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_hsctlr_fieldset_0_wxn">WXN, bit \[19\]</span>  
Write permission implies XN (Execute-never). For the EL2 translation regime, this bit can force all memory regions that are writable to be treated as XN.

| **WXN** | **Meaning**                                                                                                            |
|---------|------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | This control has no effect on memory access permissions.                                                               |
| `'1'`   | Any region that is writable in the EL2 translation regime is forced to XN for accesses from software executing at EL2. |

This bit applies only when HSCTLR.M bit is set.

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bit \[18\]  
Reserved, <span class="small">RES1</span>.

<!-- -->

Bit \[17\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[16\]  
Reserved, <span class="small">RES1</span>.

<!-- -->

Bits \[15:13\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_hsctlr_fieldset_0_i">I, bit \[12\]</span>  
Instruction access Cacheability control, for accesses at EL2:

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
<td><p>All instruction access to Normal memory from EL2 are Non-cacheable for all levels of instruction and unified cache.</p>
<p>If the value of HSCTLR.M is 0, instruction accesses from stage 1 of the EL2 translation regime are to Normal, Outer Shareable, Inner Non-cacheable, Outer Non-cacheable memory.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>All instruction access to Normal memory from EL2 can be cached at all levels of instruction and unified cache.</p>
<p>If the value of HSCTLR.M is 0, instruction accesses from stage 1 of the EL2 translation regime are to Normal, Outer Shareable, Inner Write-Through, Outer Write-Through memory.</p></td>
</tr>
</tbody>
</table>

This bit has no effect on the PL1&0 translation regime.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bit \[11\]  
Reserved, <span class="small">RES1</span>.

<!-- -->

Bits \[10:9\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_hsctlr_fieldset_0_sed">SED, bit \[8\]</span>  
SETEND instruction disable. Disables SETEND instructions at EL2.

| **SED** | **Meaning**                                                          |
|---------|----------------------------------------------------------------------|
| `'0'`   | SETEND instruction execution is enabled at EL2.                      |
| `'1'`   | SETEND instructions are <span class="small">UNDEFINED</span> at EL2. |

If the implementation does not support mixed-endian operation at EL2, this bit is <span class="small">RES1</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_hsctlr_fieldset_0_itd">ITD, bit \[7\]</span>  
IT Disable. Disables some uses of IT instructions at EL2.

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
<td><p>All IT instruction functionality is enabled at EL2.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Any attempt at EL2 to execute any of the following is <span class="small">UNDEFINED</span>:</p>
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

If an instruction in an active IT block that would be disabled by this field sets this field to 1, then behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span>. For more information, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-4-Process-state--PSTATE?lang=en#cjahcdba" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-4-Process-state--PSTATE?lang=en#cjahcdba">‘Changes to an ITD control by an instruction in an IT block’</a>.

ITD is optional, but if it is implemented in the HSCTLR, then it must also be implemented in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1">SCTLR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2">SCTLR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr">SCTLR</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When an implementation does not implement ITD, access to this field is RAZ/WI.

<!-- -->

Bit \[6\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_hsctlr_fieldset_0_cp15ben">CP15BEN, bit \[5\]</span>  
System instruction memory barrier enable. Enables accesses to the DMB, DSB, and ISB System instructions in the (coproc==`'1111'`) encoding space from EL2:

| **CP15BEN** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`       | EL2 execution of the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-30-CP15DMB--Data-Memory-Barrier-System-instruction?lang=en#reg_aarch32_cp15dmb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-30-CP15DMB--Data-Memory-Barrier-System-instruction?lang=en#reg_aarch32_cp15dmb">CP15DMB</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-31-CP15DSB--Data-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-31-CP15DSB--Data-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15dsb">CP15DSB</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-32-CP15ISB--Instruction-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15isb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-32-CP15ISB--Instruction-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15isb">CP15ISB</a> instructions is <span class="small">UNDEFINED</span>. |
| `'1'`       | EL2 execution of the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-30-CP15DMB--Data-Memory-Barrier-System-instruction?lang=en#reg_aarch32_cp15dmb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-30-CP15DMB--Data-Memory-Barrier-System-instruction?lang=en#reg_aarch32_cp15dmb">CP15DMB</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-31-CP15DSB--Data-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-31-CP15DSB--Data-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15dsb">CP15DSB</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-32-CP15ISB--Instruction-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15isb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-32-CP15ISB--Instruction-Synchronization-Barrier-System-instruction?lang=en#reg_aarch32_cp15isb">CP15ISB</a> instructions is enabled.                              |

CP15BEN is optional, but if it is implemented in the HSCTLR, then it must also be implemented in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1">SCTLR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2">SCTLR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr">SCTLR</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When an implementation does not implement CP15BEN, access to this field is RAO/WI.

<!-- -->

<span id="fieldset_aarch32_hsctlr_fieldset_0_lsmaoe">LSMAOE, bit \[4\]</span>  
<span id="field_aarch32_hsctlr_fieldset_0_lsmaoe_lsmaoe">When FEAT_LSMAOC is implemented:</span>  
Load Multiple and Store Multiple Atomicity and Ordering Enable.

| **LSMAOE** | **Meaning**                                                                                                                                                                                           |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | For all memory accesses at EL2, T32 and A32 Load Multiple and Store Multiple can have an interrupt taken during the sequence memory accesses, and the memory accesses are not required to be ordered. |
| `'1'`      | The ordering and interrupt behavior of T32 and A32 Load Multiple and Store Multiple at EL2 is as defined for Armv8.0.                                                                                 |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'1'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsctlr_fieldset_0_lsmaoe_reserved">Otherwise:</span>  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="fieldset_aarch32_hsctlr_fieldset_0_ntlsmd">nTLSMD, bit \[3\]</span>  
<span id="field_aarch32_hsctlr_fieldset_0_ntlsmd_ntlsmd">When FEAT_LSMAOC is implemented:</span>  
No Trap Load Multiple and Store Multiple to Device-nGRE/Device-nGnRE/Device-nGnRnE memory.

| **nTLSMD** | **Meaning**                                                                                                                                                                                                |
|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | All memory accesses by T32 and A32 Load Multiple and Store Multiple at EL2 that are marked at stage 1 as Device-nGRE/Device-nGnRE/Device-nGnRnE memory are trapped and generate a stage 1 Alignment fault. |
| `'1'`      | All memory accesses by T32 and A32 Load Multiple and Store Multiple at EL2 that are marked at stage 1 as Device-nGRE/Device-nGnRE/Device-nGnRnE memory are not trapped.                                    |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'1'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsctlr_fieldset_0_ntlsmd_reserved">Otherwise:</span>  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="field_aarch32_hsctlr_fieldset_0_c">C, bit \[2\]</span>  
Cacheability control, for data accesses at EL2:

| **C** | **Meaning**                                                                                                                                            |
|-------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'` | All data access to Normal memory from EL2, and all accesses to the EL2 translation tables, are Non-cacheable for all levels of data and unified cache. |
| `'1'` | All data access to Normal memory from EL2, and all accesses to the EL2 translation tables, can be cached at all levels of data and unified cache.      |

This bit has no effect on the PL1&0 translation regime.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_hsctlr_fieldset_0_a">A, bit \[1\]</span>  
Alignment check enable. This is the enable bit for Alignment fault checking at EL2:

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
<td><p>Alignment fault checking disabled when executing at EL2.</p>
<p>Instructions that load or store one or more registers, other than load/store exclusive and load-acquire/store-release, do not check that the address being accessed is aligned to the size of the data element or data elements being accessed.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Alignment fault checking enabled when executing at EL2.</p>
<p>All instructions that load or store one or more registers have an alignment check that the address being accessed is aligned to the size of the data element or data elements being accessed. If this check fails it causes an Alignment fault, which is taken as a Data Abort exception.</p></td>
</tr>
</tbody>
</table>

Load/store exclusive and load-acquire/store-release instructions have an alignment check regardless of the value of the A bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_hsctlr_fieldset_0_m">M, bit \[0\]</span>  
MMU enable for EL2 stage 1 address translation. Possible values of this bit are:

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
<td><p>EL2 stage 1 address translation disabled.</p>
<p>See the HSCTLR.I field for the behavior of instruction accesses to Normal memory.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>EL2 stage 1 address translation enabled.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing HSCTLR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'100'`  | `'0001'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL2) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadHSCTLR();
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            Undefined();
        else
            R(t) = DirectReadHSCTLR();
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'100'`  | `'0001'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL2) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteHSCTLR(R(t));
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            Undefined();
        else
            DirectWriteHSCTLR(R(t));
        end;
    end;
