##### ​H9.5.13
CTICLAIMSET, CTI CLAIM Tag Set register

##### H9.5.13 CTICLAIMSET, CTI CLAIM Tag Set register

The CTICLAIMSET characteristics are:

Purpose  
Used by software to set CLAIM bits to 1.

<!-- -->

Configuration  
External register CTICLAIMSET bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-12-CTICLAIMCLR--CTI-CLAIM-Tag-Clear-register?lang=en#reg_ext_cticlaimclr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-12-CTICLAIMCLR--CTI-CLAIM-Tag-Clear-register?lang=en#reg_ext_cticlaimclr">CTICLAIMCLR[31:0]</a>.

CTICLAIMSET is in the Debug power domain.

Implementation of this register is <span class="small">OPTIONAL</span>.

<!-- -->

Attributes  
CTICLAIMSET is a 32-bit register.

###### Field descriptions

<div id="ext_cticlaimset_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b187?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b187" />

</div>

<span id="field_ext_cticlaimset_fieldset_0_claimm">CLAIM\<m\>, bit \[m\], for m = 31 to 0</span>  
Claim Tag Set. Indicates whether Claim Tag bit \<m\> is implemented, and is used to set Claim Tag bit \<m\> to 1.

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
<td><p>On a read: Claim Tag bit &lt;m&gt; is not implemented.</p>
<p>On a write: Ignored.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>On a read: Claim Tag bit &lt;m&gt; is implemented.</p>
<p>On a write: Set Claim Tag bit &lt;m&gt; to 1.</p></td>
</tr>
</tbody>
</table>

An External Debug reset clears the CLAIM tag bits to 0.

Accessing this field has the following behavior:

- When m \>= NUM_CTI_CLAIM_TAGS, access to this field is RAZ/WI.
- Otherwise, access to this field is RAO/W1S.

###### Accessing CTICLAIMSET

CTICLAIMSET can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0xFA0`    | CTICLAIMSET  |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.
