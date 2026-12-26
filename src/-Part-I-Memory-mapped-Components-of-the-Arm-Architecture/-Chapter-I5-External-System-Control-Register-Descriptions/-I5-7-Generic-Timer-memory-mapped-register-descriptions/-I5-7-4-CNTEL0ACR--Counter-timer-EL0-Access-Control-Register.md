##### ​I5.7.4
CNTEL0ACR, Counter-timer EL0 Access Control Register

##### I5.7.4 CNTEL0ACR, Counter-timer EL0 Access Control Register

The CNTEL0ACR characteristics are:

Purpose  
An implementation of CNTEL0ACR in the frame at CNTBaseN controls whether the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-13-CNTPCT--Counter-timer-Physical-Count?lang=en#reg_ext_cntpct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-13-CNTPCT--Counter-timer-Physical-Count?lang=en#reg_ext_cntpct">CNTPCT</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct">CNTVCT</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq">CNTFRQ</a>, EL1 Physical Timer, and Virtual Timer registers are visible in the frame at CNTEL0BaseN.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether CNTEL0ACR is implemented in the Core power domain or in the Debug power domain.

Implementation of this register is <span class="small">OPTIONAL</span>.

For more information, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf">‘Power and reset domains for the system level implementation of the Generic Timer’</a>.

<!-- -->

Attributes  
CNTEL0ACR is a 32-bit register.

###### Field descriptions

<div id="ext_cntel0acr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a043?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a043" />

</div>

<span id="field_ext_cntel0acr_fieldset_0_reserved">Bits \[31:10\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_cntel0acr_fieldset_0_el0pten">EL0PTEN, bit \[9\]</span>  
Second view read/write access control for the EL1 Physical Timer registers. This bit controls whether the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-11-CNTP-CVAL--Counter-timer-Physical-Timer-CompareValue?lang=en#reg_ext_cntp_cval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-11-CNTP-CVAL--Counter-timer-Physical-Timer-CompareValue?lang=en#reg_ext_cntp_cval">CNTP_CVAL</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-12-CNTP-TVAL--Counter-timer-Physical-Timer-TimerValue?lang=en#reg_ext_cntp_tval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-12-CNTP-TVAL--Counter-timer-Physical-Timer-TimerValue?lang=en#reg_ext_cntp_tval">CNTP_TVAL</a>, and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-10-CNTP-CTL--Counter-timer-Physical-Timer-Control?lang=en#reg_ext_cntp_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-10-CNTP-CTL--Counter-timer-Physical-Timer-Control?lang=en#reg_ext_cntp_ctl">CNTP_CTL</a> registers in the current CNTBaseN frame are also accessible in the corresponding CNTEL0BaseN frame.

| **EL0PTEN** | **Meaning**                                                                                                          |
|-------------|----------------------------------------------------------------------------------------------------------------------|
| `'0'`       | No access. Registers are <span class="small">RES0</span> in the second view.                                         |
| `'1'`       | Access permitted. If the registers are accessible in the current frame, then they are accessible in the second view. |

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_cntel0acr_fieldset_0_el0vten">EL0VTEN, bit \[8\]</span>  
Second view read/write access control for the Virtual Timer registers. This bit controls whether the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-18-CNTV-CVAL--Counter-timer-Virtual-Timer-CompareValue?lang=en#reg_ext_cntv_cval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-18-CNTV-CVAL--Counter-timer-Virtual-Timer-CompareValue?lang=en#reg_ext_cntv_cval">CNTV_CVAL</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-19-CNTV-TVAL--Counter-timer-Virtual-Timer-TimerValue?lang=en#reg_ext_cntv_tval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-19-CNTV-TVAL--Counter-timer-Virtual-Timer-TimerValue?lang=en#reg_ext_cntv_tval">CNTV_TVAL</a>, and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-17-CNTV-CTL--Counter-timer-Virtual-Timer-Control?lang=en#reg_ext_cntv_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-17-CNTV-CTL--Counter-timer-Virtual-Timer-Control?lang=en#reg_ext_cntv_ctl">CNTV_CTL</a> registers in the current CNTBaseN frame are also accessible in the corresponding CNTEL0BaseN frame.

| **EL0VTEN** | **Meaning**                                                                                                          |
|-------------|----------------------------------------------------------------------------------------------------------------------|
| `'0'`       | No access. Registers are <span class="small">RES0</span> in the second view.                                         |
| `'1'`       | Access permitted. If the registers are accessible in the current frame, then they are accessible in the second view. |

The definition of this bit means that, if the Virtual Timer registers are not implemented in the current CNTBaseN frame, then the Virtual Timer register addresses are <span class="small">RES0</span> in the corresponding CNTEL0BaseN frame, regardless of the value of this bit.

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_CNTEL0ACR_fieldset_0_Reserved">Bits \[7:2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_cntel0acr_fieldset_0_el0vcten">EL0VCTEN, bit \[1\]</span>  
Second view read access control for <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct">CNTVCT</a> and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq">CNTFRQ</a>.

<table>
<thead>
<tr class="header">
<th><strong>EL0VCTEN</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct">CNTVCT</a> is not visible in the second view.</p>
<p>If EL0PCTEN is set to 0, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq">CNTFRQ</a> is not visible in the second view.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Access permitted. If <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct">CNTVCT</a> and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq">CNTFRQ</a> are visible in the current frame, then they are visible in the second view.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_cntel0acr_fieldset_0_el0pcten">EL0PCTEN, bit \[0\]</span>  
Second view read access control for <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-13-CNTPCT--Counter-timer-Physical-Count?lang=en#reg_ext_cntpct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-13-CNTPCT--Counter-timer-Physical-Count?lang=en#reg_ext_cntpct">CNTPCT</a> and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq">CNTFRQ</a>.

<table>
<thead>
<tr class="header">
<th><strong>EL0PCTEN</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-13-CNTPCT--Counter-timer-Physical-Count?lang=en#reg_ext_cntpct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-13-CNTPCT--Counter-timer-Physical-Count?lang=en#reg_ext_cntpct">CNTPCT</a> is not visible in the second view.</p>
<p>If EL0VCTEN is set to 0, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq">CNTFRQ</a> is not visible in the second view.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Access permitted. If <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-13-CNTPCT--Counter-timer-Physical-Count?lang=en#reg_ext_cntpct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-13-CNTPCT--Counter-timer-Physical-Count?lang=en#reg_ext_cntpct">CNTPCT</a> and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq">CNTFRQ</a> are visible in the current frame, then they are visible in the second view.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTEL0ACR

CNTEL0ACR can be implemented in any implemented CNTBaseN frame.

<a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-2-The-CNTBaseN-and-CNTEL0BaseN-frames?lang=en#cegdfjag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-2-The-CNTBaseN-and-CNTEL0BaseN-frames?lang=en#cegdfjag">‘CNTCTLBase status and control fields for the CNTBaseN and CNTEL0BaseN frames’</a> describes the status fields that identify whether a CNTBaseN frame is implemented, and for an implemented frame:

- Whether the CNTBaseN frame has virtual timer capability.
- Whether the corresponding CNTEL0BaseN frame is implemented.
- For an implementation that supports the Realm Management Extension, whether the CNTBaseN frame, and any corresponding CNTEL0BaseN frame, is accessible by Root and Realm accesses.
- For an implementation that recognizes two Security states, whether the CNTBaseN frame, and any corresponding CNTEL0BaseN frame, is accessible by Non-secure accesses. The CNTBaseN frame is always accessible by Secure accesses.

If CNTEL0ACR is not implemented in an implemented CNTBaseN frame:

- The register location in that frame is RAZ/WI.
- If the corresponding CNTEL0BaseN frame is implemented, the registers <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq">CNTFRQ</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-10-CNTP-CTL--Counter-timer-Physical-Timer-Control?lang=en#reg_ext_cntp_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-10-CNTP-CTL--Counter-timer-Physical-Timer-Control?lang=en#reg_ext_cntp_ctl">CNTP_CTL</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-11-CNTP-CVAL--Counter-timer-Physical-Timer-CompareValue?lang=en#reg_ext_cntp_cval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-11-CNTP-CVAL--Counter-timer-Physical-Timer-CompareValue?lang=en#reg_ext_cntp_cval">CNTP_CVAL</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-12-CNTP-TVAL--Counter-timer-Physical-Timer-TimerValue?lang=en#reg_ext_cntp_tval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-12-CNTP-TVAL--Counter-timer-Physical-Timer-TimerValue?lang=en#reg_ext_cntp_tval">CNTP_TVAL</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-13-CNTPCT--Counter-timer-Physical-Count?lang=en#reg_ext_cntpct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-13-CNTPCT--Counter-timer-Physical-Count?lang=en#reg_ext_cntpct">CNTPCT</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-17-CNTV-CTL--Counter-timer-Virtual-Timer-Control?lang=en#reg_ext_cntv_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-17-CNTV-CTL--Counter-timer-Virtual-Timer-Control?lang=en#reg_ext_cntv_ctl">CNTV_CTL</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-18-CNTV-CVAL--Counter-timer-Virtual-Timer-CompareValue?lang=en#reg_ext_cntv_cval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-18-CNTV-CVAL--Counter-timer-Virtual-Timer-CompareValue?lang=en#reg_ext_cntv_cval">CNTV_CVAL</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-19-CNTV-TVAL--Counter-timer-Virtual-Timer-TimerValue?lang=en#reg_ext_cntv_tval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-19-CNTV-TVAL--Counter-timer-Virtual-Timer-TimerValue?lang=en#reg_ext_cntv_tval">CNTV_TVAL</a>, and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct">CNTVCT</a> are not visible and accesses are RAZ/WI in that frame.

CNTEL0ACR can be accessed through the memory-mapped interfaces:

| **Component** | **Frame** | **Offset** | **Instance** |
|---------------|-----------|------------|--------------|
| Timer         | CNTBaseN  | `0x014`    | CNTEL0ACR    |

Accesses to this register are RW.
