##### ​D24.4.11
TRCACATR<n>, Trace Address Comparator Access Type Register
<n>, n = 0 - 15

##### D24.4.11 TRCACATR\<n\>, Trace Address Comparator Access Type Register \<n\>, n = 0 - 15

The TRCACATR\<n\> characteristics are:

Purpose  
Defines the type of access for the corresponding <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-12-TRCACVR-n---Trace-Address-Comparator-Value-Register--n---n---0---15?lang=en#reg_aarch64_trcacvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-12-TRCACVR-n---Trace-Address-Comparator-Value-Register--n---n---0---15?lang=en#reg_aarch64_trcacvrn">TRCACVR&lt;n&gt;</a> Register. This register configures the context type, Exception levels, alignment, masking that is applied by the Address Comparator, and how the Address Comparator behaves when it is one half of an Address Range Comparator.

<!-- -->

Configuration  
AArch64 System register TRCACATR\<n\> bits \[63:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-1-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_ext_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-1-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_ext_trcacatrn">TRCACATR&lt;n&gt;[63:0]</a>.

This register is present only when FEAT_ETE is implemented and System register access to the trace unit registers is implemented. Otherwise, direct accesses to TRCACATR\<n\> are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TRCACATR\<n\> is a 64-bit register.

###### Field descriptions

<div id="aarch64_trcacatr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a8a5?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a8a5" />

</div>

<span id="field_aarch64_trcacatr_fieldset_0_reserved">Bits \[63:19\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcacatr_fieldset_0_exlevel_rl_el2">EXLEVEL_RL_EL2, bit \[18\]</span>  
<span id="field_aarch64_trcacatr_fieldset_0_exlevel_rl_el2_exlevel_rl_el2">When FEAT_RME is implemented:</span>  
Realm EL2 address comparison control. Controls whether a comparison can occur at EL2 in Realm state.

<table>
<thead>
<tr class="header">
<th><strong>EXLEVEL_RL_EL2</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;n&gt;</a>.EXLEVEL_NS_EL2 is 0 the Address Comparator performs comparisons in Realm EL2.</p>
<p>When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;n&gt;</a>.EXLEVEL_NS_EL2 is 1 the Address Comparator does not perform comparisons in Realm EL2.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;n&gt;</a>.EXLEVEL_NS_EL2 is 0 the Address Comparator does not perform comparisons in Realm EL2.</p>
<p>When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;n&gt;</a>.EXLEVEL_NS_EL2 is 1 the Address Comparator performs comparisons in Realm EL2.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcacatr_fieldset_0_exlevel_rl_el2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcacatr_fieldset_0_exlevel_rl_el1">EXLEVEL_RL_EL1, bit \[17\]</span>  
<span id="field_aarch64_trcacatr_fieldset_0_exlevel_rl_el1_exlevel_rl_el1">When FEAT_RME is implemented:</span>  
Realm EL1 address comparison control. Controls whether a comparison can occur at EL1 in Realm state.

<table>
<thead>
<tr class="header">
<th><strong>EXLEVEL_RL_EL1</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;n&gt;</a>.EXLEVEL_NS_EL1 is 0 the Address Comparator performs comparisons in Realm EL1.</p>
<p>When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;n&gt;</a>.EXLEVEL_NS_EL1 is 1 the Address Comparator does not perform comparisons in Realm EL1.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;n&gt;</a>.EXLEVEL_NS_EL1 is 0 the Address Comparator does not perform comparisons in Realm EL1.</p>
<p>When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;n&gt;</a>.EXLEVEL_NS_EL1 is 1 the Address Comparator performs comparisons in Realm EL1.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcacatr_fieldset_0_exlevel_rl_el1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcacatr_fieldset_0_exlevel_rl_el0">EXLEVEL_RL_EL0, bit \[16\]</span>  
<span id="field_aarch64_trcacatr_fieldset_0_exlevel_rl_el0_exlevel_rl_el0">When FEAT_RME is implemented:</span>  
Realm EL0 address comparison control. Controls whether a comparison can occur at EL0 in Realm state.

<table>
<thead>
<tr class="header">
<th><strong>EXLEVEL_RL_EL0</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;n&gt;</a>.EXLEVEL_NS_EL0 is 0 the Address Comparator performs comparisons in Realm EL0.</p>
<p>When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;n&gt;</a>.EXLEVEL_NS_EL0 is 1 the Address Comparator does not perform comparisons in Realm EL0.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;n&gt;</a>.EXLEVEL_NS_EL0 is 0 the Address Comparator does not perform comparisons in Realm EL0.</p>
<p>When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;n&gt;</a>.EXLEVEL_NS_EL0 is 1 the Address Comparator performs comparisons in Realm EL0.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcacatr_fieldset_0_exlevel_rl_el0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch64_TRCACATR_fieldset_0_Reserved">Bit \[15\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcacatr_fieldset_0_exlevel_ns_el2">EXLEVEL_NS_EL2, bit \[14\]</span>  
<span id="field_aarch64_trcacatr_fieldset_0_exlevel_ns_el2_exlevel_ns_el2">When Non-secure EL2 is implemented:</span>  
Non-secure EL2 address comparison control. Controls whether a comparison can occur at EL2 in Non-secure state.

| **EXLEVEL_NS_EL2** | **Meaning**                                                            |
|--------------------|------------------------------------------------------------------------|
| `'0'`              | The Address Comparator performs comparisons in Non-secure EL2.         |
| `'1'`              | The Address Comparator does not perform comparisons in Non-secure EL2. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcacatr_fieldset_0_exlevel_ns_el2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcacatr_fieldset_0_exlevel_ns_el1">EXLEVEL_NS_EL1, bit \[13\]</span>  
<span id="field_aarch64_trcacatr_fieldset_0_exlevel_ns_el1_exlevel_ns_el1">When Non-secure EL1 is implemented:</span>  
Non-secure EL1 address comparison control. Controls whether a comparison can occur at EL1 in Non-secure state.

| **EXLEVEL_NS_EL1** | **Meaning**                                                            |
|--------------------|------------------------------------------------------------------------|
| `'0'`              | The Address Comparator performs comparisons in Non-secure EL1.         |
| `'1'`              | The Address Comparator does not perform comparisons in Non-secure EL1. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcacatr_fieldset_0_exlevel_ns_el1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcacatr_fieldset_0_exlevel_ns_el0">EXLEVEL_NS_EL0, bit \[12\]</span>  
<span id="field_aarch64_trcacatr_fieldset_0_exlevel_ns_el0_exlevel_ns_el0">When Non-secure EL0 is implemented:</span>  
Non-secure EL0 address comparison control. Controls whether a comparison can occur at EL0 in Non-secure state.

| **EXLEVEL_NS_EL0** | **Meaning**                                                            |
|--------------------|------------------------------------------------------------------------|
| `'0'`              | The Address Comparator performs comparisons in Non-secure EL0.         |
| `'1'`              | The Address Comparator does not perform comparisons in Non-secure EL0. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcacatr_fieldset_0_exlevel_ns_el0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcacatr_fieldset_0_exlevel_s_el3">EXLEVEL_S_EL3, bit \[11\]</span>  
<span id="field_aarch64_trcacatr_fieldset_0_exlevel_s_el3_exlevel_s_el3">When EL3 is implemented:</span>  
EL3 address comparison control. Controls whether a comparison can occur at EL3.

| **EXLEVEL_S_EL3** | **Meaning**                                                 |
|-------------------|-------------------------------------------------------------|
| `'0'`             | The Address Comparator performs comparisons at EL3.         |
| `'1'`             | The Address Comparator does not perform comparisons at EL3. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcacatr_fieldset_0_exlevel_s_el3_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcacatr_fieldset_0_exlevel_s_el2">EXLEVEL_S_EL2, bit \[10\]</span>  
<span id="field_aarch64_trcacatr_fieldset_0_exlevel_s_el2_exlevel_s_el2">When Secure EL2 is implemented:</span>  
Secure EL2 address comparison control. Controls whether a comparison can occur at EL2 in Secure state.

| **EXLEVEL_S_EL2** | **Meaning**                                                        |
|-------------------|--------------------------------------------------------------------|
| `'0'`             | The Address Comparator performs comparisons in Secure EL2.         |
| `'1'`             | The Address Comparator does not perform comparisons in Secure EL2. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcacatr_fieldset_0_exlevel_s_el2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcacatr_fieldset_0_exlevel_s_el1">EXLEVEL_S_EL1, bit \[9\]</span>  
<span id="field_aarch64_trcacatr_fieldset_0_exlevel_s_el1_exlevel_s_el1">When Secure EL1 is implemented:</span>  
Secure EL1 address comparison control. Controls whether a comparison can occur at EL1 in Secure state.

| **EXLEVEL_S_EL1** | **Meaning**                                                        |
|-------------------|--------------------------------------------------------------------|
| `'0'`             | The Address Comparator performs comparisons in Secure EL1.         |
| `'1'`             | The Address Comparator does not perform comparisons in Secure EL1. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcacatr_fieldset_0_exlevel_s_el1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcacatr_fieldset_0_exlevel_s_el0">EXLEVEL_S_EL0, bit \[8\]</span>  
<span id="field_aarch64_trcacatr_fieldset_0_exlevel_s_el0_exlevel_s_el0">When Secure EL0 is implemented:</span>  
Secure EL0 address comparison control. Controls whether a comparison can occur at EL0 in Secure state.

| **EXLEVEL_S_EL0** | **Meaning**                                                        |
|-------------------|--------------------------------------------------------------------|
| `'0'`             | The Address Comparator performs comparisons in Secure EL0.         |
| `'1'`             | The Address Comparator does not perform comparisons in Secure EL0. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcacatr_fieldset_0_exlevel_s_el0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[7\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcacatr_fieldset_0_context">CONTEXT, bits \[6:4\]</span>  
<span id="field_aarch64_trcacatr_fieldset_0_context_context">When TRCIDR4.NUMCIDC != `'0000'` or TRCIDR4.NUMVMIDC != `'0000'`:</span>  
Selects a Context Identifier Comparator or Virtual Context Identifier Comparator:

| **CONTEXT** | **Meaning**   | **Applies when**                                               |
|-------------|---------------|----------------------------------------------------------------|
| `'000'`     | Comparator 0. |                                                                |
| `'001'`     | Comparator 1. | When UInt(TRCIDR4.NUMCIDC) \> 1 or UInt(TRCIDR4.NUMVMIDC) \> 1 |
| `'010'`     | Comparator 2. | When UInt(TRCIDR4.NUMCIDC) \> 2 or UInt(TRCIDR4.NUMVMIDC) \> 2 |
| `'011'`     | Comparator 3. | When UInt(TRCIDR4.NUMCIDC) \> 3 or UInt(TRCIDR4.NUMVMIDC) \> 3 |
| `'100'`     | Comparator 4. | When UInt(TRCIDR4.NUMCIDC) \> 4 or UInt(TRCIDR4.NUMVMIDC) \> 4 |
| `'101'`     | Comparator 5. | When UInt(TRCIDR4.NUMCIDC) \> 5 or UInt(TRCIDR4.NUMVMIDC) \> 5 |
| `'110'`     | Comparator 6. | When UInt(TRCIDR4.NUMCIDC) \> 6 or UInt(TRCIDR4.NUMVMIDC) \> 6 |
| `'111'`     | Comparator 7. | When UInt(TRCIDR4.NUMCIDC) \> 7 or UInt(TRCIDR4.NUMVMIDC) \> 7 |

The width of this field is dependent on the maximum number of Context Identifier Comparators or Virtual Context Identifier Comparators implemented. Unimplemented bits are <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcacatr_fieldset_0_context_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_trcacatr_fieldset_0_contexttype">CONTEXTTYPE, bits \[3:2\]</span>  
<span id="field_aarch64_trcacatr_fieldset_0_contexttype_contexttype">When TRCIDR4.NUMCIDC != `'0000'` or TRCIDR4.NUMVMIDC != `'0000'`:</span>  
Controls whether the Address Comparator is dependent on a Context Identifier Comparator, a Virtual Context Identifier Comparator, or both comparisons.

| **CONTEXTTYPE** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | **Applies when**                                                  |
|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------|
| `'00'`          | The Address Comparator is not dependent on the Context Identifier Comparators or Virtual Context Identifier Comparators.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                   |
| `'01'`          | The Address Comparator is dependent on the Context Identifier Comparator that <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;n&gt;</a>.CONTEXT specifies. The Address Comparator signals a match only if both the Context Identifier Comparator and the address comparison match.                                                                                  | When TRCIDR4.NUMCIDC != `'0000'`                                  |
| `'10'`          | The Address Comparator is dependent on the Virtual Context Identifier Comparator that <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;n&gt;</a>.CONTEXT specifies. The Address Comparator signals a match only if both the Virtual Context Identifier Comparator and the address comparison match.                                                                  | When TRCIDR4.NUMVMIDC != `'0000'`                                 |
| `'11'`          | The Address Comparator is dependent on the Context Identifier Comparator and Virtual Context Identifier Comparator that <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-11-TRCACATR-n---Trace-Address-Comparator-Access-Type-Register--n---n---0---15?lang=en#reg_aarch64_trcacatrn">TRCACATR&lt;n&gt;</a>.CONTEXT specifies. The Address Comparator signals a match only if the Context Identifier Comparator, the Virtual Context Identifier Comparator, and address comparison all match. | When TRCIDR4.NUMCIDC != `'0000'` and TRCIDR4.NUMVMIDC != `'0000'` |

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-39-TRCIDR4--Trace-ID-Register-4?lang=en#reg_aarch64_trcidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-39-TRCIDR4--Trace-ID-Register-4?lang=en#reg_aarch64_trcidr4">TRCIDR4</a>.NUMCIDC == `'0000'`, then bit \[2\] is <span class="small">RES0</span>.

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-39-TRCIDR4--Trace-ID-Register-4?lang=en#reg_aarch64_trcidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-39-TRCIDR4--Trace-ID-Register-4?lang=en#reg_aarch64_trcidr4">TRCIDR4</a>.NUMVMIDC == `'0000'`, then bit \[3\] is <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_trcacatr_fieldset_0_contexttype_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[1:0\]  
Reserved, <span class="small">RES0</span>.

###### Accessing TRCACATR\<n\>

Must be programmed if any of the following are true:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-15-TRCBBCTLR--Trace-Branch-Broadcast-Control-Register?lang=en#reg_aarch64_trcbbctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-15-TRCBBCTLR--Trace-Branch-Broadcast-Control-Register?lang=en#reg_aarch64_trcbbctlr">TRCBBCTLR</a>.RANGE\[n/2\] == 1.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.GROUP == `'0100'` and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.SAC\[n\] == 1.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.GROUP == `'0101'` and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;a&gt;</a>.ARC\[n/2\] == 1.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-67-TRCVIIECTLR--Trace-ViewInst-Include-Exclude-Control-Register?lang=en#reg_aarch64_trcviiectlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-67-TRCVIIECTLR--Trace-ViewInst-Include-Exclude-Control-Register?lang=en#reg_aarch64_trcviiectlr">TRCVIIECTLR</a>.EXCLUDE\[n/2\] == 1.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-67-TRCVIIECTLR--Trace-ViewInst-Include-Exclude-Control-Register?lang=en#reg_aarch64_trcviiectlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-67-TRCVIIECTLR--Trace-ViewInst-Include-Exclude-Control-Register?lang=en#reg_aarch64_trcviiectlr">TRCVIIECTLR</a>.INCLUDE\[n/2\] == 1.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-69-TRCVISSCTLR--Trace-ViewInst-Start-Stop-Control-Register?lang=en#reg_aarch64_trcvissctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-69-TRCVISSCTLR--Trace-ViewInst-Start-Stop-Control-Register?lang=en#reg_aarch64_trcvissctlr">TRCVISSCTLR</a>.START\[n\] == 1.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-69-TRCVISSCTLR--Trace-ViewInst-Start-Stop-Control-Register?lang=en#reg_aarch64_trcvissctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-69-TRCVISSCTLR--Trace-ViewInst-Start-Stop-Control-Register?lang=en#reg_aarch64_trcvissctlr">TRCVISSCTLR</a>.STOP\[n\] == 1.
- TRCSSCCR\<\>.ARC\[n/2\] == 1.
- TRCSSCCR\<\>.SAC\[n\] == 1.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-52-TRCQCTLR--Trace-Q-Element-Control-Register?lang=en#reg_aarch64_trcqctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-52-TRCQCTLR--Trace-Q-Element-Control-Register?lang=en#reg_aarch64_trcqctlr">TRCQCTLR</a>.RANGE\[n/2\] == 1.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

The register with index n is accessed using the encoding with index m, when n == m.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TRCACATR<m> ; Where m = 0-15`

| **op0** | **op1** | **CRn**  | **CRm**       | **op2**      |
|---------|---------|----------|---------------|--------------|
| `'10'`  | `'001'` | `'0010'` | `m[2:0]::'0'` | `'01'::m[3]` |

    let m:integer = UInt(op2[0]::CRm[3:1]);

    if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR)) then
        Undefined();
    elsif m >= NUM_TRACE_ADDRESS_COMPARATOR_PAIRS * 2 then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().TTA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if CPACR_EL1().TTA == '1' then
            AArch64_SystemAccessTrap(EL1, 0x18);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().TRC == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCACATR(m);
        end;
    elsif PSTATE.EL == EL2 then
        if !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCACATR(m);
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            X{64}(t) = DirectReadTRCACATR(m);
        end;
    end;

###### `MSR TRCACATR<m>, <Xt> ; Where m = 0-15`

| **op0** | **op1** | **CRn**  | **CRm**       | **op2**      |
|---------|---------|----------|---------------|--------------|
| `'10'`  | `'001'` | `'0010'` | `m[2:0]::'0'` | `'01'::m[3]` |

    let m:integer = UInt(op2[0]::CRm[3:1]);

    if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR)) then
        Undefined();
    elsif m >= NUM_TRACE_ADDRESS_COMPARATOR_PAIRS * 2 then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().TTA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if CPACR_EL1().TTA == '1' then
            AArch64_SystemAccessTrap(EL1, 0x18);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().TRC == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRCACATR(m, X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRCACATR(m, X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TTA == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        elsif (IsFeatureImplemented(FEAT_ETEv1p3) || IsFeatureImplemented(FEAT_TRBE_EXT)) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
            Halt(DebugHalt_SoftwareAccess);
        else
            DirectWriteTRCACATR(m, X{64}(t));
        end;
    end;
