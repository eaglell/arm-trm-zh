##### ​D18.2.4 Data Source packet

##### D18.2.4 Data Source packet

Purpose  
If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe_lds" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe_lds">FEAT_SPE_LDS</a> is implemented, then the Data Source packet indicates where the data returned for a load operation was sourced. It is <span class="small">IMPLEMENTATION SPECIFIC</span> whether this packet is included for load and atomic operations that generate an External Abort. It is <span class="small">IMPLEMENTATION DEFINED</span> whether this packet is included for atomic operations that do not return data to a PE register. Included for all other load and atomic operations.

The Data Source packet might also include other information, such as the state of the data at the source.

Attributes  
Multi-part packet comprising:

- 8-bit header.
- 8 or 16-bit payload.

###### Data Source packet header

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-13 Data Source packet header</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f8b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f8b" alt="Data Source packet header" />

</div>

Byte 0 bits \[7:6\]  
This field reads as `0b01`.

SZ, byte 0 bits \[5:4\]  
Payload size.

<div>

| **SZ** | **Description** |
|--------|-----------------|
| `0b00` | Byte.           |
| `0b01` | Halfword.       |

</div>

Byte 0 bits \[3:0\]  
This field reads as `0b0011`.

###### Data Source packet payload

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-14 Data Source packet payload (SZ == 0b00)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898a7?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898a7" alt="Data Source packet payload (SZ == 0b00)" />

</div>

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-15 Data Source packet payload (SZ == 0b01)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5e1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5e1" alt="Data Source packet payload (SZ == 0b01)" />

</div>

SOURCE, byte \<0\>, when SZ == `0b00`; bytes \<1:0\>, when SZ == `0b01`  
Because the list of data sources varies from system to system, the definition of this field is <span class="small">IMPLEMENTATION DEFINED</span>. If a sampled operation generated multiple data accesses, it is <span class="small">IMPLEMENTATION DEFINED</span> how the data source information is combined.
