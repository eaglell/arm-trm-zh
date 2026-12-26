##### ​H9.5.12
CTICLAIMCLR, CTI CLAIM Tag Clear register

##### H9.5.12 CTICLAIMCLR, CTI CLAIM Tag Clear register

The CTICLAIMCLR characteristics are:

Purpose  
Used by software to read the values of the CLAIM bits, and to clear CLAIM tag bits to 0.

<!-- -->

Configuration  
External register CTICLAIMCLR bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-13-CTICLAIMSET--CTI-CLAIM-Tag-Set-register?lang=en#reg_ext_cticlaimset" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-13-CTICLAIMSET--CTI-CLAIM-Tag-Set-register?lang=en#reg_ext_cticlaimset">CTICLAIMSET[31:0]</a>.

CTICLAIMCLR is in the Debug power domain.

Implementation of this register is <span class="small">OPTIONAL</span>.

<!-- -->

Attributes  
CTICLAIMCLR is a 32-bit register.

###### Field descriptions

<div id="ext_cticlaimclr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b12b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b12b" />

</div>

<span id="field_ext_cticlaimclr_fieldset_0_claimm">CLAIM\<m\>, bit \[m\], for m = 31 to 0</span>  
Claim Tag Clear. Indicates the current status of Claim Tag bit \<m\>, and is used to clear Claim Tag bit \<m\> to 0.

<table>
<thead>
<tr class="header">
<th><strong>CLAIM&lt;m&gt;</strong></th>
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

The number of Claim Tag bits implemented is indicated in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-13-CTICLAIMSET--CTI-CLAIM-Tag-Set-register?lang=en#reg_ext_cticlaimset" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-13-CTICLAIMSET--CTI-CLAIM-Tag-Set-register?lang=en#reg_ext_cticlaimset">CTICLAIMSET</a>.

An External Debug reset clears the CLAIM tag bits to 0.

Accessing this field has the following behavior:

- When m \>= NUM_CTI_CLAIM_TAGS, access to this field is RAZ/WI.
- Otherwise, access to this field is W1C.

###### Accessing CTICLAIMCLR

CTICLAIMCLR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0xFA4`    | CTICLAIMCLR  |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.
