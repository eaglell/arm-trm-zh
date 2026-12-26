##### ​D18.2.7 Operation Type packet

##### D18.2.7 Operation Type packet

Purpose  
Defines the type of operation sampled. Included for all operations.

Attributes  
Multi-part packet comprising:

- 8-bit header.
- 8-bit payload.

###### Operation Type packet header

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-22 Operation Type packet header</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a88e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a88e" alt="Operation Type packet header" />

</div>

Byte 0 bits \[7:6\]  
This field reads as `0b01`.

SZ, byte 0 bits \[5:4\]  
Payload size.

<div>

| **SZ** | **Description** |
|--------|-----------------|
| `0b00` | Byte.           |

</div>

This field reads as `0b00`.

Byte 0 bits \[3:2\]  
This field reads as `0b10`.

CLASS, byte 0 bits \[1:0\]  
Top-level operation class.

<div>

<table>
<thead>
<tr class="header">
<th><strong>CLASS</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>0b00</code></td>
<td><p>The payload is one of the following and the SUBCLASS field in the payload encodes which:</p>
<ul>
<li>Other.</li>
<li>Data processing, SVE vector.</li>
<li>Data processing, SME array.</li>
</ul></td>
</tr>
<tr class="even">
<td><code>0b01</code></td>
<td><p>Load, store, or atomic. The payload is one of the following and the SUBCLASS field in the payload encodes which:</p>
<ul>
<li>Load/store, general.</li>
<li>Load/store, extended.</li>
<li>Load/store, SVE or SME.</li>
<li>Load/store, Memory Copy.</li>
<li>Load/store, Memory Set.</li>
<li>Load/store, GCS.</li>
</ul></td>
</tr>
<tr class="odd">
<td><code>0b10</code></td>
<td>Branch or exception return.</td>
</tr>
</tbody>
</table>

</div>

All other values are reserved.

###### Operation Type packet payload (Other)

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-23 Operation Type packet payload</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a89d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a89d" alt="Operation Type packet payload" />

</div>

SUBCLASS, byte \<0\>  
Second-level operation class. Describes the operation type.

<div>

| **SUBCLASS** | **Description**                                                                    |
|--------------|------------------------------------------------------------------------------------|
| `0b00000xxx` | Other operation. Bits \[2:0\] are further defined as the ASE, FP, and COND fields. |

</div>

Other values are either defined by other payload types for CLASS==`0b00` or reserved.

This field reads as `0b00000xxx`.

ASE, byte 0 bit \[2\]  
Advanced SIMD.

When FEAT_SPE_FPF is implemented  
<div>

| **ASE** | **Description**                 |
|---------|---------------------------------|
| `0b0`   | Not an Advanced SIMD operation. |
| `0b1`   | Advanced SIMD operation.        |

</div>

Otherwise  
This bit reads-as-zero.

FP, byte 0 bit \[1\]  
Floating-point.

When FEAT_SPE_FPF is implemented  
<div>

| **FP** | **Description**                 |
|--------|---------------------------------|
| `0b0`  | Not a floating-point operation. |
| `0b1`  | Floating-point operation.       |

</div>

Otherwise  
This bit reads-as-zero.

COND, byte 0 bit \[0\]  
Conditional.

<div>

| **COND** | **Description**                                      |
|----------|------------------------------------------------------|
| `0b0`    | Unconditional operation.                             |
| `0b1`    | Conditional select or conditional compare operation. |

</div>

###### Operation Type packet payload (Data processing, SVE vector)

Configurations  
Defined only if all of the following are true:

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve">FEAT_SVE</a> is implemented.
- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_spev1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_spev1p1">FEAT_SPEv1p1</a> is implemented.

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-24 Operation Type packet payload</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2c2?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2c2" alt="Operation Type packet payload" />

</div>

SUBCLASS, byte \<0\>  
Second-level operation class. Describes the operation type.

<div>

| **SUBCLASS** | **Description**                                                                             |
|--------------|---------------------------------------------------------------------------------------------|
| `0b0xxx1xx0` | SVE vector operation. Bits \[6:4,2:1\] are further defined as the EVL, PRED, and FP fields. |

</div>

Other values are either defined by other payload types for CLASS==`0b00` or reserved.

This field reads as `0b0xxx1xx0`.

EVL, byte 0 bits \[6:4\]  
Sampled Effective Vector Length.

Describes the size in bits of the vector or vectors operated on by the sampled SVE SIMD operation. That is:

- For a sampled SVE multi-vector SIMD operation, the number of elements in each vector, multiplied by the number of vectors, multiplied by the element size.
- For other sampled SVE SIMD operations, the number of elements in the vector multiplied by the element size.

<div>

<table>
<thead>
<tr class="header">
<th><strong>EVL</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>0b000</code></td>
<td>32 bits.</td>
</tr>
<tr class="even">
<td><code>0b001</code></td>
<td>64 bits.</td>
</tr>
<tr class="odd">
<td><code>0b010</code></td>
<td>128 bits.</td>
</tr>
<tr class="even">
<td><code>0b011</code></td>
<td>256 bits.</td>
</tr>
<tr class="odd">
<td><code>0b100</code></td>
<td>512 bits.</td>
</tr>
<tr class="even">
<td><code>0b101</code></td>
<td>1024 bits.</td>
</tr>
<tr class="odd">
<td><code>0b110</code></td>
<td>2048 bits.</td>
</tr>
<tr class="even">
<td><code>0b111</code></td>
<td><p>More than 2048 bits.</p>
<p>This value is defined only if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme">FEAT_SPE_SME</a> is implemented, and reserved otherwise.</p></td>
</tr>
</tbody>
</table>

</div>

If the sampled effective vector length for the input operands of the sampled SVE SIMD operation and the sampled effective vector length for the output operand of the sampled SVE SIMD operation differ, then the sampled effective vector length of the output operand is used.

The Effective SVE vector length is always a power of two. However, the sampled effective vector length can be any size down to the smallest element size.

If the sampled effective vector length is not a power of two, or is less than 32 bits, then the value is rounded up before it is encoded in this field.

PRED, byte 0 bit \[2\]  
Predicated SVE operation.

<div>

<table>
<thead>
<tr class="header">
<th><strong>PRED</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>0b0</code></td>
<td>Not predicated.</td>
</tr>
<tr class="even">
<td><code>0b1</code></td>
<td><p>Predicated SVE data-processing operation.</p>
<p>This includes operations which result in no effective change in architectural state due to all predicates being FALSE.</p></td>
</tr>
</tbody>
</table>

</div>

Predicated SVE data-processing operation means an SVE data-processing operation that writes to one or more SVE Z vector destination registers under a Governing predicate using either zeroing or merging predication.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether this includes data-processing operations due to instructions with a single Governing predicate operand that determines the Active elements, which do not write to any SVE Z vector destination registers using either zeroing or merging predication. For example, `INCP` and `SEL` (predicates).

FP, byte 0 bit \[1\]  
Floating-point operation.

<div>

| **FP** | **Description**                 |
|--------|---------------------------------|
| `0b0`  | Not a floating-point operation. |
| `0b1`  | Floating-point operation.       |

</div>

###### Operation Type packet payload (Data processing, SME array)

Configurations  
Defined only if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme">FEAT_SPE_SME</a> is implemented.

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-25 Operation Type packet payload</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a42a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a42a" alt="Operation Type packet payload" />

</div>

SUBCLASS, byte \<0\>  
Second-level operation class. Describes the operation type.

<div>

<table>
<thead>
<tr class="header">
<th><strong>SUBCLASS</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>0b1xxx1xx0</code></td>
<td><p>SME tile operation. Bits [6:4,2:1] are further defined as the ETS and FP fields.</p>
<p>This value is defined only if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme">FEAT_SPE_SME</a> is implemented, and reserved otherwise.</p></td>
</tr>
</tbody>
</table>

</div>

Other values are either defined by other payload types for CLASS==`0b00` or reserved.

This field reads as `0b1xxx1xx0`.

ETS, byte 0 bits \[6:4,2\]  
Sampled Effective vector length or Tile Size.

Describes the size in bits of the portion of the ZA array operated on by the sampled SME vector or tile SIMD operation. That is:

- For a sampled SME tile SIMD operation, the number of elements in the ZA tile or tiles multiplied by the element size.
- For a sampled SME multi-vector SIMD operation, the number of elements in each vector, multiplied by the number of vectors, multiplied by the element size.
- For other sampled SME vector SIMD operations, the number of elements in the vector multiplied by the element size.

<div>

| **ETS**  | **Description** |
|----------|-----------------|
| `0b0000` | 128 bits.       |
| `0b0001` | 256 bits.       |
| `0b0010` | 512 bits.       |
| `0b0011` | 1024 bits.      |
| `0b0100` | 2048 bits.      |
| `0b0101` | 4096 bits.      |
| `0b0110` | 8192 bits.      |
| `0b0111` | 16384 bits.     |
| `0b1000` | 32768 bits.     |
| `0b1001` | 65536 bits.     |
| `0b1010` | 131072 bits.    |
| `0b1011` | 262144 bits.    |
| `0b1111` | Whole ZA array. |

</div>

All other values are reserved.

If the sampled effective vector length or tile size for the input operands of the sampled SME SIMD operation and the sampled effective vector length or tile size for the output operand of the sampled SME SIMD operation differ, then the sampled effective vector length or tile size of the output operand is used.

If the sampled effective vector length or tile size is not a power of two, or is less than 128 bits, then the value is rounded up before it is encoded in this field.

The `0b1111` value is used when the whole ZA array is operated on at once by the sampled instruction or operation. For example the `ZERO` (tiles) instruction writes to the whole ZA array, and might use this encoding even if the instruction specifies a mask that prevents part of the ZA array being updated.

FP, byte 0 bit \[1\]  
Floating-point operation.

<div>

| **FP** | **Description**                 |
|--------|---------------------------------|
| `0b0`  | Not a floating-point operation. |
| `0b1`  | Floating-point operation.       |

</div>

###### Operation Type packet payload (Load/store, general)

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-26 Operation Type packet payload (Allocation Tag load/store)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af7b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af7b" alt="Operation Type packet payload (Allocation Tag load/store)" />

</div>

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-27 Operation Type packet payload (General-purpose load/store)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b08f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b08f" alt="Operation Type packet payload (General-purpose load/store)" />

</div>

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-28 Operation Type packet payload (SIMD&FP load/store)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a602?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a602" alt="Operation Type packet payload (SIMD&amp;FP load/store)" />

</div>

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-29 Operation Type packet payload (System register access transformed to a load/store)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7e7?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7e7" alt="Operation Type packet payload (System register access transformed to a load/store)" />

</div>

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-30 Operation Type packet payload (Unspecified load/store)</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a7d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a7d" alt="Operation Type packet payload (Unspecified load/store)" />

</div>

SUBCLASS, byte \<0\>  
Second-level operation class. Indicates the load/store type.

<div>

<table>
<thead>
<tr class="header">
<th><strong>SUBCLASS</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>0b0000000x</code></td>
<td>A load/store targeting the general-purpose registers, other than an atomic operation, load-acquire, store-release, or exclusive.</td>
</tr>
<tr class="even">
<td><code>0b0000010x</code></td>
<td>A load/store targeting the SIMD&amp;FP registers, or, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_spev1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_spev1p1">FEAT_SPEv1p1</a> is not implemented, the SVE registers.</td>
</tr>
<tr class="odd">
<td><code>0b0001000x</code></td>
<td><p>A load/store targeting unspecified registers.</p>
<p>This value is defined only if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_spev1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_spev1p1">FEAT_SPEv1p1</a> is implemented, and reserved otherwise.</p></td>
</tr>
<tr class="even">
<td><code>0b0001010x</code></td>
<td><p>A load/store of an Allocation Tag or multiple Allocation Tags.</p>
<p>This value is defined only if all of the following are true:</p>
<ul>
<li><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_spev1p3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_spev1p3">FEAT_SPEv1p3</a> is implemented.</li>
<li><a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte">FEAT_MTE</a> is implemented.</li>
</ul>
<p>This value is reserved otherwise.</p></td>
</tr>
<tr class="odd">
<td><code>0b0011000x</code></td>
<td><p>An <code>MRS</code> or <code>MSR</code> operation at EL1 transformed to a load/store when the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.NV2 is 1.</p>
<p>This value is defined only if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_nv2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_nv2">FEAT_NV2</a> is implemented, and reserved otherwise.</p></td>
</tr>
</tbody>
</table>

</div>

Other values are either defined by other payload types for CLASS==`0b01` or reserved.

Bit \[0\] is further defined as the LDST field.

LDST, byte 0 bit \[0\]  
Store not load.

<div>

| **LDST** | **Description**                                                                                         |
|----------|---------------------------------------------------------------------------------------------------------|
| `0b0`    | Memory-reading instruction. That is, a load, a swap, or an atomic that returns a value to the PE.       |
| `0b1`    | Not a memory-reading instruction. That is, a store or an atomic that does not return a value to the PE. |

</div>

Memory-reading instruction and Memory-writing instruction are defined in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions?lang=en#cachbbfc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions?lang=en#cachbbfc">Definitions</a>.

###### Operation Type packet payload (Load/store, extended)

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-31 Operation Type packet payload</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a789?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a789" alt="Operation Type packet payload" />

</div>

SUBCLASS, byte \<0\>  
Second-level operation class. Indicates the load/store type.

<div>

| **SUBCLASS** | **Description**                                                                                                                          |
|--------------|------------------------------------------------------------------------------------------------------------------------------------------|
| `0b000xxx1x` | An atomic operation, load-acquire, store-release, or exclusive. Bits \[4:2,0\] are further defined as the AT, EXCL, AR, and LDST fields. |

</div>

Other values are either defined by other payload types for CLASS==`0b01` or reserved.

This field reads as `0b000xxx1x`.

AR, byte 0 bit \[4\]  
Acquire/Release.

<div>

| **AR** | **Description**                                         |
|--------|---------------------------------------------------------|
| `0b0`  | Load/store/atomic without Acquire or Release semantics. |
| `0b1`  | Load/store/atomic with Acquire or Release semantics.    |

</div>

EXCL, byte 0 bit \[3\]  
Exclusive.

<div>

| **EXCL** | **Description**                      |
|----------|--------------------------------------|
| `0b0`    | Load/store/atomic without Exclusive. |
| `0b1`    | Load/store with Exclusive.           |

</div>

AT, byte 0 bit \[2\]  
Atomic load/store.

<div>

| **AT** | **Description** |
|--------|-----------------|
| `0b0`  | Not atomic.     |
| `0b1`  | Atomic.         |

</div>

LDST, byte 0 bit \[0\]  
Store not load.

<div>

| **LDST** | **Description**                                                                                         |
|----------|---------------------------------------------------------------------------------------------------------|
| `0b0`    | Memory-reading instruction. That is, a load, a swap, or an atomic that returns a value to the PE.       |
| `0b1`    | Not a memory-reading instruction. That is, a store or an atomic that does not return a value to the PE. |

</div>

Memory-reading instruction and Memory-writing instruction are defined in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions?lang=en#cachbbfc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions?lang=en#cachbbfc">Definitions</a>.

###### Operation Type packet payload (Load/store, SVE or SME)

Configurations  
Defined only if all of the following are true:

- Any of the following are true:
  - <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a> is implemented.
  - <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve">FEAT_SVE</a> is implemented.
- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_spev1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_spev1p1">FEAT_SPEv1p1</a> is implemented.

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-32 Operation Type packet payload</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a549?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a549" alt="Operation Type packet payload" />

</div>

SUBCLASS, byte \<0\>  
Second-level operation class. Indicates the load/store type.

<div>

| **SUBCLASS** | **Description**                                                                                                              |
|--------------|------------------------------------------------------------------------------------------------------------------------------|
| `0bxxxx1x0x` | A load/store targeting the SVE or SME registers. Bits \[7:4,2,0\] are further defined as the PRED, EVL, SG, and LDST fields. |

</div>

Other values are either defined by other payload types for CLASS==`0b01` or reserved.

This field reads as `0bxxxx1x0x`.

SG, byte 0 bit \[7\]  
Gather/scatter SVE load/store.

<div>

| **SG** | **Description**                        |
|--------|----------------------------------------|
| `0b0`  | Neither gather load nor scatter store. |
| `0b1`  | Gather load or scatter store.          |

</div>

EVL, byte 0 bits \[6:4\]  
Sampled Effective Vector Length.

Describes the size in bits of the vector or vectors operated on by the sampled SVE or SME SIMD load/store operation.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme">FEAT_SPE_SME</a> is implemented, then the EVL field records the upper bound of the sampled effective vector length multiplied by the number of vectors loaded or stored by the sampled operation. If the sampled effective vector length for the sampled operation is greater than 2048 bits, then EVL is set to `0b111`.

Otherwise, the EVL field records an upper bound of the sampled effective vector length for a single vector loaded or stored by the sampled operation.

<div>

<table>
<thead>
<tr class="header">
<th><strong>EVL</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>0b000</code></td>
<td>32 bits.</td>
</tr>
<tr class="even">
<td><code>0b001</code></td>
<td>64 bits.</td>
</tr>
<tr class="odd">
<td><code>0b010</code></td>
<td>128 bits.</td>
</tr>
<tr class="even">
<td><code>0b011</code></td>
<td>256 bits.</td>
</tr>
<tr class="odd">
<td><code>0b100</code></td>
<td>512 bits.</td>
</tr>
<tr class="even">
<td><code>0b101</code></td>
<td>1024 bits.</td>
</tr>
<tr class="odd">
<td><code>0b110</code></td>
<td>2048 bits.</td>
</tr>
<tr class="even">
<td><code>0b111</code></td>
<td><p>More than 2048 bits.</p>
<p>This value is defined only if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_sme">FEAT_SPE_SME</a> is implemented, and reserved otherwise.</p></td>
</tr>
</tbody>
</table>

</div>

All other values are reserved.

The Effective SVE vector length is always a power of two. However, the sampled effective vector length can be any size down to the smallest element size.

If the sampled effective vector length is not a power of two, or is less than 32 bits, then the value is rounded up before it is encoded in this field.

PRED, byte 0 bit \[2\]  
Predicated SVE or SME load/store.

<div>

<table>
<thead>
<tr class="header">
<th><strong>PRED</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>0b0</code></td>
<td>Not predicated.</td>
</tr>
<tr class="even">
<td><code>0b1</code></td>
<td><p>The operation is one of the following:</p>
<ul>
<li>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_spev1p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_spev1p2">FEAT_SPEv1p2</a> is implemented, a predicated SVE or SME load operation that writes to one or more vector destination registers under a Governing predicate using zeroing predication.</li>
<li>A predicated SVE or SME store of one or more vector registers.</li>
</ul>
<p>This includes operations which result in no effective change in architectural state due to all predicates being FALSE.</p></td>
</tr>
</tbody>
</table>

</div>

LDST, byte 0 bit \[0\]  
Store not load.

<div>

| **LDST** | **Description** |
|----------|-----------------|
| `0b0`    | Load.           |
| `0b1`    | Store.          |

</div>

###### Operation Type packet payload (Load/store, Memory Copy)

Configurations  
Defined only if all of the following are true:

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_spev1p3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_spev1p3">FEAT_SPEv1p3</a> is implemented.
- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_mops" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_mops">FEAT_MOPS</a> is implemented.

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-33 Operation Type packet payload</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af42?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af42" alt="Operation Type packet payload" />

</div>

SUBCLASS, byte \<0\>  
Second-level operation class. Indicates the load/store type.

<div>

| **SUBCLASS** | **Description**                                                                            |
|--------------|--------------------------------------------------------------------------------------------|
| `0b0010000x` | A load/store from a Memory Copy operation. Bit \[0\] is further defined as the LDST field. |

</div>

Other values are either defined by other payload types for CLASS==`0b01` or reserved.

This field reads as `0b0010000x`.

LDST, byte 0 bit \[0\]  
Store not load.

<div>

| **LDST** | **Description**                                                |
|----------|----------------------------------------------------------------|
| `0b0`    | Load. The sampled virtual address is the source address.       |
| `0b1`    | Store. The sampled virtual address is the destination address. |

</div>

###### Operation Type packet payload (Load/store, Memory Set)

Configurations  
Defined only if all of the following are true:

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_spev1p3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_spev1p3">FEAT_SPEv1p3</a> is implemented.
- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_mops" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_mops">FEAT_MOPS</a> is implemented.

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-34 Operation Type packet payload</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a847?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a847" alt="Operation Type packet payload" />

</div>

SUBCLASS, byte \<0\>  
Second-level operation class. Indicates the load/store type.

<div>

| **SUBCLASS** | **Description**                      |
|--------------|--------------------------------------|
| `0b00100101` | A store from a Memory Set operation. |

</div>

Other values are either defined by other payload types for CLASS==`0b01` or reserved.

This field reads as `0b00100101`.

###### Operation Type packet payload (Load/store, GCS)

Configurations  
Defined only if all of the following are true:

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_spev1p4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_spev1p4">FEAT_SPEv1p4</a> is implemented.
- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs">FEAT_GCS</a> is implemented.

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-35 Operation Type packet payload</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a701?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a701" alt="Operation Type packet payload" />

</div>

SUBCLASS, byte \<0\>  
Second-level operation class. Indicates the load/store type.

<div>

| **SUBCLASS** | **Description**                                                                                  |
|--------------|--------------------------------------------------------------------------------------------------|
| `0b01000x0x` | A load/store from a GCS operation. Bits \[2,0\] are further defined as the COMM and LDST fields. |

</div>

Other values are either defined by other payload types for CLASS==`0b01` or reserved.

This field reads as `0b01000x0x`.

COMM, byte 0 bit \[2\]  
Common. Indicates whether or not the sampled load/store operation is from a Branch with link or Procedure return instruction.

<div>

| **COMM** | **Description**                                    |
|----------|----------------------------------------------------|
| `0b0`    | Branch with link or Procedure return.              |
| `0b1`    | Neither a Branch with link nor a Procedure return. |

</div>

LDST, byte 0 bit \[0\]  
Store not load.

<div>

| **LDST** | **Description**                              |
|----------|----------------------------------------------|
| `0b0`    | Load or swap that returns a value to the PE. |
| `0b1`    | Store.                                       |

</div>

###### Operation Type packet payload (Branch)

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-36 Operation Type packet payload</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a531?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a531" alt="Operation Type packet payload" />

</div>

SUBCLASS, byte \<0\>  
Second-level operation class. Describes the operation type.

<div>

| **SUBCLASS** | **Description**                                                                |
|--------------|--------------------------------------------------------------------------------|
| `0b000xxxxx` | Branch. Bits \[4:0\] are further defined as the CR, GCS, IND, and COND fields. |

</div>

Other values are reserved.

This field reads as `0b000xxxxx`.

CR, byte 0 bits \[4:3\]  
Call Return. Indicates whether the branch was a subroutine call, a subroutine return instruction, or neither of these.

<div>

| **CR** | **Description**                                                                                             |
|--------|-------------------------------------------------------------------------------------------------------------|
| `0b00` | Whether the sampled branch operation is a Branch with link or a Procedure return operation is not recorded. |
| `0b01` | Branch with link.                                                                                           |
| `0b10` | Procedure return.                                                                                           |
| `0b11` | Neither Branch with link nor Procedure return.                                                              |

</div>

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_spe_crr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_spe_crr">FEAT_SPE_CRR</a> is not implemented, then the only permitted value is `0b00`.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_spe_crr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_spe_crr">FEAT_SPE_CRR</a> is implemented, then the value of `0b00` is not permitted.

GCS, byte 0 bit \[2\]  
Guarded control stack data access.

When FEAT_SPEv1p4 is implemented  
Indicates whether the sampled branch operation generated a Guarded control stack data access.

<div>

| **GCS** | **Description**                       |
|---------|---------------------------------------|
| `0b0`   | No Guarded control stack data access. |
| `0b1`   | Guarded control stack data access.    |

</div>

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs">FEAT_GCS</a> is not implemented, then the only permitted value is 0.

Otherwise  
This bit reads-as-zero.

IND, byte 0 bit \[1\]  
Indirect.

<div>

| **IND** | **Description**  |
|---------|------------------|
| `0b0`   | Direct branch.   |
| `0b1`   | Indirect branch. |

</div>

COND, byte 0 bit \[0\]  
Conditional.

<div>

| **COND** | **Description**       |
|----------|-----------------------|
| `0b0`    | Unconditional branch. |
| `0b1`    | Conditional branch.   |

</div>
