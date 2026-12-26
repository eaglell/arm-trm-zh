##### ​D18.2.9
Timestamp packet

##### D18.2.9 Timestamp packet

Purpose  
The 64-bit timestamp value when the operation was sampled.

The Timestamp packet is at the end of the record. If the Timestamp packet is not present, an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-5-End-packet?lang=en#packet_spe_end_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-5-End-packet?lang=en#packet_spe_end_packet">End packet</a> is at the end of the record.

Attributes  
Multi-part packet comprising:

- 8-bit header.
- 64-bit payload.

###### Timestamp packet header

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-38 Timestamp packet header</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2f2?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2f2" alt="Timestamp packet header" />

</div>

Byte 0 bits \[7:6\]  
This field reads as `0b01`.

SZ, byte 0 bits \[5:4\]  
Payload size.

<div>

| **SZ** | **Description** |
|--------|-----------------|
| `0b11` | Doubleword.     |

</div>

This field reads as `0b11`.

Byte 0 bits \[3:0\]  
This field reads as `0b0001`.

###### Timestamp packet payload

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-39 Timestamp packet payload</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a452?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a452" alt="Timestamp packet payload" />

</div>

TS, bytes \<7:0\>  
Timestamp value when the sample was taken. The value depends on the result of <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-53-CollectTimeStamp?lang=en#asl_func_collecttimestamp_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-53-CollectTimeStamp?lang=en#asl_func_collecttimestamp_0"><code>CollectTimeStamp</code></a>`()`:

- If `TimeStamp_Virtual`, the value of <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-645-PhysicalCountInt?lang=en#asl_func_physicalcountint_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-645-PhysicalCountInt?lang=en#asl_func_physicalcountint_0"><code>PhysicalCountInt</code></a>`()` - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-30-CNTVOFF-EL2--Counter-timer-Virtual-Offset-Register?lang=en#reg_aarch64_cntvoff_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-30-CNTVOFF-EL2--Counter-timer-Virtual-Offset-Register?lang=en#reg_aarch64_cntvoff_el2">CNTVOFF_EL2</a>.
- If `TimeStamp_Physical`, the value of <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-645-PhysicalCountInt?lang=en#asl_func_physicalcountint_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-645-PhysicalCountInt?lang=en#asl_func_physicalcountint_0"><code>PhysicalCountInt</code></a>`()`.
- If `TimeStamp_OffsetPhysical`, the value of <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-645-PhysicalCountInt?lang=en#asl_func_physicalcountint_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-645-PhysicalCountInt?lang=en#asl_func_physicalcountint_0"><code>PhysicalCountInt</code></a>`()` - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-21-CNTPOFF-EL2--Counter-timer-Physical-Offset-Register?lang=en#reg_aarch64_cntpoff_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-21-CNTPOFF-EL2--Counter-timer-Physical-Offset-Register?lang=en#reg_aarch64_cntpoff_el2">CNTPOFF_EL2</a>. Only supported when <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_ecv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_ecv">FEAT_ECV</a> is implemented.

If <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-53-CollectTimeStamp?lang=en#asl_func_collecttimestamp_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-53-CollectTimeStamp?lang=en#asl_func_collecttimestamp_0"><code>CollectTimeStamp</code></a>`()` returns `TimeStamp_None`, then the Timestamp packet is not included and an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-5-End-packet?lang=en#packet_spe_end_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-2-Alphabetical-list-of-Statistical-Profiling-Extension-packets/-D18-2-5-End-packet?lang=en#packet_spe_end_packet">End packet</a> is at the end of the record.

However, if the Generic Timer System counter is disabled and <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-53-CollectTimeStamp?lang=en#asl_func_collecttimestamp_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-53-CollectTimeStamp?lang=en#asl_func_collecttimestamp_0"><code>CollectTimeStamp</code></a>`()` returns a value other than `TimeStamp_None`, then it is <span class="small">IMPLEMENTATION DEFINED</span> which of the following occurs:

- The Statistical Profiling Unit behaves as if <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-53-CollectTimeStamp?lang=en#asl_func_collecttimestamp_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-53-CollectTimeStamp?lang=en#asl_func_collecttimestamp_0"><code>CollectTimeStamp</code></a>`()` returns the value `TimeStamp_None`.
- The value of this field in the record is <span class="small">UNKNOWN</span>.

> #### Note
>
> This set of behaviors is only permitted when the actual System counter is disabled, that is, when CNTEN.EN is `0b0`. It does not apply when the System counter is enabled but not accessible at the current Exception level.
