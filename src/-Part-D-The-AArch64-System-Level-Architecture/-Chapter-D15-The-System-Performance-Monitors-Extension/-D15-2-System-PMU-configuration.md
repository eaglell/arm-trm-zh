#### ​D15.2 System PMU configuration

#### D15.2 System PMU configuration

<div class="documents-inline-definition-list">

I <sub>XCMGX</sub>  
<div id="xcmgx">

A System PMU is identified to software by the following registers:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-43-SPMIIDR-EL1--System-PMU-Implementation-Identification-Register?lang=en#reg_aarch64_spmiidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-43-SPMIIDR-EL1--System-PMU-Implementation-Identification-Register?lang=en#reg_aarch64_spmiidr_el1">SPMIIDR_EL1</a> uniquely identifies the component implementer and provides a part number code specific to that implementation. This register is <span class="small">OPTIONAL</span>, and if the register is not implemented, it is RAZ.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-38-SPMDEVARCH-EL1--System-Performance-Monitors-Device-Architecture-Register?lang=en#reg_aarch64_spmdevarch_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-38-SPMDEVARCH-EL1--System-Performance-Monitors-Device-Architecture-Register?lang=en#reg_aarch64_spmdevarch_el1">SPMDEVARCH_EL1</a> describes a generic programmers’ model for the System PMU that might be shared by multiple implementations. This register is <span class="small">OPTIONAL</span>, and if the register is not implemented, it is RAZ.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-37-SPMDEVAFF-EL1--System-Performance-Monitors-Device-Affinity-Register?lang=en#reg_aarch64_spmdevaff_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-37-SPMDEVAFF-EL1--System-Performance-Monitors-Device-Affinity-Register?lang=en#reg_aarch64_spmdevaff_el1">SPMDEVAFF_EL1</a> describes which PEs the System PMU is shared with, if any.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-32-SPMCFGR-EL1--System-Performance-Monitors-Configuration-Register?lang=en#reg_aarch64_spmcfgr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-32-SPMCFGR-EL1--System-Performance-Monitors-Configuration-Register?lang=en#reg_aarch64_spmcfgr_el1">SPMCFGR_EL1</a> describes the capabilities of the System PMU, including, but not limited to, the number and size of counters implemented by the System PMU.

- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-32-SPMCFGR-EL1--System-Performance-Monitors-Configuration-Register?lang=en#reg_aarch64_spmcfgr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-32-SPMCFGR-EL1--System-Performance-Monitors-Configuration-Register?lang=en#reg_aarch64_spmcfgr_el1">SPMCFGR_EL1</a>.NCG indicates the System PMU implements more than one Counter Group, then <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-33-SPMCGCR-n--EL1--System-PMU-Counter-Group-Configuration-Registers--n---0---1?lang=en#reg_aarch64_spmcgcrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-33-SPMCGCR-n--EL1--System-PMU-Counter-Group-Configuration-Registers--n---0---1?lang=en#reg_aarch64_spmcgcrn_el1">SPMCGCR&lt;n&gt;_EL1</a> indicates the number of counters in each Counter Group. Otherwise, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-33-SPMCGCR-n--EL1--System-PMU-Counter-Group-Configuration-Registers--n---0---1?lang=en#reg_aarch64_spmcgcrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-33-SPMCGCR-n--EL1--System-PMU-Counter-Group-Configuration-Registers--n---0---1?lang=en#reg_aarch64_spmcgcrn_el1">SPMCGCR&lt;n&gt;_EL1</a> are RAZ and all the counters are in the first Counter Group.

When these registers are implemented by a System PMU, software can use these registers along with pre-existing knowledge to determine configuration information about the System PMU, as follows:

1.  If software recognizes the identity of the System PMU in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-43-SPMIIDR-EL1--System-PMU-Implementation-Identification-Register?lang=en#reg_aarch64_spmiidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-43-SPMIIDR-EL1--System-PMU-Implementation-Identification-Register?lang=en#reg_aarch64_spmiidr_el1">SPMIIDR_EL1</a>, it can load a configuration for the System PMU.

2.  Otherwise, if software recognizes the architecture in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-38-SPMDEVARCH-EL1--System-Performance-Monitors-Device-Architecture-Register?lang=en#reg_aarch64_spmdevarch_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-38-SPMDEVARCH-EL1--System-Performance-Monitors-Device-Architecture-Register?lang=en#reg_aarch64_spmdevarch_el1">SPMDEVARCH_EL1</a>, it can load a generic configuration for the System PMU.

3.  Otherwise, software can use the capabilities described by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-32-SPMCFGR-EL1--System-Performance-Monitors-Configuration-Register?lang=en#reg_aarch64_spmcfgr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-32-SPMCFGR-EL1--System-Performance-Monitors-Configuration-Register?lang=en#reg_aarch64_spmcfgr_el1">SPMCFGR_EL1</a> to define a generic configuration for the System PMU.

The configuration contains, for instance, details of how the event configuration registers <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-42-SPMEVTYPER-n--EL0--System-Performance-Monitors-Event-Type-Register--n---0---63?lang=en#reg_aarch64_spmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-42-SPMEVTYPER-n--EL0--System-Performance-Monitors-Event-Type-Register--n---0---63?lang=en#reg_aarch64_spmevtypern_el0">SPMEVTYPER&lt;n&gt;_EL0</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-41-SPMEVFILTR-n--EL0--System-Performance-Monitors-Event-Filter-Control-Register--n---0---63?lang=en#reg_aarch64_spmevfiltrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-41-SPMEVFILTR-n--EL0--System-Performance-Monitors-Event-Filter-Control-Register--n---0---63?lang=en#reg_aarch64_spmevfiltrn_el0">SPMEVFILTR&lt;n&gt;_EL0</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-40-SPMEVFILT2R-n--EL0--System-Performance-Monitors-Event-Filter-Control-Register-2--n---0---63?lang=en#reg_aarch64_spmevfilt2rn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-40-SPMEVFILT2R-n--EL0--System-Performance-Monitors-Event-Filter-Control-Register-2--n---0---63?lang=en#reg_aarch64_spmevfilt2rn_el0">SPMEVFILT2R&lt;n&gt;_EL0</a>, are programmed, including but not limited to the following <span class="small">IMPLEMENTATION DEFINED</span> information:

- Field assignments.

- Whether additional features are implemented, such as threshold and edge detection.

- Whether an interrupt on counter overflow is implemented.

- Assignment of event codes to events.

- Definitions of events.

- Details of any fixed-function counters.

- Useful metrics derived from events.

- Security policies for allowing access to the System PMU from lower Exception levels.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YKJXW</sub>  
<div id="ykjxw">

A System PMU might statically divide its counters into an <span class="small">IMPLEMENTATION DEFINED</span> number of Counter Groups. The number of Counter Groups is identified to software by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-32-SPMCFGR-EL1--System-Performance-Monitors-Configuration-Register?lang=en#reg_aarch64_spmcfgr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-32-SPMCFGR-EL1--System-Performance-Monitors-Configuration-Register?lang=en#reg_aarch64_spmcfgr_el1">SPMCFGR_EL1</a>.NCG. At most 15 Counter Groups can be implemented. If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-32-SPMCFGR-EL1--System-Performance-Monitors-Configuration-Register?lang=en#reg_aarch64_spmcfgr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-32-SPMCFGR-EL1--System-Performance-Monitors-Configuration-Register?lang=en#reg_aarch64_spmcfgr_el1">SPMCFGR_EL1</a>.NCG is `0b0000`, then only one Counter Group is implemented, and all counters are in the first Counter Group.

Each Counter Group has an <span class="small">IMPLEMENTATION DEFINED</span> number of counters in that group, from zero to the value *max*. The number of counters in Counter Group \<n × 8 + m\>, is identified to software by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-33-SPMCGCR-n--EL1--System-PMU-Counter-Group-Configuration-Registers--n---0---1?lang=en#reg_aarch64_spmcgcrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-33-SPMCGCR-n--EL1--System-PMU-Counter-Group-Configuration-Registers--n---0---1?lang=en#reg_aarch64_spmcgcrn_el1">SPMCGCR&lt;n&gt;_EL1</a>.N\<m\>. The first counter in Counter Group \<n\> is SPMEVCNTR\<n × max\>\_EL0.

The value *max* depends on the number of Counter Groups implemented, and is defined by the following table:

<div>

| Number of Counter Groups | *max* |
|--------------------------|-------|
| 2                        | 32    |
| 3 or 4                   | 16    |
| Between 5 and 8          | 8     |
| Between 9 and 15         | 4     |

Table D15-1 Value of max when determining the first counter in a Counter Group

</div>

> <span class="documents-figcap"> Example D15-1 Determining the number of counters in a System PMU </span>
>
> <div>
>
> </div>
>
> The number of counters in a System PMU can be determined as described in the following example:
>
> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-32-SPMCFGR-EL1--System-Performance-Monitors-Configuration-Register?lang=en#reg_aarch64_spmcfgr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-32-SPMCFGR-EL1--System-Performance-Monitors-Configuration-Register?lang=en#reg_aarch64_spmcfgr_el1">SPMCFGR_EL1</a>.NCG reads as `0b0001`, indicating 2 Counter Groups.
>
> - SPMCGCR0_EL1 reads as `0x0000_0604`, indicating:
>
>   - Group 0 has four counters: SPMEVCNTR0_EL0 to SPMEVCNTR3_EL0.
>
>   - Group 1 has six counters: SPMEVCNTR32_EL0 to SPMEVCNTR37_EL0.
>
> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-32-SPMCFGR-EL1--System-Performance-Monitors-Configuration-Register?lang=en#reg_aarch64_spmcfgr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-32-SPMCFGR-EL1--System-Performance-Monitors-Configuration-Register?lang=en#reg_aarch64_spmcfgr_el1">SPMCFGR_EL1</a>.N reads as `0x09`, indicating 10 counters are implemented overall.

</div>

</div>
