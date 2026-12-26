##### ​H9.3.61
TRCQCTLR, Trace Q Element Control Register

##### H9.3.61 TRCQCTLR, Trace Q Element Control Register

The TRCQCTLR characteristics are:

Purpose  
Controls when Q elements are enabled.

<!-- -->

Configuration  
External register TRCQCTLR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-52-TRCQCTLR--Trace-Q-Element-Control-Register?lang=en#reg_aarch64_trcqctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-52-TRCQCTLR--Trace-Q-Element-Control-Register?lang=en#reg_aarch64_trcqctlr">TRCQCTLR[31:0]</a>.

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, and TRCIDR0.QFILT == `'1'`. Otherwise, direct accesses to TRCQCTLR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCQCTLR is a 32-bit register.

###### Field descriptions

<div id="ext_trcqctlr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a822?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a822" />

</div>

<span id="field_ext_trcqctlr_fieldset_0_reserved">Bits \[31:9\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcqctlr_fieldset_0_mode">MODE, bit \[8\]</span>  
Selects whether the Address Range Comparators selected by TRCQCTLR.RANGE indicate address ranges where the trace unit is permitted to generate Q elements or address ranges where the trace unit is not permitted to generate Q elements:

<table>
<thead>
<tr class="header">
<th><strong>MODE</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>Exclude mode.</p>
<p>The Address Range Comparators selected by TRCQCTLR.RANGE indicate address ranges where the trace unit must not generate Q elements. If no ranges are selected, Q elements are permitted across the entire memory map.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Include Mode.</p>
<p>The Address Range Comparators selected by TRCQCTLR.RANGE indicate address ranges where the trace unit can generate Q elements. If all the implemented bits in RANGE are set to 0 then Q elements are disabled.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_trcqctlr_fieldset_0_rangem">RANGE\[\<m\>\], bit \[m\], for m = 7 to 0</span>  
Specifies whether Address Range Comparator \<m\> controls Q elements.

| **RANGE\[\<m\>\]** | **Meaning**                                                                    |
|--------------------|--------------------------------------------------------------------------------|
| `'0'`              | The address range that Address Range Comparator \<m\> defines is not selected. |
| `'1'`              | The address range that Address Range Comparator \<m\> defines is selected.     |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR4.NUMACPAIRS), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

###### Accessing TRCQCTLR

Must be programmed if <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-19-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_ext_trcconfigr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-19-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_ext_trcconfigr">TRCCONFIGR</a>.QE != `'00'`.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCQCTLR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x044`    | TRCQCTLR     |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.
