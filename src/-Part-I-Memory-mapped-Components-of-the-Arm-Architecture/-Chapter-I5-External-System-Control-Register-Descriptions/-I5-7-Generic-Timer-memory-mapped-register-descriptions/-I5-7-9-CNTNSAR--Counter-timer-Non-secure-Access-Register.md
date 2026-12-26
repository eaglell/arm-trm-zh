##### ​I5.7.9
CNTNSAR, Counter-timer Non-secure Access Register

##### I5.7.9 CNTNSAR, Counter-timer Non-secure Access Register

The CNTNSAR characteristics are:

Purpose  
Provides the highest-level control of whether frames CNTBaseN and CNTEL0BaseN are accessible by Non-secure accesses.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether CNTNSAR is implemented in the Core power domain or in the Debug power domain.

For more information, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf">‘Power and reset domains for the system level implementation of the Generic Timer’</a>.

<!-- -->

Attributes  
CNTNSAR is a 32-bit register.

###### Field descriptions

<div id="ext_cntnsar_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b265?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b265" />

</div>

<span id="field_ext_cntnsar_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_cntnsar_fieldset_0_nsn">NS\<n\>, bit \[n\], for n = 7 to 0</span>  
Non-secure access to frame n.

<table>
<thead>
<tr class="header">
<th><strong>NS&lt;n&gt;</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>Secure access only. Behaves as <span class="small">RES0</span> to Non-secure accesses.</p>
<p>If FEAT_RME is implemented, it is <span class="small">IMPLEMENTATION DEFINED</span> whether Root accesses to the specified registers are permitted or behave as <span class="small">RES0</span>. For Realm accesses, the specified registers behave as <span class="small">RES0</span>.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Secure and Non-secure accesses permitted.</p>
<p>If FEAT_RME is implemented, it is <span class="small">IMPLEMENTATION DEFINED</span> whether Root and Realm accesses to the specified registers are permitted. If not permitted, the specified registers behave as <span class="small">RES0</span> for Root and Realm accesses.</p></td>
</tr>
</tbody>
</table>

This bit also determines whether, in the CNTCTLBase frame, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-1-CNTACR-n---Counter-timer-Access-Control-Registers--n---0---7?lang=en#reg_ext_cntacrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-1-CNTACR-n---Counter-timer-Access-Control-Registers--n---0---7?lang=en#reg_ext_cntacrn">CNTACR&lt;n&gt;</a> and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-22-CNTVOFF-n---Counter-timer-Virtual-Offsets--n---0---7?lang=en#reg_ext_cntvoffn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-22-CNTVOFF-n---Counter-timer-Virtual-Offsets--n---0---7?lang=en#reg_ext_cntvoffn">CNTVOFF&lt;n&gt;</a> are accessible to Non-secure accesses.

If frame CNTBase\<n\>:

- Is not implemented, then NS\<n\> is <span class="small">RES0</span>.
- Is not Configurable access, and is accessible only by Secure accesses, then NS\<n\> is <span class="small">RES0</span>.
- Is not Configurable access, and is accessible by both Secure and Non-secure accesses, then NS\<n\> is <span class="small">RES1</span>.

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTNSAR

In a system that supports the Realm Management Extension, this register is accessible as follows:

- For Root accesses, it is <span class="small">IMPLEMENTATION DEFINED</span> whether accesses to the register are permitted or behave as <span class="small">RES0</span>.
- For Realm accesses, this register behaves as <span class="small">RES0</span>.

In a system that recognizes two Security states, this register is only accessible by Secure accesses.

CNTNSAR can be accessed through the memory-mapped interfaces:

| **Component** | **Frame**  | **Offset** | **Instance** |
|---------------|------------|------------|--------------|
| Timer         | CNTCTLBase | `0x004`    | CNTNSAR      |

Accesses to this register are RW.
