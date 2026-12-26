##### ​H9.3.14
TRCCLAIMCLR, Trace Claim Tag Clear Register

##### H9.3.14 TRCCLAIMCLR, Trace Claim Tag Clear Register

The TRCCLAIMCLR characteristics are:

Purpose  
In conjunction with <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-15-TRCCLAIMSET--Trace-Claim-Tag-Set-Register?lang=en#reg_ext_trcclaimset" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-15-TRCCLAIMSET--Trace-Claim-Tag-Set-Register?lang=en#reg_ext_trcclaimset">TRCCLAIMSET</a>, provides Claim Tag bits that can be separately set and cleared to indicate whether functionality is in use by a debug agent.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
External register TRCCLAIMCLR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-20-TRCCLAIMCLR--Trace-Claim-Tag-Clear-Register?lang=en#reg_aarch64_trcclaimclr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-20-TRCCLAIMCLR--Trace-Claim-Tag-Clear-Register?lang=en#reg_aarch64_trcclaimclr">TRCCLAIMCLR[31:0]</a>.

External register TRCCLAIMCLR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-21-TRCCLAIMSET--Trace-Claim-Tag-Set-Register?lang=en#reg_aarch64_trcclaimset" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-21-TRCCLAIMSET--Trace-Claim-Tag-Set-Register?lang=en#reg_aarch64_trcclaimset">TRCCLAIMSET[31:0]</a>.

External register TRCCLAIMCLR bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-15-TRCCLAIMSET--Trace-Claim-Tag-Set-Register?lang=en#reg_ext_trcclaimset" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-15-TRCCLAIMSET--Trace-Claim-Tag-Set-Register?lang=en#reg_ext_trcclaimset">TRCCLAIMSET[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCCLAIMCLR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCCLAIMCLR is a 32-bit register.

###### Field descriptions

<div id="ext_trcclaimclr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a33d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a33d" />

</div>

<span id="field_ext_trcclaimclr_fieldset_0_clrm">CLR\[\<m\>\], bit \[m\], for m = 31 to 0</span>  
Claim Tag Clear. Indicates the current status of Claim Tag bit \<m\>, and is used to clear Claim Tag bit \<m\> to 0.

<table>
<thead>
<tr class="header">
<th><strong>CLR[&lt;m&gt;]</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>On a read: Claim Tag bit &lt;m&gt; is not set.</p>
<p>On a write: Ignored.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>On a read: Claim Tag bit &lt;m&gt; is set.</p>
<p>On a write: Clear Claim tag bit &lt;m&gt; to 0.</p></td>
</tr>
</tbody>
</table>

The number of Claim Tag bits implemented is indicated in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-15-TRCCLAIMSET--Trace-Claim-Tag-Set-Register?lang=en#reg_ext_trcclaimset" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-15-TRCCLAIMSET--Trace-Claim-Tag-Set-Register?lang=en#reg_ext_trcclaimset">TRCCLAIMSET</a>.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When m \>= NUM_TRC_CLAIM_TAGS, access to this field is RAZ/WI.
- Otherwise, access to this field is W1C.

###### Accessing TRCCLAIMCLR

TRCCLAIMCLR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0xFA4`    | TRCCLAIMCLR  |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.
