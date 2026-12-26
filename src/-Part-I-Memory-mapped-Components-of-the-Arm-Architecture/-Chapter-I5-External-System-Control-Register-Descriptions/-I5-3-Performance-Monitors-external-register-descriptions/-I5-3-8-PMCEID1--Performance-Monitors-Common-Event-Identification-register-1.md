##### ​I5.3.8
PMCEID1, Performance Monitors Common Event Identification
register 1

##### I5.3.8 PMCEID1, Performance Monitors Common Event Identification register 1

The PMCEID1 characteristics are:

Purpose  
Defines which Common architectural events and Common microarchitectural events are implemented, or counted, using PMU events in the range `0x020` to `0x03F`.

For more information about the Common events and the use of the PMCEIDn registers, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-2-The-PMU-event-number-space-and-common-events?lang=en#cacidecj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-2-The-PMU-event-number-space-and-common-events?lang=en#cacidecj">‘The PMU event number space and common events’</a>.

Use of this register is deprecated.

> #### Note
>
> This view of the register was previously called PMCEID1_EL0.

<!-- -->

Configuration  
External register PMCEID1 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-5-PMCEID1-EL0--Performance-Monitors-Common-Event-Identification-Register-1?lang=en#reg_aarch64_pmceid1_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-5-PMCEID1-EL0--Performance-Monitors-Common-Event-Identification-Register-1?lang=en#reg_aarch64_pmceid1_el0">PMCEID1_EL0[31:0]</a>.

External register PMCEID1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-4-PMCEID1--Performance-Monitors-Common-Event-Identification-register-1?lang=en#reg_aarch32_pmceid1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-4-PMCEID1--Performance-Monitors-Common-Event-Identification-register-1?lang=en#reg_aarch32_pmceid1">PMCEID1[31:0]</a>.

This register is present only when FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMCEID1 are <span class="small">RES0</span>.

PMCEID1 is in the Core power domain.

<!-- -->

Attributes  
PMCEID1 is a 32-bit register.

###### Field descriptions

<div id="pmu_pmceid1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abc8?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abc8" />

</div>

<span id="field_pmu_pmceid1_fieldset_0_idn">ID\<n\>, bit \[n\], for n = 31 to 0</span>  
ID\[n\] corresponds to Common event (`0x0020` + n).

For each bit:

| **ID\<n\>** | **Meaning**                                          |
|-------------|------------------------------------------------------|
| `'0'`       | The Common event is not implemented, or not counted. |
| `'1'`       | The Common event is implemented.                     |

When the value of a bit in the field is 1, the corresponding Common event is implemented and counted.

> #### Note
>
> Arm recommends that if a Common event is never counted, the value of the corresponding bit is 0.

A bit that corresponds to a reserved event number is reserved. The value might be used in a future revision of the architecture to identify an additional Common event.

> #### Note
>
> Such an event might be added retrospectively to an earlier version of the PMU architecture, provided the event does not require any additional PMU features and has an event number that can be represented in the PMCEID\<n\> registers of that earlier version of the PMU architecture.

###### Accessing PMCEID1

> #### Note
>
> `AllowExternalPMUAccess()` has a new definition from Armv8.4. Refer to the Pseudocode definitions for more information.

Accesses to this register use the following encodings:

Accessible at offset `0xE24` from the PMU block

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == `'0'`) and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
