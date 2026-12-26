##### ​D18.2.2
Context packet

##### D18.2.2 Context packet

Purpose  
Provides context information for the record.

Attributes  
Multi-part packet comprising:

- 8-bit header.
- 32-bit payload.

###### Context packet header

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-7 Context packet header</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a018?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a018" alt="Context packet header" />

</div>

Byte 0 bits \[7:6\]  
This field reads as `0b01`.

SZ, byte 0 bits \[5:4\]  
Payload size.

<div>

| **SZ** | **Description** |
|--------|-----------------|
| `0b10` | Word.           |

</div>

This field reads as `0b10`.

Byte 0 bits \[3:2\]  
This field reads as `0b01`.

INDEX, byte 0 bits \[1:0\]  
Identifies the context value.

<div>

<table>
<thead>
<tr class="header">
<th><strong>INDEX</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>0b00</code></td>
<td><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-33-CONTEXTIDR-EL1--Context-ID-Register--EL1-?lang=en#reg_aarch64_contextidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-33-CONTEXTIDR-EL1--Context-ID-Register--EL1-?lang=en#reg_aarch64_contextidr_el1">CONTEXTIDR_EL1</a>. Included for all operations if enabled by <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-50-CollectContextIDR1?lang=en#asl_func_collectcontextidr1_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-50-CollectContextIDR1?lang=en#asl_func_collectcontextidr1_0"><code>CollectContextIDR1</code></a><code>()</code>.</td>
</tr>
<tr class="even">
<td><code>0b01</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2">CONTEXTIDR_EL2</a>. Included for all operations if enabled by <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-51-CollectContextIDR2?lang=en#asl_func_collectcontextidr2_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-51-CollectContextIDR2?lang=en#asl_func_collectcontextidr2_0"><code>CollectContextIDR2</code></a><code>()</code>.</p>
<p>This value is defined only if EL2 is implemented, and reserved otherwise.</p></td>
</tr>
</tbody>
</table>

</div>

All other values are reserved.

###### Context packet payload

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-8 Context packet payload</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0f1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0f1" alt="Context packet payload" />

</div>

CONTEXT, bytes \<3:0\>  
The context register value.
