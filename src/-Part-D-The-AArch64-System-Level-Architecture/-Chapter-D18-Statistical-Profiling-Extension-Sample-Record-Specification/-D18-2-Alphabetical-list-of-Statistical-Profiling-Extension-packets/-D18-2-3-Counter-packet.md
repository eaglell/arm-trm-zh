##### ​D18.2.3
Counter packet

##### D18.2.3 Counter packet

Purpose  
Count of cycles the sampled operation spent performing all or part of its behavior.

The counter value occupies the least significant bits of the payload. The remaining bits are zero.

Attributes  
Multi-part packet comprising:

- 8 or 16-bit header.
- 16-bit payload.

###### Counter packet header (short format)

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-9 Counter packet header</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac26?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac26" alt="Counter packet header" />

</div>

Byte 0 bits \[7:6\]  
This field reads as `0b10`.

SZ, byte 0 bits \[5:4\]  
Payload size.

<div>

| **SZ** | **Description** |
|--------|-----------------|
| `0b01` | Halfword.       |

</div>

This field reads as `0b01`.

Byte 0 bit \[3\]  
This bit reads as `0b1`.

INDEX, byte 0 bits \[2:0\]  
Identifies the counter value.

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
<td>Total latency. The count of cycles from the sampled operation being dispatched for issue to the sampled operation being complete. Included for all operations.</td>
</tr>
<tr class="even">
<td><code>0b001</code></td>
<td>Issue latency. The count of cycles during which the sampled operation is waiting to be issued.</td>
</tr>
<tr class="odd">
<td><code>0b010</code></td>
<td>Translation latency. The count of cycles during which at least one part of the sampled operation is waiting for the MMU to complete an address translation. It is <span class="small">IMPLEMENTATION DEFINED</span> whether a cycle is counted if a part of the sampled operation is accessing memory, having completed an address translation for that part of the sampled operation, while another part is waiting for the MMU to complete an address translation. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-4-Additional-information-for-each-profiled-memory-access-operation?lang=en#cacchejc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-4-Additional-information-for-each-profiled-memory-access-operation?lang=en#cacchejc">Additional information for each profiled memory access operation</a>.</td>
</tr>
<tr class="even">
<td><code>0b100</code></td>
<td><p>Alternate clock issue latency. As <em>issue latency</em>, but counts cycles in the clock domain specified by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-14-PMSIDR-EL1--Sampling-Profiling-ID-Register?lang=en#reg_aarch64_pmsidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-14-PMSIDR-EL1--Sampling-Profiling-ID-Register?lang=en#reg_aarch64_pmsidr_el1">PMSIDR_EL1</a>.ALTCLK.</p>
<p>This value is defined only if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_altclk" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_altclk">FEAT_SPE_ALTCLK</a> is implemented, and reserved otherwise.</p></td>
</tr>
<tr class="odd">
<td><code>0b11x</code></td>
<td><span class="small">IMPLEMENTATION DEFINED</span> counter value.</td>
</tr>
</tbody>
</table>

</div>

All other values are reserved.

Dispatched for issue means:

- The sampled operation has been decoded.
- The sampled operation might not be ready to start execution because it must wait for input operands or resources to become available. The sampled operation might be held in a queue.

Issued for execution means the sampled operation is ready to start executing.

For a sampled operation, complete means:

- The sampled operation has completed execution and is no longer capable of stalling any instruction that consumes its output.
- It is <span class="small">IMPLEMENTATION DEFINED</span> whether the sampled operation has committed its results to the architectural state of the PE.
- For example:
  - For an arithmetic, FP or SIMD operation with variable timing, such as divide, the results of the sampled operation are available.
  - For a load or load atomic operation that returns data, all data have been returned from memory.
  - For a store or store atomic operation that does not return data, it is not required that the store has reached its end point for it to be complete.
  - For a branch operation, the branch has been resolved as taken or not taken.
  - For a barrier operation, the barrier has completed.

For a `WFE` or `WFI` operation, it is <span class="small">IMPLEMENTATION DEFINED</span> whether:

- The operation is complete before the PE enters a low-power state or when the PE wakes from the low-power state.
- Counters count in the low-power state.
- Sampling an operation is itself a wakeup event.

For each INDEX value, the smallest value of the counter is <span class="small">IMPLEMENTATION DEFINED</span>.

###### Counter packet header (extended format)

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-10 Counter packet header</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed8988e?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed8988e" alt="Counter packet header" />

</div>

Byte 1 bits \[7:6\]  
This field reads as `0b10`.

SZ, byte 1 bits \[5:4\]  
Payload size.

<div>

| **SZ** | **Description** |
|--------|-----------------|
| `0b01` | Halfword.       |

</div>

This field reads as `0b01`.

Byte 1 bit \[3\]  
This bit reads as `0b1`.

INDEX, byte 0 bits \[1:0\], byte 1 bits \[2:0\]  
Identifies the counter value.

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
<td>Total latency.</td>
</tr>
<tr class="even">
<td><code>0b00001</code></td>
<td>Issue latency.</td>
</tr>
<tr class="odd">
<td><code>0b00010</code></td>
<td>Translation latency.</td>
</tr>
<tr class="even">
<td><code>0b00100</code></td>
<td><p>Alternate clock issue latency.</p>
<p>This value is defined only if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_altclk" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_altclk">FEAT_SPE_ALTCLK</a> is implemented, and reserved otherwise.</p></td>
</tr>
<tr class="odd">
<td><code>0b0011x</code></td>
<td><span class="small">IMPLEMENTATION DEFINED</span> counter value.</td>
</tr>
<tr class="even">
<td><code>0b1xxxx</code></td>
<td><span class="small">IMPLEMENTATION DEFINED</span> counter value.</td>
</tr>
</tbody>
</table>

</div>

All other values are reserved.

For more information, see INDEX in the description of the short format Counter packet header.

Byte 0 bits \[7:5\]  
This field reads as `0b001`.

Byte 0 bits \[4:2\]  
This field reads-as-zero.

###### Counter packet payload (12-bit counters are implemented)

Configurations  
<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-14-PMSIDR-EL1--Sampling-Profiling-ID-Register?lang=en#reg_aarch64_pmsidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-14-PMSIDR-EL1--Sampling-Profiling-ID-Register?lang=en#reg_aarch64_pmsidr_el1">PMSIDR_EL1</a>.CountSize indicates the size of counter implemented.

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-11 Counter packet payload</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89db4?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89db4" alt="Counter packet payload" />

</div>

Byte 1 bits \[7:4\]  
This field reads as `0b0000`.

COUNT, byte 1 bits \[3:0\], byte \<0\>  
Unsigned counter value.

The counters are saturating, meaning the value `0xFFF` indicates the count has saturated.

For each INDEX value, the smallest value of this counter is <span class="small">IMPLEMENTATION DEFINED</span>.

###### Counter packet payload (16-bit counters are implemented)

Configurations  
<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-14-PMSIDR-EL1--Sampling-Profiling-ID-Register?lang=en#reg_aarch64_pmsidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-14-PMSIDR-EL1--Sampling-Profiling-ID-Register?lang=en#reg_aarch64_pmsidr_el1">PMSIDR_EL1</a>.CountSize indicates the size of counter implemented.

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-12 Counter packet payload</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac30?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac30" alt="Counter packet payload" />

</div>

COUNT, bytes \<1:0\>  
Unsigned counter value.

The counters are saturating, meaning the value `0xFFFF` indicates the count has saturated.

For each INDEX value, the smallest value of this counter is <span class="small">IMPLEMENTATION DEFINED</span>.
