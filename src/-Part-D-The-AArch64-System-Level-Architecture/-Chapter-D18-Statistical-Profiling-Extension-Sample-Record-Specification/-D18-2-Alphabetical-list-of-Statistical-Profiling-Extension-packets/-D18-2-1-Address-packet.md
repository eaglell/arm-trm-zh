##### ​D18.2.1
Address packet

##### D18.2.1 Address packet

Purpose  
Provides an address value for the record. Addresses are always 64 bits.

Attributes  
Multi-part packet comprising:

- 8 or 16-bit header.
- 64-bit payload.

###### Address packet header (short format)

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-2 Address packet header</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa2e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa2e" alt="Address packet header" />

</div>

Byte 0 bits \[7:6\]  
This field reads as `0b10`.

SZ, byte 0 bits \[5:4\]  
Payload size.

<div>

| **SZ** | **Description** |
|--------|-----------------|
| `0b11` | Doubleword.     |

</div>

This field reads as `0b11`.

Byte 0 bit \[3\]  
This bit reads as `0b0`.

INDEX, byte 0 bits \[2:0\]  
Identifies the address value.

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
<td><code>0b000</code></td>
<td>Instruction virtual address (PC). The virtual address of the sampled operation.</td>
</tr>
<tr class="even">
<td><code>0b001</code></td>
<td>Branch target address. The target virtual address of a sampled branch operation.</td>
</tr>
<tr class="odd">
<td><code>0b010</code></td>
<td>Data access virtual address. The virtual address accessed by a sampled data memory accessing operation.</td>
</tr>
<tr class="even">
<td><code>0b011</code></td>
<td>Data access physical address. The physical address accessed by a sampled data memory accessing operation.</td>
</tr>
<tr class="odd">
<td><code>0b100</code></td>
<td><p>Previous branch target address. The target virtual address of the most recently taken branch operation in program order before the sampled operation.</p>
<p>This value is defined only if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_spe_pbt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_spe_pbt">FEAT_SPE_PBT</a> is implemented, and reserved otherwise.</p></td>
</tr>
<tr class="even">
<td><code>0b11x</code></td>
<td><span class="small">IMPLEMENTATION DEFINED</span> address.</td>
</tr>
</tbody>
</table>

</div>

All other values are reserved.

###### Address packet header (extended format)

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-3 Address packet header</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b349?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b349" alt="Address packet header" />

</div>

Byte 1 bits \[7:6\]  
This field reads as `0b10`.

SZ, byte 1 bits \[5:4\]  
Payload size.

<div>

| **SZ** | **Description** |
|--------|-----------------|
| `0b11` | Doubleword.     |

</div>

This field reads as `0b11`.

Byte 1 bit \[3\]  
This bit reads as `0b0`.

INDEX, byte 0 bits \[1:0\], byte 1 bits \[2:0\]  
Identifies the address value.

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
<td><code>0b00000</code></td>
<td>Instruction virtual address (PC).</td>
</tr>
<tr class="even">
<td><code>0b00001</code></td>
<td>Branch target address.</td>
</tr>
<tr class="odd">
<td><code>0b00010</code></td>
<td>Data access virtual address.</td>
</tr>
<tr class="even">
<td><code>0b00011</code></td>
<td>Data access physical address.</td>
</tr>
<tr class="odd">
<td><code>0b00100</code></td>
<td><p>Previous branch target address.</p>
<p>This value is defined only if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_spe_pbt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_spe_pbt">FEAT_SPE_PBT</a> is implemented, and reserved otherwise.</p></td>
</tr>
<tr class="even">
<td><code>0b0011x</code></td>
<td><span class="small">IMPLEMENTATION DEFINED</span> address.</td>
</tr>
<tr class="odd">
<td><code>0b1xxxx</code></td>
<td><span class="small">IMPLEMENTATION DEFINED</span> address.</td>
</tr>
</tbody>
</table>

</div>

All other values are reserved.

For more information, see INDEX in the description of the short format Address packet header.

Byte 0 bits \[7:5\]  
This field reads as `0b001`.

Byte 0 bits \[4:2\]  
This field reads-as-zero.

###### Address packet payload (instruction virtual address or branch target address)

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-4 Address packet payload</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aac6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aac6" alt="Address packet payload" />

</div>

NS, byte 7 bit \[7\]  
Non-secure state.

For an instruction virtual address (PC) this is the Security state the instruction was executed in. For a branch target address, this is the Security state at the target of the branch.

When FEAT_RME is implemented  
With the NSE bit, indicates the Security state associated with the address.

<div>

<table>
<thead>
<tr class="header">
<th><strong>NSE</strong></th>
<th><strong>NS</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>0b0</code></td>
<td><code>0b0</code></td>
<td><p>Secure state.</p>
<p>This value is defined only if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_secure" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_secure">FEAT_Secure</a> is implemented, and reserved otherwise.</p></td>
</tr>
<tr class="even">
<td><code>0b0</code></td>
<td><code>0b1</code></td>
<td>Non-secure state.</td>
</tr>
<tr class="odd">
<td><code>0b1</code></td>
<td><code>0b1</code></td>
<td>Realm state.</td>
</tr>
</tbody>
</table>

</div>

All other values are reserved.

> #### Note
>
> There is no encoding for Root because records are not generated at EL3.

When EL3 is implemented  
The Security state associated with the address.

<div>

| **NS** | **Description**   |
|--------|-------------------|
| `0b0`  | Secure state.     |
| `0b1`  | Non-secure state. |

</div>

When FEAT_Secure is implemented  
The Security state associated with the address. This bit reads-as-zero.

Otherwise  
The Security state associated with the address. This bit reads-as-one.

EL, byte 7 bits \[6:5\]  
Exception level. The Exception level associated with the address.

<div>

<table>
<thead>
<tr class="header">
<th><strong>EL</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>0b00</code></td>
<td>EL0.</td>
</tr>
<tr class="even">
<td><code>0b01</code></td>
<td>EL1.</td>
</tr>
<tr class="odd">
<td><code>0b10</code></td>
<td><p>EL2.</p>
<p>This value is defined only if EL2 is implemented, and reserved otherwise.</p></td>
</tr>
</tbody>
</table>

</div>

All other values are reserved.

For an instruction virtual address (PC), this is the Exception level the instruction was executed in.

For a branch target address, this is the Exception level at the target of the branch. For an Exception Return, the Exception level at the target of the branch might be different to the Exception level the instruction was executed in.

NSE, byte 7 bit \[4\]  
Security state.

When FEAT_RME is implemented  
Together with the NS bit, indicates the Security state associated with the address.

Otherwise  
This bit reads-as-zero.

Byte 7 bits \[3:0\]  
This field reads as `0b0000`.

ADDR, bytes \<6:0\>  
Address. Bits \[55:0\] of the address.

###### Address packet payload (data access virtual address)

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-5 Address packet payload</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae7f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae7f" alt="Address packet payload" />

</div>

TAG, byte \<7\>  
Top-byte tag.

If the applicable TBI bit is 1, then a data access virtual address includes the top-byte tag, and this field holds bits \[63:56\] of the address.

Otherwise, it is <span class="small">IMPLEMENTATION DEFINED</span> whether this field reads as zero or holds bits \[63:56\] of the address.

ADDR, bytes \<6:0\>  
Address. Bits \[55:0\] of the address.

###### Address packet payload (data access physical address)

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-6 Address packet payload</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b81?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b81" alt="Address packet payload" />

</div>

NS, byte 7 bit \[7\]  
Physical address space identifier.

When FEAT_RME is implemented  
With the NSE bit, indicates the physical address space of the physical address.

<div>

<table>
<thead>
<tr class="header">
<th><strong>NSE</strong></th>
<th><strong>NS</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>0b0</code></td>
<td><code>0b0</code></td>
<td><p>Secure physical address space.</p>
<p>This value is defined only if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_secure" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_secure">FEAT_Secure</a> is implemented, and reserved otherwise.</p></td>
</tr>
<tr class="even">
<td><code>0b0</code></td>
<td><code>0b1</code></td>
<td>Non-secure physical address space.</td>
</tr>
<tr class="odd">
<td><code>0b1</code></td>
<td><code>0b1</code></td>
<td>Realm physical address space.</td>
</tr>
</tbody>
</table>

</div>

All other values are reserved.

> #### Note
>
> There is no encoding for Root because records are not generated at EL3.

When EL3 is implemented  
The physical address space of the physical address.

<div>

| **NS** | **Description**                    |
|--------|------------------------------------|
| `0b0`  | Secure physical address space.     |
| `0b1`  | Non-secure physical address space. |

</div>

When FEAT_Secure is implemented  
The physical address space of the physical address. This bit reads-as-zero.

Otherwise  
The physical address space of the physical address. This bit reads-as-one.

CH, byte 7 bit \[6\]  
Tag Checked.

When FEAT_MTE2 is implemented  
Indicates whether the access was checked against an Allocation Tag in memory.

<div>

| **CH** | **Description**                                     |
|--------|-----------------------------------------------------|
| `0b0`  | Access not checked.                                 |
| `0b1`  | Access checked against an Allocation Tag in memory. |

</div>

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_canonical_tags" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_canonical_tags">FEAT_MTE_CANONICAL_TAGS</a> is implemented and a sampled data access physical address is Canonically Tagged, then the value of this bit is 0.

Otherwise, if Tag Check Faults are configured to be ignored by SCTLR_EL*x*.TCF or SCTLR_EL*x*.TCF0, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether this bit is 1 or 0 on a Tag Checked access.

Otherwise  
This bit reads-as-zero.

Byte 7 bit \[5\]  
This bit reads as `0b0`.

NSE, byte 7 bit \[4\]  
Physical address space.

When FEAT_RME is implemented  
Together with the NS bit, indicates the physical address space associated with the address.

Otherwise  
This bit reads-as-zero.

LAT, byte 7 bits \[3:0\]  
Logical Address Tag.

When FEAT_MTE2 is implemented  
Logical Address Tag for a checked access.

If the access is not checked then this field reads as an <span class="small">IMPLEMENTATION DEFINED</span> choice between `0b0000` and the Logical Address Tag used to perform the access.

Arm deprecates use of this field.

Otherwise  
This field reads-as-zero.

ADDR, bytes \<6:0\>  
Address. Bits \[55:0\] of the address.
