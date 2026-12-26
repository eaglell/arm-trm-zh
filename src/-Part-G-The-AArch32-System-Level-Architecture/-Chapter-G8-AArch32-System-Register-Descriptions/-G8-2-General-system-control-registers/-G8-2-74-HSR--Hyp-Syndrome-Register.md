##### ​G8.2.74 HSR,
Hyp Syndrome Register

##### G8.2.74 HSR, Hyp Syndrome Register

The HSR characteristics are:

Purpose  
Holds syndrome information for an exception taken to Hyp mode.

<!-- -->

Configuration  
AArch32 System register HSR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-45-ESR-EL2--Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_esr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-45-ESR-EL2--Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_esr_el2">ESR_EL2[31:0]</a>.

This register is present only when FEAT_AA32EL2 is implemented. Otherwise, direct accesses to HSR are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
HSR is a 32-bit register.

###### Field descriptions

<div id="aarch32_hsr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89cfa?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89cfa" />

</div>

Execution in any Non-secure PE mode other than Hyp mode makes this register <span class="small">UNKNOWN</span>.

When an <span class="small">UNPREDICTABLE</span> instruction is treated as <span class="small">UNDEFINED</span>, and the exception is taken to EL2, the value of HSR is <span class="small">UNKNOWN</span>. The value written to HSR must be consistent with a value that could be created as a result of an exception from the same Exception level that generated the exception as a result of a situation that is not <span class="small">UNPREDICTABLE</span> at that Exception level, in order to avoid the possibility of a privilege violation.

<span id="field_aarch32_hsr_fieldset_0_ec">EC, bits \[31:26\]</span>  
Exception Class. Indicates the reason for the exception that this register holds information about. Possible values of this field are:

<table>
<thead>
<tr class="header">
<th><strong>EC</strong></th>
<th><strong>Meaning</strong></th>
<th><strong>ISS</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'000000'</code></p></td>
<td><p>Unknown reason.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_0">ISS encoding for exceptions with an unknown reason</a></p></td>
</tr>
<tr class="even">
<td><p><code>'000001'</code></p></td>
<td><p>Trapped WFI or WFE instruction execution.</p>
<p>Conditional WFE and WFI instructions that fail their condition code check do not cause an exception.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_1">ISS encoding for an exception from a WFI or WFE instruction</a></p></td>
</tr>
<tr class="odd">
<td><p><code>'000011'</code></p></td>
<td><p>Trapped MCR or MRC access with (coproc==<code>'1111'</code>) that is not reported using EC value <code>'000000'</code>.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_2">ISS encoding for an exception from an MCR or MRC access</a></p></td>
</tr>
<tr class="even">
<td><p><code>'000100'</code></p></td>
<td><p>Trapped MCRR or MRRC access with (coproc==<code>'1111'</code>) that is not reported using EC value <code>'000000'</code>.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_3">ISS encoding for an exception from an MCRR or MRRC access</a></p></td>
</tr>
<tr class="odd">
<td><p><code>'000101'</code></p></td>
<td><p>Trapped MCR or MRC access with (coproc==<code>'1110'</code>).</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_2">ISS encoding for an exception from an MCR or MRC access</a></p></td>
</tr>
<tr class="even">
<td><p><code>'000110'</code></p></td>
<td><p>Trapped LDC or STC access.</p>
<p>The only architected uses of these instructions are:</p>
<ul>
<li><p>An STC to write data to memory from <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-17-DBGDTRRXint--Debug-Data-Transfer-Register--Receive?lang=en#reg_aarch32_dbgdtrrxint" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-17-DBGDTRRXint--Debug-Data-Transfer-Register--Receive?lang=en#reg_aarch32_dbgdtrrxint">DBGDTRRXint</a>.</p></li>
<li><p>An LDC to read data from memory to <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-19-DBGDTRTXint--Debug-Data-Transfer-Register--Transmit?lang=en#reg_aarch32_dbgdtrtxint" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-19-DBGDTRTXint--Debug-Data-Transfer-Register--Transmit?lang=en#reg_aarch32_dbgdtrtxint">DBGDTRTXint</a>.</p></li>
</ul></td>
<td><p><a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_4">ISS encoding for an exception from an LDC or STC instruction</a></p></td>
</tr>
<tr class="odd">
<td><p><code>'000111'</code></p></td>
<td><p>Access to Advanced SIMD or floating-point functionality trapped by a <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a>.{TASE, TCP10} control.</p>
<p>Excludes exceptions generated because Advanced SIMD and floating-point are not implemented. These are reported with EC value <code>'000000'</code>.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_5">ISS encoding for an exception from an access to SIMD or floating-point functionality, resulting from HCPTR</a></p></td>
</tr>
<tr class="even">
<td><p><code>'001000'</code></p></td>
<td><p>Trapped VMRS access, from ID group trap, that is not reported using EC value <code>'000111'</code>.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_2">ISS encoding for an exception from an MCR or MRC access</a></p></td>
</tr>
<tr class="odd">
<td><p><code>'001100'</code></p></td>
<td><p>Trapped MRRC access with (coproc==<code>'1110'</code>).</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_3">ISS encoding for an exception from an MCRR or MRRC access</a></p></td>
</tr>
<tr class="even">
<td><p><code>'001110'</code></p></td>
<td><p>Illegal exception return to AArch32 state.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_9">ISS encoding for an exception from an Illegal state or PC alignment fault</a></p></td>
</tr>
<tr class="odd">
<td><p><code>'010001'</code></p></td>
<td><p>Exception on SVC instruction execution in AArch32 state routed to EL2.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_6">ISS encoding for an exception from HVC or SVC instruction execution</a></p></td>
</tr>
<tr class="even">
<td><p><code>'010010'</code></p></td>
<td><p>HVC instruction execution in AArch32 state, when HVC is not disabled.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_6">ISS encoding for an exception from HVC or SVC instruction execution</a></p></td>
</tr>
<tr class="odd">
<td><p><code>'010011'</code></p></td>
<td><p>Trapped execution of SMC instruction in AArch32 state.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_7">ISS encoding for an exception from SMC instruction execution</a></p></td>
</tr>
<tr class="even">
<td><p><code>'100000'</code></p></td>
<td><p>Prefetch Abort from a lower Exception level.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_8">ISS encoding for an exception from a Prefetch Abort</a></p></td>
</tr>
<tr class="odd">
<td><p><code>'100001'</code></p></td>
<td><p>Prefetch Abort taken without a change in Exception level.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_8">ISS encoding for an exception from a Prefetch Abort</a></p></td>
</tr>
<tr class="even">
<td><p><code>'100010'</code></p></td>
<td><p>PC alignment fault exception.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_9">ISS encoding for an exception from an Illegal state or PC alignment fault</a></p></td>
</tr>
<tr class="odd">
<td><p><code>'100100'</code></p></td>
<td><p>Data Abort exception from a lower Exception level.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_10" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_10">ISS encoding for an exception from a Data Abort</a></p></td>
</tr>
<tr class="even">
<td><p><code>'100101'</code></p></td>
<td><p>Data Abort exception taken without a change in Exception level.</p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_10" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#fieldset_aarch32_hsr_fieldset_0_iss_fieldset_10">ISS encoding for an exception from a Data Abort</a></p></td>
</tr>
</tbody>
</table>

All other EC values are reserved by Arm, and:

- Unused values in the range `'000000'` - `'101100'` (`0x00` - `0x2C`) are reserved for future use for synchronous exceptions.
- Unused values in the range `'101101'` - `'111111'` (`0x2D` - `0x3F`) are reserved for future use, and might be used for synchronous or asynchronous exceptions.

The effect of programming this field to a reserved value is that behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_hsr_fieldset_0_il">IL, bit \[25\]</span>  
Instruction length bit. Indicates the size of the instruction that has been trapped to Hyp mode. When this bit is valid, possible values of this bit are:

| **IL** | **Meaning**                 |
|--------|-----------------------------|
| `'0'`  | 16-bit instruction trapped. |
| `'1'`  | 32-bit instruction trapped. |

This field is <span class="small">RES1</span> and not valid for the following cases:

- When the EC value is `'000000'`, indicating an exception with an unknown reason.
- Prefetch Aborts.
- Data Abort exceptions for which the HSR.ISS.ISV field is 0.
- When the EC value is `'001110'`, indicating an Illegal state exception.

The IL field is not valid and is <span class="small">UNKNOWN</span> on an exception from a PC alignment fault.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch32_hsr_fieldset_0_iss">ISS, bits \[24:0\]</span>  
Instruction Specific Syndrome. Architecturally, this field can be defined independently for each defined Exception class. However, in practice, some ISS encodings are used for more than one Exception class.

<span id="fieldset_aarch32_hsr_fieldset_0_iss_fieldset_0">ISS encoding for exceptions with an unknown reason</span>  
<div id="aarch32_hsr_fieldset_0_iss_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89982?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89982" />

</div>

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_0_reserved">Bits \[24:0\]</span>  
Reserved, <span class="small">RES0</span>.

Additional information for the ISS encoding for exceptions with an unknown reason  
This EC value is used for all exceptions that are not covered by any other EC value. This includes exceptions that are generated in the following situations:

- The attempted execution of an instruction bit pattern that has no allocated instruction or is not accessible in the current PE mode in the current Security state, including:
  - A read access using a System register encoding pattern that is not allocated for reads or that does not permit reads in the current PE mode and Security state.
  - A write access using a System register encoding pattern that is not allocated for writes or that does not permit writes in the current PE mode and Security state.
  - Instruction encodings that are unallocated.
  - Instruction encodings for instructions not implemented in the implementation.
- In Debug state, the attempted execution of an instruction bit pattern that is not accessible in Debug state.
- In Non-debug state, the attempted execution of an instruction bit pattern that is not accessible in Non-debug state.
- The attempted execution of a short vector floating-point instruction.
- In an implementation that does not include Advanced SIMD and floating-point functionality, an attempted access to Advanced SIMD or floating-point functionality under conditions where that access would be permitted if that functionality was present. This includes the attempted execution of an Advanced SIMD or floating-point instruction, and attempted accesses to Advanced SIMD and floating-point System registers.
- An exception generated because of the value of one of the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr">SCTLR</a>.{ITD, SED, CP15BEN} control bits.
- Attempted execution of:
  - An HVC instruction when disabled by <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.HCD, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr">SCR</a>.HCE, or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.HCE.
  - An SMC instruction when disabled by <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr">SCR</a>.SCD or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.SMD.
  - An HLT instruction when disabled by <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.HDE.
- An HVC instruction when disabled by <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.HCD, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr">SCR</a>.HCE, or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.HCE. An SMC instruction when disabled by <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr">SCR</a>.SCD or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.SMD. An HLT instruction when disabled by <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.HDE.
- An exception generated because of the attempted execution of an MSR (Banked register) or MRS (Banked register) instruction that would access a Banked register that is not accessible from the Security state and PE mode at which the instruction was executed.

> #### Note
>
> An exception is generated only if the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of the instruction is that it is <span class="small">UNDEFINED</span>, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-33-CONSTRAINED-UNPREDICTABLE-behavior-of-EL2-features?lang=en#cegfjhcd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-33-CONSTRAINED-UNPREDICTABLE-behavior-of-EL2-features?lang=en#cegfjhcd">‘MSR (banked register) and MRS (banked register)’</a>.

- Attempted execution, in Debug state, of:
  - A DCPS1 instruction in Non-secure state from EL0 when EL2 is using AArch32 and the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.TGE is 1.
  - A DCPS2 instruction at EL1 or EL0 when EL2 is not implemented, or when EL3 is using AArch32 and the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr">SCR</a>.NS is 0, or when EL3 is using AArch64 and the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.NS is 0.
  - A DCPS3 instruction when EL3 is not implemented, or when the value of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.SDD is 1.
- In Debug state when the value of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.SDD is 1, the attempted execution at EL2, EL1, and EL0 of an instruction that is configured to trap to EL3.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-13-Handling-exceptions-that-are-taken-to-an-Exception-level-using-AArch32/-G1-13-6-Routing-exceptions-from-Non-secure-EL0-to-EL2?lang=en#beidijhj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-13-Handling-exceptions-that-are-taken-to-an-Exception-level-using-AArch32/-G1-13-6-Routing-exceptions-from-Non-secure-EL0-to-EL2?lang=en#beidijhj">‘Undefined Instruction exception, when the value of HCR.TGE is 1’</a> describes the configuration settings for a trap that returns an EC value of `'000000'`.

<span id="fieldset_aarch32_hsr_fieldset_0_iss_fieldset_1">ISS encoding for an exception from a WFI or WFE instruction</span>  
<div id="aarch32_hsr_fieldset_0_iss_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e05?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e05" />

</div>

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_1_cv">CV, bit \[24\]</span>  
Condition code valid. Possible values of this bit are:

| **CV** | **Meaning**                  |
|--------|------------------------------|
| `'0'`  | The COND field is not valid. |
| `'1'`  | The COND field is valid.     |

When an A32 instruction is trapped, CV is set to 1.

When a T32 instruction is trapped, it is <span class="small">IMPLEMENTATION DEFINED</span> whether CV is set to 1 or set to 0. For more information, see the description of the COND field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_1_cond">COND, bits \[23:20\]</span>  
The condition code for the trapped instruction.

When an A32 instruction is trapped, CV is set to 1 and:

- If the instruction is conditional, COND is set to the condition code field value from the instruction.
- If the instruction is unconditional, COND is set to `'1110'`.

A conditional A32 instruction that is known to pass its condition code check can be presented either:

- With COND set to `'1110'`, the value for unconditional.
- With the COND value held in the instruction.

When a T32 instruction is trapped, it is <span class="small">IMPLEMENTATION DEFINED</span> whether:

- CV is set to 0 and COND is set to an <span class="small">UNKNOWN</span> value. Software must examine the SPSR.IT field to determine the condition, if any, of the T32 instruction.
- CV is set to 1 and COND is set to the condition code for the condition that applied to the instruction.

For an implementation that, for both T32 and A32 instructions, takes an exception on a trapped conditional instruction only if the instruction passes its condition code check, these definitions mean that when CV is set to 1 it is <span class="small">IMPLEMENTATION DEFINED</span> whether the COND field is set to `'1110'`, or to the value of any condition that applied to the instruction.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_1_reserved">Bits \[19:1\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_1_ti">TI, bit \[0\]</span>  
Trapped instruction. Possible values of this bit are:

| **TI** | **Meaning**  |
|--------|--------------|
| `'0'`  | WFI trapped. |
| `'1'`  | WFE trapped. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Additional information for the ISS encoding for an exception from a WFI or WFE instruction  
<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.{TWE, TWI} describe the configuration settings for this trap.

<span id="fieldset_aarch32_hsr_fieldset_0_iss_fieldset_2">ISS encoding for an exception from an MCR or MRC access</span>  
<div id="aarch32_hsr_fieldset_0_iss_fieldset_2_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8afbf?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8afbf" />

</div>

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_2_cv">CV, bit \[24\]</span>  
Condition code valid. Possible values of this bit are:

| **CV** | **Meaning**                  |
|--------|------------------------------|
| `'0'`  | The COND field is not valid. |
| `'1'`  | The COND field is valid.     |

When an A32 instruction is trapped, CV is set to 1.

When a T32 instruction is trapped, it is <span class="small">IMPLEMENTATION DEFINED</span> whether CV is set to 1 or set to 0. For more information, see the description of the COND field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_2_cond">COND, bits \[23:20\]</span>  
The condition code for the trapped instruction.

When an A32 instruction is trapped, CV is set to 1 and:

- If the instruction is conditional, COND is set to the condition code field value from the instruction.
- If the instruction is unconditional, COND is set to `'1110'`.

A conditional A32 instruction that is known to pass its condition code check can be presented either:

- With COND set to `'1110'`, the value for unconditional.
- With the COND value held in the instruction.

When a T32 instruction is trapped, it is <span class="small">IMPLEMENTATION DEFINED</span> whether:

- CV is set to 0 and COND is set to an <span class="small">UNKNOWN</span> value. Software must examine the SPSR.IT field to determine the condition, if any, of the T32 instruction.
- CV is set to 1 and COND is set to the condition code for the condition that applied to the instruction.

For an implementation that, for both T32 and A32 instructions, takes an exception on a trapped conditional instruction only if the instruction passes its condition code check, these definitions mean that when CV is set to 1 it is <span class="small">IMPLEMENTATION DEFINED</span> whether the COND field is set to `'1110'`, or to the value of any condition that applied to the instruction.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_2_opc2">Opc2, bits \[19:17\]</span>  
The Opc2 value from the issued instruction.

For a trapped VMRS access, holds the value `'000'`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_2_opc1">Opc1, bits \[16:14\]</span>  
The Opc1 value from the issued instruction.

For a trapped VMRS access, holds the value `'111'`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_2_crn">CRn, bits \[13:10\]</span>  
The CRn value from the issued instruction.

For a trapped VMRS access, holds the reg field from the VMRS instruction encoding.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_2_reserved">Bit \[9\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_2_rt">Rt, bits \[8:5\]</span>  
The Rt value from the issued instruction, the general-purpose register used for the transfer.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_2_crm">CRm, bits \[4:1\]</span>  
The CRm value from the issued instruction.

For a trapped VMRS access, holds the value `'0000'`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_2_direction">Direction, bit \[0\]</span>  
Indicates the direction of the trapped instruction.

| **Direction** | **Meaning**                                               |
|---------------|-----------------------------------------------------------|
| `'0'`         | Write to System register space. MCR instruction.          |
| `'1'`         | Read from System register space. MRC or VMRS instruction. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Additional information for the ISS encoding for an exception from an MCR or MRC access  
The following fields describe configuration settings for traps from an MCR or MCR access using coproc `'1111'` that are reported using EC value `'000011'`:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.{TID1, TID2, TID3}, for Non-secure accesses to the ID registers at EL0 and EL1, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.TIDCP, for Non-secure accesses to lockdown, DMA, and TCM operations at EL0 and EL1, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.{TSW, TPC, TPU}, for Non-secure execution of cache maintenance instructions at EL1, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.TTLB, for Non-secure execution of TLB maintenance instructions at EL1, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.TAC, for Non-secure accesses to the Auxiliary Control Register at EL1, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr">HDCR</a>.{TPM, TPMCR}, for Non-secure accesses to Performance Monitors System registers at EL0 and EL1, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a>.TAM, for Non-secure accesses to Activity Monitors System registers at EL0 and EL1, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a>.TCPAC, for Non-secure accesses to the CPACR at EL1, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.{TRVM, TVM}, for Non-secure accesses to virtual memory control registers at EL1, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-75-HSTR--Hyp-System-Trap-Register?lang=en#reg_aarch32_hstr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-75-HSTR--Hyp-System-Trap-Register?lang=en#reg_aarch32_hstr">HSTR</a>.T\<n\>, for Non-secure accesses to System registers in the (coproc == 1111) encoding space at EL0 and EL1, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr">HDCR</a>.TTRF, for Non-secure accesses to trace filter control registers from System register, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-2-CNTHCTL--Counter-timer-Hyp-Control-register?lang=en#reg_aarch32_cnthctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-2-CNTHCTL--Counter-timer-Hyp-Control-register?lang=en#reg_aarch32_cnthctl">CNTHCTL</a>.PL1PCEN, for Non-secure accesses to the Generic Timer registers at EL0 and EL1, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-66-HCR2--Hyp-Configuration-Register-2?lang=en#reg_aarch32_hcr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-66-HCR2--Hyp-Configuration-Register-2?lang=en#reg_aarch32_hcr2">HCR2</a>.TERR, for Non-secure accesses to the RAS error record registers at EL1, trapped to EL2.

The following fields describe configuration settings for traps from an MCR or MRC access using coproc `'1110'` that are reported using EC value `'000101'`:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.TID0, for Non-secure accesses to the Primary device identification registers at EL0 and EL1, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a>.TTA, for Non-secure accesses to trace System registers from System register, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr">HDCR</a>.TDRA, for Non-secure accesses to Debug ROM registers from System register, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr">HDCR</a>.TDOSA, for Non-secure accesses to powerdown debug System registers from System register, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr">HDCR</a>.TDA, for Non-secure accesses to debug System registers from System register, trapped to EL2.

The following fields describes configuration settings for traps from a VMSR or VMRS access that are reported using EC value `'001000'`:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.TID0, for Non-secure accesses to the Primary device identification registers at EL1, for ID group traps trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.TID3, for Non-secure accesses to the Detailed feature identification registers at EL0 and EL1, for ID group traps trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a>.{TCP10, TCP11}, for Non-secure accesses to <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr">FPSCR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-56-FPSID--Floating-Point-System-ID-register?lang=en#reg_aarch32_fpsid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-56-FPSID--Floating-Point-System-ID-register?lang=en#reg_aarch32_fpsid">FPSID</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc">FPEXC</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-116-MVFR0--Media-and-VFP-Feature-Register-0?lang=en#reg_aarch32_mvfr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-116-MVFR0--Media-and-VFP-Feature-Register-0?lang=en#reg_aarch32_mvfr0">MVFR0</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-117-MVFR1--Media-and-VFP-Feature-Register-1?lang=en#reg_aarch32_mvfr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-117-MVFR1--Media-and-VFP-Feature-Register-1?lang=en#reg_aarch32_mvfr1">MVFR1</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-118-MVFR2--Media-and-VFP-Feature-Register-2?lang=en#reg_aarch32_mvfr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-118-MVFR2--Media-and-VFP-Feature-Register-2?lang=en#reg_aarch32_mvfr2">MVFR2</a>, trapped to EL2.

<span id="fieldset_aarch32_hsr_fieldset_0_iss_fieldset_3">ISS encoding for an exception from an MCRR or MRRC access</span>  
<div id="aarch32_hsr_fieldset_0_iss_fieldset_3_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a6b2?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a6b2" />

</div>

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_3_cv">CV, bit \[24\]</span>  
Condition code valid. Possible values of this bit are:

| **CV** | **Meaning**                  |
|--------|------------------------------|
| `'0'`  | The COND field is not valid. |
| `'1'`  | The COND field is valid.     |

When an A32 instruction is trapped, CV is set to 1.

When a T32 instruction is trapped, it is <span class="small">IMPLEMENTATION DEFINED</span> whether CV is set to 1 or set to 0. For more information, see the description of the COND field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_3_cond">COND, bits \[23:20\]</span>  
The condition code for the trapped instruction.

When an A32 instruction is trapped, CV is set to 1 and:

- If the instruction is conditional, COND is set to the condition code field value from the instruction.
- If the instruction is unconditional, COND is set to `'1110'`.

A conditional A32 instruction that is known to pass its condition code check can be presented either:

- With COND set to `'1110'`, the value for unconditional.
- With the COND value held in the instruction.

When a T32 instruction is trapped, it is <span class="small">IMPLEMENTATION DEFINED</span> whether:

- CV is set to 0 and COND is set to an <span class="small">UNKNOWN</span> value. Software must examine the SPSR.IT field to determine the condition, if any, of the T32 instruction.
- CV is set to 1 and COND is set to the condition code for the condition that applied to the instruction.

For an implementation that, for both T32 and A32 instructions, takes an exception on a trapped conditional instruction only if the instruction passes its condition code check, these definitions mean that when CV is set to 1 it is <span class="small">IMPLEMENTATION DEFINED</span> whether the COND field is set to `'1110'`, or to the value of any condition that applied to the instruction.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_3_opc1">Opc1, bits \[19:16\]</span>  
The Opc1 value from the issued instruction.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_3_reserved">Bits \[15:14\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_3_rt2">Rt2, bits \[13:10\]</span>  
The Rt2 value from the issued instruction, the second general-purpose register used for the transfer.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch32_HSR_fieldset_0_ISS_fieldset_3_Reserved">Bit \[9\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_3_rt">Rt, bits \[8:5\]</span>  
The Rt value from the issued instruction, the first general-purpose register used for the transfer.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_3_crm">CRm, bits \[4:1\]</span>  
The CRm value from the issued instruction.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_3_direction">Direction, bit \[0\]</span>  
Indicates the direction of the trapped instruction.

| **Direction** | **Meaning**                                        |
|---------------|----------------------------------------------------|
| `'0'`         | Write to System register space. MCRR instruction.  |
| `'1'`         | Read from System register space. MRRC instruction. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Additional information for the ISS encoding for an exception from an MCRR or MRRC access  
The following fields describe configuration settings for traps from an MCRR or MRRC access using coproc `'1111'` that are reported using EC value `'000100'`:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.{TRVM, TVM}, for Non-secure accesses to virtual memory control registers at EL1, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr">HDCR</a>.TPM, for Non-secure accesses to Performance Monitors System registers at EL0 and EL1, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a>.TAM, for Non-secure accesses to Activity Monitors System registers at EL0 and EL1, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-2-CNTHCTL--Counter-timer-Hyp-Control-register?lang=en#reg_aarch32_cnthctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-2-CNTHCTL--Counter-timer-Hyp-Control-register?lang=en#reg_aarch32_cnthctl">CNTHCTL</a>.{PL1PCEN, PL1PCTEN}, for Non-secure accesses to the Generic Timer registers at EL0 and EL1, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-75-HSTR--Hyp-System-Trap-Register?lang=en#reg_aarch32_hstr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-75-HSTR--Hyp-System-Trap-Register?lang=en#reg_aarch32_hstr">HSTR</a>.T\<n\>, for Non-secure accesses to System registers in the (coproc == 1111) encoding space at EL0 and EL1, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-66-HCR2--Hyp-Configuration-Register-2?lang=en#reg_aarch32_hcr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-66-HCR2--Hyp-Configuration-Register-2?lang=en#reg_aarch32_hcr2">HCR2</a>.TERR, for Non-secure accesses to the RAS error record registers at EL1, trapped to EL2.

The following fields describe configuration settings for traps from an MCRR or MRRC access using coproc `'1110'` that are reported using EC value `'001100'`:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a>.TTA, for Non-secure accesses to trace System registers from System register, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr">HDCR</a>.TDRA, for Non-secure accesses to Debug ROM registers from System register, trapped to EL2.

<span id="fieldset_aarch32_hsr_fieldset_0_iss_fieldset_4">ISS encoding for an exception from an LDC or STC instruction</span>  
<div id="aarch32_hsr_fieldset_0_iss_fieldset_4_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8acbe?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8acbe" />

</div>

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_4_cv">CV, bit \[24\]</span>  
Condition code valid. Possible values of this bit are:

| **CV** | **Meaning**                  |
|--------|------------------------------|
| `'0'`  | The COND field is not valid. |
| `'1'`  | The COND field is valid.     |

When an A32 instruction is trapped, CV is set to 1.

When a T32 instruction is trapped, it is <span class="small">IMPLEMENTATION DEFINED</span> whether CV is set to 1 or set to 0. For more information, see the description of the COND field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_4_cond">COND, bits \[23:20\]</span>  
The condition code for the trapped instruction.

When an A32 instruction is trapped, CV is set to 1 and:

- If the instruction is conditional, COND is set to the condition code field value from the instruction.
- If the instruction is unconditional, COND is set to `'1110'`.

A conditional A32 instruction that is known to pass its condition code check can be presented either:

- With COND set to `'1110'`, the value for unconditional.
- With the COND value held in the instruction.

When a T32 instruction is trapped, it is <span class="small">IMPLEMENTATION DEFINED</span> whether:

- CV is set to 0 and COND is set to an <span class="small">UNKNOWN</span> value. Software must examine the SPSR.IT field to determine the condition, if any, of the T32 instruction.
- CV is set to 1 and COND is set to the condition code for the condition that applied to the instruction.

For an implementation that, for both T32 and A32 instructions, takes an exception on a trapped conditional instruction only if the instruction passes its condition code check, these definitions mean that when CV is set to 1 it is <span class="small">IMPLEMENTATION DEFINED</span> whether the COND field is set to `'1110'`, or to the value of any condition that applied to the instruction.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_4_imm8">imm8, bits \[19:12\]</span>  
The immediate value from the issued instruction.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_4_reserved">Bits \[11:9\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_4_rn">Rn, bits \[8:5\]</span>  
The Rn value from the issued instruction. Valid only when AM\[2\] is 0, indicating an immediate form of the LDC or STC instruction.

When AM\[2\] is 1, indicating a literal form of the LDC or STC instruction, this field is <span class="small">UNKNOWN</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_4_offset">Offset, bit \[4\]</span>  
Indicates whether the offset is added or subtracted:

| **Offset** | **Meaning**      |
|------------|------------------|
| `'0'`      | Subtract offset. |
| `'1'`      | Add offset.      |

This bit corresponds to the U bit in the instruction encoding.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_4_am">AM, bits \[3:1\]</span>  
Addressing mode. The permitted values of this field are:

<table>
<thead>
<tr class="header">
<th><strong>AM</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'000'</code></p></td>
<td><p>Immediate unindexed.</p></td>
</tr>
<tr class="even">
<td><p><code>'001'</code></p></td>
<td><p>Immediate post-indexed.</p></td>
</tr>
<tr class="odd">
<td><p><code>'010'</code></p></td>
<td><p>Immediate offset.</p></td>
</tr>
<tr class="even">
<td><p><code>'011'</code></p></td>
<td><p>Immediate pre-indexed.</p></td>
</tr>
<tr class="odd">
<td><p><code>'100'</code></p></td>
<td><p>Literal unindexed.</p>
<p>LDC instruction in A32 instruction set only.</p>
<p>For a trapped STC instruction or a trapped T32 LDC instruction this encoding is reserved.</p></td>
</tr>
<tr class="even">
<td><p><code>'110'</code></p></td>
<td><p>Literal offset.</p>
<p>LDC instruction only.</p>
<p>For a trapped STC instruction, this encoding is reserved.</p></td>
</tr>
</tbody>
</table>

The values `'101'` and `'111'` are reserved. The effect of programming this field to a reserved value is that behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span>.

Bit \[2\] in this subfield indicates the instruction form, immediate or literal.

Bits \[1:0\] in this subfield correspond to the bits {P, W} in the instruction encoding.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_4_direction">Direction, bit \[0\]</span>  
Indicates the direction of the trapped instruction.

| **Direction** | **Meaning**                        |
|---------------|------------------------------------|
| `'0'`         | Write to memory. STC instruction.  |
| `'1'`         | Read from memory. LDC instruction. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Additional information for the ISS encoding for an exception from an LDC or STC instruction  
<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr">HDCR</a>.TDA describes the configuration settings for the trap that is reported using EC value `'000110'`.

<span id="fieldset_aarch32_hsr_fieldset_0_iss_fieldset_5">ISS encoding for an exception from an access to SIMD or floating-point functionality, resulting from HCPTR</span>  
<div id="aarch32_hsr_fieldset_0_iss_fieldset_5_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c52?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c52" />

</div>

Excludes exceptions that occur because Advanced SIMD and floating-point functionality is not implemented, or because the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.TGE or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1. These are reported with EC value `'000000'`.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_5_cv">CV, bit \[24\]</span>  
Condition code valid. Possible values of this bit are:

| **CV** | **Meaning**                  |
|--------|------------------------------|
| `'0'`  | The COND field is not valid. |
| `'1'`  | The COND field is valid.     |

When an A32 instruction is trapped, CV is set to 1.

When a T32 instruction is trapped, it is <span class="small">IMPLEMENTATION DEFINED</span> whether CV is set to 1 or set to 0. For more information, see the description of the COND field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_5_cond">COND, bits \[23:20\]</span>  
The condition code for the trapped instruction.

When an A32 instruction is trapped, CV is set to 1 and:

- If the instruction is conditional, COND is set to the condition code field value from the instruction.
- If the instruction is unconditional, COND is set to `'1110'`.

A conditional A32 instruction that is known to pass its condition code check can be presented either:

- With COND set to `'1110'`, the value for unconditional.
- With the COND value held in the instruction.

When a T32 instruction is trapped, it is <span class="small">IMPLEMENTATION DEFINED</span> whether:

- CV is set to 0 and COND is set to an <span class="small">UNKNOWN</span> value. Software must examine the SPSR.IT field to determine the condition, if any, of the T32 instruction.
- CV is set to 1 and COND is set to the condition code for the condition that applied to the instruction.

For an implementation that, for both T32 and A32 instructions, takes an exception on a trapped conditional instruction only if the instruction passes its condition code check, these definitions mean that when CV is set to 1 it is <span class="small">IMPLEMENTATION DEFINED</span> whether the COND field is set to `'1110'`, or to the value of any condition that applied to the instruction.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_5_reserved">Bits \[19:6\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_5_ta">TA, bit \[5\]</span>  
Indicates trapped use of Advanced SIMD functionality.

| **TA** | **Meaning**                                                             |
|--------|-------------------------------------------------------------------------|
| `'0'`  | Exception was not caused by trapped use of Advanced SIMD functionality. |
| `'1'`  | Exception was caused by trapped use of Advanced SIMD functionality.     |

Any use of an Advanced SIMD instruction that is not also a floating-point instruction that is trapped to Hyp mode because of a trap configured in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a> sets this bit to 1.

For a list of these instructions, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-3-Advanced-SIMD-and-floating-point-instructions/-E1-3-9-Controls-of-Advanced-SIMD-operation-that-do-not-apply-to-floating-point-operation?lang=en#cjahffie" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-3-Advanced-SIMD-and-floating-point-instructions/-E1-3-9-Controls-of-Advanced-SIMD-operation-that-do-not-apply-to-floating-point-operation?lang=en#cjahffie">‘Controls of Advanced SIMD operation that do not apply to floating-point operation’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch32_HSR_fieldset_0_ISS_fieldset_5_Reserved">Bit \[4\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_5_coproc">coproc, bits \[3:0\]</span>  
When the HSR.TA field returns the value 0, this field returns the value `'1010'`. Otherwise, this field is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Additional information for the ISS encoding for an exception from an access to SIMD or floating-point functionality, resulting from HCPTR  
The following fields describe the configuration settings for the traps that are reported using EC value `'000111'`:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a>.{TCP11, TCP10}, for Non-secure accesses to the SIMD and floating-point registers, trapped to EL2.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a>.TASE, for Non-secure accesses to Advanced SIMD functionality, trapped to EL2.

<span id="fieldset_aarch32_hsr_fieldset_0_iss_fieldset_6">ISS encoding for an exception from HVC or SVC instruction execution</span>  
<div id="aarch32_hsr_fieldset_0_iss_fieldset_6_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a350?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a350" />

</div>

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_6_reserved">Bits \[24:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_6_imm16">imm16, bits \[15:0\]</span>  
The value of the immediate field from the HVC or SVC instruction.

For an HVC instruction, this is the value of the imm16 field of the issued instruction.

For an SVC instruction:

- If the instruction is unconditional, then:
  - For the T32 instruction, this field is zero-extended from the imm8 field of the instruction.
  - For the A32 instruction, this field is the bottom 16 bits of the imm24 field of the instruction.
- For the T32 instruction, this field is zero-extended from the imm8 field of the instruction. For the A32 instruction, this field is the bottom 16 bits of the imm24 field of the instruction.
- If the instruction is conditional, this field is <span class="small">UNKNOWN</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Additional information for the ISS encoding for an exception from HVC or SVC instruction execution  
The HVC instruction is unconditional, and a conditional SVC instruction generates an exception only if it passes its condition code check. Therefore, the syndrome information for these exceptions does not require conditionality information.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-13-Handling-exceptions-that-are-taken-to-an-Exception-level-using-AArch32/-G1-13-6-Routing-exceptions-from-Non-secure-EL0-to-EL2?lang=en#beijjbdg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-13-Handling-exceptions-that-are-taken-to-an-Exception-level-using-AArch32/-G1-13-6-Routing-exceptions-from-Non-secure-EL0-to-EL2?lang=en#beijjbdg">‘Supervisor Call exception, when the value of HCR.TGE is 1’</a> describes the configuration settings for the trap reported with EC value `'010001'`.

<span id="fieldset_aarch32_hsr_fieldset_0_iss_fieldset_7">ISS encoding for an exception from SMC instruction execution</span>  
<div id="aarch32_hsr_fieldset_0_iss_fieldset_7_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d16?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d16" />

</div>

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_7_cv">CV, bit \[24\]</span>  
Condition code valid. Possible values of this bit are:

| **CV** | **Meaning**                  |
|--------|------------------------------|
| `'0'`  | The COND field is not valid. |
| `'1'`  | The COND field is valid.     |

When an A32 instruction is trapped, CV is set to 1.

When a T32 instruction is trapped, it is <span class="small">IMPLEMENTATION DEFINED</span> whether CV is set to 1 or set to 0. For more information, see the description of the COND field.

This field is valid only if CCKNOWNPASS is 1, otherwise it is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_7_cond">COND, bits \[23:20\]</span>  
The condition code for the trapped instruction.

When an A32 instruction is trapped, CV is set to 1 and:

- If the instruction is conditional, COND is set to the condition code field value from the instruction.
- If the instruction is unconditional, COND is set to `'1110'`.

A conditional A32 instruction that is known to pass its condition code check can be presented either:

- With COND set to `'1110'`, the value for unconditional.
- With the COND value held in the instruction.

When a T32 instruction is trapped, it is <span class="small">IMPLEMENTATION DEFINED</span> whether:

- CV is set to 0 and COND is set to an <span class="small">UNKNOWN</span> value. Software must examine the SPSR.IT field to determine the condition, if any, of the T32 instruction.
- CV is set to 1 and COND is set to the condition code for the condition that applied to the instruction.

For an implementation that, for both T32 and A32 instructions, takes an exception on a trapped conditional instruction only if the instruction passes its condition code check, these definitions mean that when CV is set to 1 it is <span class="small">IMPLEMENTATION DEFINED</span> whether the COND field is set to `'1110'`, or to the value of any condition that applied to the instruction.

This field is valid only if CCKNOWNPASS is 1, otherwise it is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_7_ccknownpass">CCKNOWNPASS, bit \[19\]</span>  
Indicates whether the instruction might have failed its condition code check.

| **CCKNOWNPASS** | **Meaning**                                                                                |
|-----------------|--------------------------------------------------------------------------------------------|
| `'0'`           | The instruction was unconditional, or was conditional and passed its condition code check. |
| `'1'`           | The instruction was conditional, and might have failed its condition code check.           |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_7_reserved">Bits \[18:0\]</span>  
Reserved, <span class="small">RES0</span>.

Additional information for the ISS encoding for an exception from SMC instruction execution  
<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.TSC describes the configuration settings for this trap for instructions executed in Non-secure EL1.

<span id="fieldset_aarch32_hsr_fieldset_0_iss_fieldset_8">ISS encoding for an exception from a Prefetch Abort</span>  
<div id="aarch32_hsr_fieldset_0_iss_fieldset_8_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1ae?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1ae" />

</div>

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_8_reserved">Bits \[24:11\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_8_fnv">FnV, bit \[10\]</span>  
FAR not Valid, for a synchronous External abort other than a synchronous External abort on a translation table walk.

| **FnV** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-68-HIFAR--Hyp-Instruction-Fault-Address-Register?lang=en#reg_aarch32_hifar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-68-HIFAR--Hyp-Instruction-Fault-Address-Register?lang=en#reg_aarch32_hifar">HIFAR</a> is valid.                                                            |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-68-HIFAR--Hyp-Instruction-Fault-Address-Register?lang=en#reg_aarch32_hifar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-68-HIFAR--Hyp-Instruction-Fault-Address-Register?lang=en#reg_aarch32_hifar">HIFAR</a> is not valid, and holds an <span class="small">UNKNOWN</span> value. |

This field is valid only if the IFSC code is `'010000'`. It is <span class="small">RES0</span> for all other aborts.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_8_ea">EA, bit \[9\]</span>  
External abort type. This bit can provide an <span class="small">IMPLEMENTATION DEFINED</span> classification of External aborts.

For any abort other than an External abort this bit returns a value of 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch32_HSR_fieldset_0_ISS_fieldset_8_Reserved">Bit \[8\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_8_s1ptw">S1PTW, bit \[7\]</span>  
For a stage 2 fault, indicates whether the fault was a stage 2 fault on an access made for a stage 1 translation table walk:

| **S1PTW** | **Meaning**                                                                         |
|-----------|-------------------------------------------------------------------------------------|
| `'0'`     | Fault not on a stage 2 translation for a stage 1 translation table walk.            |
| `'1'`     | Fault on the stage 2 translation of an access for a stage 1 translation table walk. |

For any abort other than a stage 2 fault this bit is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[6\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_8_ifsc">IFSC, bits \[5:0\]</span>  
Instruction Fault Status Code. Possible values of this field are:

| **IFSC**   | **Meaning**                                                                          | **Applies when**                 |
|------------|--------------------------------------------------------------------------------------|----------------------------------|
| `'000000'` | Address size fault in translation table base register.                               |                                  |
| `'000001'` | Address size fault, level 1.                                                         |                                  |
| `'000010'` | Address size fault, level 2.                                                         |                                  |
| `'000011'` | Address size fault, level 3.                                                         |                                  |
| `'000101'` | Translation fault, level 1.                                                          |                                  |
| `'000110'` | Translation fault, level 2.                                                          |                                  |
| `'000111'` | Translation fault, level 3.                                                          |                                  |
| `'001001'` | Access flag fault, level 1.                                                          |                                  |
| `'001010'` | Access flag fault, level 2.                                                          |                                  |
| `'001011'` | Access flag fault, level 3.                                                          |                                  |
| `'001101'` | Permission fault, level 1.                                                           |                                  |
| `'001110'` | Permission fault, level 2.                                                           |                                  |
| `'001111'` | Permission fault, level 3.                                                           |                                  |
| `'010000'` | Synchronous External abort, not on translation table walk.                           |                                  |
| `'010101'` | Synchronous External abort on translation table walk, level 1.                       |                                  |
| `'010110'` | Synchronous External abort on translation table walk, level 2.                       |                                  |
| `'010111'` | Synchronous External abort on translation table walk, level 3.                       |                                  |
| `'011000'` | Synchronous parity or ECC error on memory access, not on translation table walk.     | When FEAT_RAS is not implemented |
| `'011101'` | Synchronous parity or ECC error on memory access on translation table walk, level 1. | When FEAT_RAS is not implemented |
| `'011110'` | Synchronous parity or ECC error on memory access on translation table walk, level 2. | When FEAT_RAS is not implemented |
| `'011111'` | Synchronous parity or ECC error on memory access on translation table walk, level 3. | When FEAT_RAS is not implemented |
| `'100010'` | Debug exception.                                                                     |                                  |
| `'110000'` | TLB conflict abort.                                                                  |                                  |

All other values are reserved.

For more information about the lookup level associated with a fault, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation/-G5-12-3-Fault-reporting-in-PL1-modes?lang=en#beiegeff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation/-G5-12-3-Fault-reporting-in-PL1-modes?lang=en#beiegeff">‘The level associated with MMU faults on a Long-descriptor translation table lookup’</a>.

If the S1PTW bit is set, then the level refers the level of the stage2 translation that is translating a stage 1 translation walk.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Additional information for the ISS encoding for an exception from a Prefetch Abort  
The following sections describe cases where Prefetch Abort exceptions can be routed to Hyp mode, generating exceptions that are reported in the HSR with EC value `'100000'`:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-13-Handling-exceptions-that-are-taken-to-an-Exception-level-using-AArch32/-G1-13-6-Routing-exceptions-from-Non-secure-EL0-to-EL2?lang=en#beibebfj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-13-Handling-exceptions-that-are-taken-to-an-Exception-level-using-AArch32/-G1-13-6-Routing-exceptions-from-Non-secure-EL0-to-EL2?lang=en#beibebfj">‘Abort exceptions, when the value of HCR.TGE is 1’</a>.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-13-Handling-exceptions-that-are-taken-to-an-Exception-level-using-AArch32/-G1-13-7-Routing-debug-exceptions-to-EL2-using-AArch32?lang=en#beijccii" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-13-Handling-exceptions-that-are-taken-to-an-Exception-level-using-AArch32/-G1-13-7-Routing-debug-exceptions-to-EL2-using-AArch32?lang=en#beijccii">‘Routing debug exceptions to EL2 using AArch32’</a>.

<span id="fieldset_aarch32_hsr_fieldset_0_iss_fieldset_9">ISS encoding for an exception from an Illegal state or PC alignment fault</span>  
<div id="aarch32_hsr_fieldset_0_iss_fieldset_9_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b86?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b86" />

</div>

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_9_reserved">Bits \[24:0\]</span>  
Reserved, <span class="small">RES0</span>.

Additional information for the ISS encoding for an exception from an Illegal state or PC alignment fault  
For more information about the Illegal state exception, see:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE/-G1-11-3-Illegal-changes-to-PSTATE-M?lang=en#chddfige" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE/-G1-11-3-Illegal-changes-to-PSTATE-M?lang=en#chddfige">‘Illegal changes to PSTATE.M’</a>.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb">‘Illegal return events from AArch32 state’</a>.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-4-Legal-returns-that-set-PSTATE-IL-to-1?lang=en#chddaedf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-4-Legal-returns-that-set-PSTATE-IL-to-1?lang=en#chddaedf">‘Legal returns that set PSTATE.IL to 1’</a>.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-5-The-Illegal-Execution-state-exception?lang=en#chdffbac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-5-The-Illegal-Execution-state-exception?lang=en#chdffbac">‘The Illegal Execution state exception’</a>.

For more information about the PC alignment fault exception, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-5-Branching-to-an-unaligned-PC?lang=en#ceggjfid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-5-Branching-to-an-unaligned-PC?lang=en#ceggjfid">‘Branching to an unaligned PC’</a>.

<span id="fieldset_aarch32_hsr_fieldset_0_iss_fieldset_10">ISS encoding for an exception from a Data Abort</span>  
<div id="aarch32_hsr_fieldset_0_iss_fieldset_10_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89fae?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89fae" />

</div>

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_10_isv">ISV, bit \[24\]</span>  
Instruction Syndrome Valid. Indicates whether the syndrome information in ISS\[23:14\] is valid.

| **ISV** | **Meaning**                                                                      |
|---------|----------------------------------------------------------------------------------|
| `'0'`   | No valid instruction syndrome. ISS\[23:14\] are <span class="small">RES0</span>. |
| `'1'`   | ISS\[23:14\] hold a valid instruction syndrome.                                  |

This bit is 0 for all faults except Data Abort exceptions generated by stage 2 address translations for which all the following apply to the instruction that generated the Data Abort exception:

- The instruction is an LDR, LDA, LDRT, LDRSH, LDRSHT, LDRH, LDAH, LDRHT, LDRSB, LDRSBT, LDRB, LDAB, LDRBT, STR, STL, STRT, STRH, STLH, STRHT, STRB, STLB, or STRBT instruction.
- The instruction is not performing register writeback.
- The instruction is not using the PC as a source or destination register.

For these cases, ISV is <span class="small">UNKNOWN</span> if the exception was generated in Debug state in Memory access mode, as described in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H4-The-Debug-Communication-Channel-and-Instruction-Transfer-Register/-H4-3-DCC-and-ITR-access-modes/-H4-3-2-Memory-access-mode?lang=en#babdaghi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H4-The-Debug-Communication-Channel-and-Instruction-Transfer-Register/-H4-3-DCC-and-ITR-access-modes/-H4-3-2-Memory-access-mode?lang=en#babdaghi">‘Data Abort exceptions in Memory access mode’</a>, and otherwise indicates whether ISS\[23:14\] hold a valid syndrome.

> #### Note
>
> In the A32 instruction set, LDR\*T and STR\*T instructions always perform register writeback and therefore never return a valid instruction syndrome.

When FEAT_RAS is implemented, ISV is 0 for any synchronous External abort.

ISV is set to 0 on a stage 2 abort on a stage 1 translation table walk.

When FEAT_RAS is not implemented, it is <span class="small">IMPLEMENTATION DEFINED</span> whether ISV is set to 1 or 0 on a synchronous External abort on a stage 2 translation table walk.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_10_sas">SAS, bits \[23:22\]</span>  
Syndrome Access Size. When ISV is 1, indicates the size of the access attempted by the faulting operation.

| **SAS** | **Meaning** |
|---------|-------------|
| `'00'`  | Byte        |
| `'01'`  | Halfword    |
| `'10'`  | Word        |
| `'11'`  | Doubleword  |

This field is <span class="small">UNKNOWN</span> when the value of ISV is <span class="small">UNKNOWN</span>.

This field is <span class="small">RES0</span> when the value of ISV is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_10_sse">SSE, bit \[21\]</span>  
Syndrome Sign Extend. When ISV is 1, for a byte, halfword, or word load operation, indicates whether the data item must be sign extended. For these cases, the possible values of this bit are:

| **SSE** | **Meaning**                      |
|---------|----------------------------------|
| `'0'`   | Sign-extension not required.     |
| `'1'`   | Data item must be sign-extended. |

For all other operations this bit is 0.

This field is <span class="small">UNKNOWN</span> when the value of ISV is <span class="small">UNKNOWN</span>.

This field is <span class="small">RES0</span> when the value of ISV is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_10_reserved">Bit \[20\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_10_srt">SRT, bits \[19:16\]</span>  
Syndrome Register Transfer. When ISV is 1, the register number of the Rt operand of the faulting instruction.

This field is <span class="small">UNKNOWN</span> when the value of ISV is <span class="small">UNKNOWN</span>.

This field is <span class="small">RES0</span> when the value of ISV is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch32_HSR_fieldset_0_ISS_fieldset_10_Reserved">Bit \[15\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_10_ar">AR, bit \[14\]</span>  
Acquire/Release. When ISV is 1, the possible values of this bit are:

| **AR** | **Meaning**                                         |
|--------|-----------------------------------------------------|
| `'0'`  | Instruction did not have acquire/release semantics. |
| `'1'`  | Instruction did have acquire/release semantics.     |

This field is <span class="small">UNKNOWN</span> when the value of ISV is <span class="small">UNKNOWN</span>.

This field is <span class="small">RES0</span> when the value of ISV is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[13:12\]  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch32_hsr_fieldset_0_iss_fieldset_10_conditional">Bits \[11:10\]</span>  
When FEAT_RAS is implemented:  
<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_10_conditional_11_10_when_feat_ras_is_implemented__aet">AET, bits \[11:10\]</span>  
Asynchronous Error Type. When DFSC is `'010001'`, describes the PE error state after taking the SError exception.

| **AET** | **Meaning**                |
|---------|----------------------------|
| `'00'`  | Uncontainable (UC).        |
| `'01'`  | Unrecoverable state (UEU). |
| `'10'`  | Restartable state (UEO).   |
| `'11'`  | Recoverable state (UER).   |

On a synchronous Data Abort exception, this field is <span class="small">RES0</span>.

In the event of multiple errors taken as a single SError exception, the overall PE error state is reported.

> #### Note
>
> Software can use this information to determine what recovery might be possible. The recovery software must also examine any implemented fault records to determine the location and extent of the error.

When FEAT_RAS is not implemented, or when DFSC is not `'010001'`:

- Bit\[11\] is <span class="small">RES0</span>.
- Bit\[10\] forms the FnV field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch32_hsr_fieldset_0_iss_fieldset_10_conditional_conditional">Otherwise</span>  
<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_10_conditional_conditional_reserved">Bit \[11\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_10_conditional_conditional_fnv">FnV, bit \[10\]</span>  
FAR not Valid, for a synchronous External abort other than a synchronous External abort on a translation table walk.

| **FnV** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-67-HDFAR--Hyp-Data-Fault-Address-Register?lang=en#reg_aarch32_hdfar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-67-HDFAR--Hyp-Data-Fault-Address-Register?lang=en#reg_aarch32_hdfar">HDFAR</a> is valid.                                                            |
| `'1'`   | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-67-HDFAR--Hyp-Data-Fault-Address-Register?lang=en#reg_aarch32_hdfar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-67-HDFAR--Hyp-Data-Fault-Address-Register?lang=en#reg_aarch32_hdfar">HDFAR</a> is not valid, and holds an <span class="small">UNKNOWN</span> value. |

When FEAT_RAS is not implemented, this field is valid only if DFSC is `'010000'`. It is <span class="small">RES0</span> for all other aborts.

When FEAT_RAS is implemented:

- If DFSC is `'010000'`, this field is valid.
- If DFSC is `'010001'`, this bit forms part of the AET field, becoming AET\[0\].
- This field is <span class="small">RES0</span> for all other aborts.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_10_ea">EA, bit \[9\]</span>  
External Abort type. This bit can provide an <span class="small">IMPLEMENTATION DEFINED</span> classification of External aborts.

For any abort other than an External abort this bit returns a value of 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_10_cm">CM, bit \[8\]</span>  
Cache Maintenance. For a synchronous fault, identifies fault that comes from a cache maintenance or address translation instruction. For synchronous faults, the possible values of this bit are:

| **CM** | **Meaning**                                                                    |
|--------|--------------------------------------------------------------------------------|
| `'0'`  | Fault not generated by a cache maintenance or address translation instruction. |
| `'1'`  | Fault generated by a cache maintenance or address translation instruction.     |

For an asynchronous Data Abort exception, this bit is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_10_s1ptw">S1PTW, bit \[7\]</span>  
For a stage 2 fault, indicates whether the fault was a stage 2 fault on an access made for a stage 1 translation table walk:

| **S1PTW** | **Meaning**                                                                         |
|-----------|-------------------------------------------------------------------------------------|
| `'0'`     | Fault not on a stage 2 translation for a stage 1 translation table walk.            |
| `'1'`     | Fault on the stage 2 translation of an access for a stage 1 translation table walk. |

For any abort other than a stage 2 fault this bit is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_10_wnr">WnR, bit \[6\]</span>  
Write not Read. Indicates whether a synchronous abort was caused by a write instruction or a read instruction.

| **WnR** | **Meaning**                          |
|---------|--------------------------------------|
| `'0'`   | Abort caused by a read instruction.  |
| `'1'`   | Abort caused by a write instruction. |

For faults on cache maintenance and address translation instructions, this bit always returns a value of 1.

On an asynchronous Data Abort exception:

- When FEAT_RAS is not implemented, this bit is <span class="small">UNKNOWN</span>.
- When FEAT_RAS is implemented, this bit is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_hsr_fieldset_0_iss_fieldset_10_dfsc">DFSC, bits \[5:0\]</span>  
Data Fault Status Code. Possible values of this field are:

| **DFSC**   | **Meaning**                                                                             | **Applies when**                 |
|------------|-----------------------------------------------------------------------------------------|----------------------------------|
| `'000000'` | Address size fault in translation table base register.                                  |                                  |
| `'000001'` | Address size fault, level 1.                                                            |                                  |
| `'000010'` | Address size fault, level 2.                                                            |                                  |
| `'000011'` | Address size fault, level 3.                                                            |                                  |
| `'000101'` | Translation fault, level 1.                                                             |                                  |
| `'000110'` | Translation fault, level 2.                                                             |                                  |
| `'000111'` | Translation fault, level 3.                                                             |                                  |
| `'001001'` | Access flag fault, level 1.                                                             |                                  |
| `'001010'` | Access flag fault, level 2.                                                             |                                  |
| `'001011'` | Access flag fault, level 3.                                                             |                                  |
| `'001101'` | Permission fault, level 1.                                                              |                                  |
| `'001110'` | Permission fault, level 2.                                                              |                                  |
| `'001111'` | Permission fault, level 3.                                                              |                                  |
| `'010000'` | Synchronous External abort, not on translation table walk.                              |                                  |
| `'010001'` | Asynchronous SError exception.                                                          |                                  |
| `'010101'` | Synchronous External abort on translation table walk, level 1.                          |                                  |
| `'010110'` | Synchronous External abort on translation table walk, level 2.                          |                                  |
| `'010111'` | Synchronous External abort on translation table walk, level 3.                          |                                  |
| `'011000'` | Synchronous parity or ECC error on memory access, not on translation table walk.        | When FEAT_RAS is not implemented |
| `'011001'` | Asynchronous SError exception, from a parity or ECC error on memory access.             | When FEAT_RAS is not implemented |
| `'011101'` | Synchronous parity or ECC error on memory access on translation table walk, level 1.    | When FEAT_RAS is not implemented |
| `'011110'` | Synchronous parity or ECC error on memory access on translation table walk, level 2.    | When FEAT_RAS is not implemented |
| `'011111'` | Synchronous parity or ECC error on memory access on translation table walk, level 3.    | When FEAT_RAS is not implemented |
| `'100001'` | Alignment fault.                                                                        |                                  |
| `'100010'` | Debug exception.                                                                        |                                  |
| `'110000'` | TLB conflict abort.                                                                     |                                  |
| `'110100'` | <span class="small">IMPLEMENTATION DEFINED</span> fault (Lockdown).                     |                                  |
| `'110101'` | <span class="small">IMPLEMENTATION DEFINED</span> fault (Unsupported Exclusive access). |                                  |

All other values are reserved.

For more information about the lookup level associated with a fault, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation/-G5-12-3-Fault-reporting-in-PL1-modes?lang=en#beiegeff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation/-G5-12-3-Fault-reporting-in-PL1-modes?lang=en#beiegeff">‘The level associated with MMU faults on a Long-descriptor translation table lookup’</a>.

If the S1PTW bit is set, then the level refers the level of the stage2 translation that is translating a stage 1 translation walk.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Additional information for the ISS encoding for an exception from a Data Abort  
The following describe cases where Data Abort exceptions can be routed to Hyp mode, generating exceptions that are reported in the HSR with EC value `'100100'`:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-13-Handling-exceptions-that-are-taken-to-an-Exception-level-using-AArch32/-G1-13-6-Routing-exceptions-from-Non-secure-EL0-to-EL2?lang=en#beibebfj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-13-Handling-exceptions-that-are-taken-to-an-Exception-level-using-AArch32/-G1-13-6-Routing-exceptions-from-Non-secure-EL0-to-EL2?lang=en#beibebfj">‘Abort exceptions, when the value of HCR.TGE is 1’</a>.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-13-Handling-exceptions-that-are-taken-to-an-Exception-level-using-AArch32/-G1-13-7-Routing-debug-exceptions-to-EL2-using-AArch32?lang=en#beijccii" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-13-Handling-exceptions-that-are-taken-to-an-Exception-level-using-AArch32/-G1-13-7-Routing-debug-exceptions-to-EL2-using-AArch32?lang=en#beijccii">‘Routing debug exceptions to EL2 using AArch32’</a>.

The following describe cases that can cause a Data Abort exception that is taken to Hyp mode, and reported in the HSR with EC value of `'100000'` or `'100100'`:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-6-Memory-access-control/-G5-6-6-Hyp-mode-control-of-Non-secure-access-permissions?lang=en#beicehag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-6-Memory-access-control/-G5-6-6-Hyp-mode-control-of-Non-secure-access-permissions?lang=en#beicehag">‘Hyp mode control of Non-secure access permissions’</a>.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation/-G5-12-5-Reporting-exceptions-taken-to-Hyp-mode?lang=en#beigbceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation/-G5-12-5-Reporting-exceptions-taken-to-Hyp-mode?lang=en#beigbceg">‘Memory fault reporting in Hyp mode’</a>.

###### Accessing HSR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'100'`  | `'0101'` | `'0010'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL2) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T5 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T5 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadHSR();
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            Undefined();
        else
            R(t) = DirectReadHSR();
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'100'`  | `'0101'` | `'0010'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL2) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T5 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T5 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteHSR(R(t));
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            Undefined();
        else
            DirectWriteHSR(R(t));
        end;
    end;
