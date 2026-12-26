##### ​H9.3.5
TRCBBCTLR, Trace Branch Broadcast Control Register

##### H9.3.5 TRCBBCTLR, Trace Branch Broadcast Control Register

The TRCBBCTLR characteristics are:

Purpose  
Controls the regions in the memory map where branch broadcasting is active.

<!-- -->

Configuration  
External register TRCBBCTLR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-15-TRCBBCTLR--Trace-Branch-Broadcast-Control-Register?lang=en#reg_aarch64_trcbbctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-15-TRCBBCTLR--Trace-Branch-Broadcast-Control-Register?lang=en#reg_aarch64_trcbbctlr">TRCBBCTLR[31:0]</a>.

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, TRCIDR0.TRCBB == `'1'`, and UInt(TRCIDR4.NUMACPAIRS) \> 0. Otherwise, direct accesses to TRCBBCTLR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCBBCTLR is a 32-bit register.

###### Field descriptions

<div id="ext_trcbbctlr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e51?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e51" />

</div>

<span id="field_ext_trcbbctlr_fieldset_0_reserved">Bits \[31:9\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcbbctlr_fieldset_0_mode">MODE, bit \[8\]</span>  
Mode.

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
<td><p>Exclude Mode.</p>
<p>Branch broadcasting is not active for instructions in the address ranges defined by TRCBBCTLR.RANGE.</p>
<p>If TRCBBCTLR.RANGE == <code>0x00</code> then branch broadcasting is active for all instructions.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>Include Mode.</p>
<p>Branch broadcasting is active for instructions in the address ranges defined by TRCBBCTLR.RANGE.</p>
<p>If TRCBBCTLR.RANGE == <code>0x00</code> then the behavior of the trace unit is <span class="small">CONSTRAINED UNPREDICTABLE</span>. That is, the trace unit might or might not consider any instructions to be in a branch broadcasting region.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_trcbbctlr_fieldset_0_rangem">RANGE\[\<m\>\], bit \[m\], for m = 7 to 0</span>  
Selects whether Address Range Comparator \<m\> is used with branch broadcasting.

| **RANGE\[\<m\>\]** | **Meaning**                                                                     |
|--------------------|---------------------------------------------------------------------------------|
| `'0'`              | The address range that Address Range Comparator \<m\> defines, is not selected. |
| `'1'`              | The address range that Address Range Comparator \<m\> defines, is selected.     |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When m \>= UInt(TRCIDR4.NUMACPAIRS), access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RW.

###### Accessing TRCBBCTLR

Must be programmed if <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-19-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_ext_trcconfigr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-19-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_ext_trcconfigr">TRCCONFIGR</a>.BB == 1.

If the trace unit is not in the Idle state it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether writes to this register are ignored.

TRCBBCTLR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x03C`    | TRCBBCTLR    |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.
