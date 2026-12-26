##### ​D15.3.2 Accessing System PMU
counters

##### D15.3.2 Accessing System PMU counters

<div class="documents-inline-definition-list">

I <sub>ZWVKD</sub>  
<div id="zwvkd">

A System PMU counter \<n\> is selected by setting <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-50-SPMSELR-EL0--System-Performance-Monitors-Select-Register?lang=en#reg_aarch64_spmselr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-50-SPMSELR-EL0--System-Performance-Monitors-Select-Register?lang=en#reg_aarch64_spmselr_el0">SPMSELR_EL0</a>.BANK to \<n <span class="small">DIV</span> 16\>, where 0 ≤ n ≤ 63.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RHHZC</sub>  
<div id="rhhzc">

There are no mechanisms to trap accesses to individual counters, ranges of counters, or unimplemented counters in a System PMU. If not trapped by a higher priority exception, then accesses to unimplemented counters in a System PMU are RAZ/WI.

</div>

</div>
