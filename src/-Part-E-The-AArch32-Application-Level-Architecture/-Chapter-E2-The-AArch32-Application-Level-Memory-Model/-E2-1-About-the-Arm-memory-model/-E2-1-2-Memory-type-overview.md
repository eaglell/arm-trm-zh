##### ​E2.1.2 Memory
type overview

##### E2.1.2 Memory type overview

The architecture provides the following mutually-exclusive memory types:

Normal  
This is generally used for the majority of memory operations, both read/write and read-only operations.

Device  
The Arm architecture forbids speculative reads of any type of Device memory. This means Device memory types are suitable attributes for read-sensitive locations.

Locations of the memory map that are assigned to peripherals are usually assigned the Device memory attribute.

Device memory has additional attributes that have the following effects:

- They prevent aggregation of reads and writes, maintaining the number and size of the specified memory accesses. See <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes/-E2-8-2-Device-memory?lang=en#aa32chdihfja" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes/-E2-8-2-Device-memory?lang=en#aa32chdihfja">Gathering</a>.

- They preserve the access order and synchronization requirements, both for accesses to a single peripheral and where there is a synchronization requirement on the observability of one or more memory write and read accesses. See <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes/-E2-8-2-Device-memory?lang=en#aa32chdibdaj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes/-E2-8-2-Device-memory?lang=en#aa32chdibdaj">Reordering</a>

- They indicate whether a write can be acknowledged other than at the end point. See <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes/-E2-8-2-Device-memory?lang=en#aa32chdeaeaj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes/-E2-8-2-Device-memory?lang=en#aa32chdeaeaj">Early Write Acknowledgement</a>.

For more information on Normal memory and Device memory, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes?lang=en#aa32chddaiha" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes?lang=en#aa32chddaiha">Memory types and attributes</a>.

> #### Note
>
> Earlier versions of the Arm architecture defined a single Device memory type and a Strongly-ordered memory type. A Note in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes/-E2-8-2-Device-memory?lang=en#aa32chdjgcgc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-8-Memory-types-and-attributes/-E2-8-2-Device-memory?lang=en#aa32chdjgcgc">Device memory</a> describes how these memory types map onto the memory types used from the introduction of Armv8.
