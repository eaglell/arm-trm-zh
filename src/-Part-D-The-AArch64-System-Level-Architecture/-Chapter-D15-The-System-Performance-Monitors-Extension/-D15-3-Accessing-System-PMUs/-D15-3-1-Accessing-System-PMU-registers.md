##### ​D15.3.1 Accessing System PMU
registers

##### D15.3.1 Accessing System PMU registers

<div class="documents-inline-definition-list">

R <sub>NKSGW</sub>  
<div id="nksgw">

A System PMU that is shared by multiple PEs implements multi-copy atomicity for writes to the System PMU registers, with each of those PEs being observers of writes to the registers:

- All writes to the same System PMU register are serialized, meaning they are observed in the same order by all observers, although some observers might not observe all of the writes.

- A read of a System PMU register does not observe a direct write until all observers observe that direct write.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TZFBD</sub>  
<div id="tzfbd">

> <span class="documents-figcap"> Example D15-2 Observing a write to System PMU registers </span>
>
> <div>
>
> </div>
>
> When observing a write to System PMU registers, this means observing all effects of the write. For example:
>
> - The effect writing to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-39-SPMEVCNTR-n--EL0--System-Performance-Monitors-Event-Count-Register--n---0---63?lang=en#reg_aarch64_spmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-39-SPMEVCNTR-n--EL0--System-Performance-Monitors-Event-Count-Register--n---0---63?lang=en#reg_aarch64_spmevcntrn_el0">SPMEVCNTR&lt;n&gt;_EL0</a> is to set the value of the counter to the value that was written.
>
> - The effect writing a 1 to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-46-SPMOVSCLR-EL0--System-Performance-Monitors-Overflow-Flag-Status-Clear-Register?lang=en#reg_aarch64_spmovsclr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-46-SPMOVSCLR-EL0--System-Performance-Monitors-Overflow-Flag-Status-Clear-Register?lang=en#reg_aarch64_spmovsclr_el0">SPMOVSCLR_EL0</a>\[n\] is to clear both <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-46-SPMOVSCLR-EL0--System-Performance-Monitors-Overflow-Flag-Status-Clear-Register?lang=en#reg_aarch64_spmovsclr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-46-SPMOVSCLR-EL0--System-Performance-Monitors-Overflow-Flag-Status-Clear-Register?lang=en#reg_aarch64_spmovsclr_el0">SPMOVSCLR_EL0</a>\[n\] and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-47-SPMOVSSET-EL0--System-Performance-Monitors-Overflow-Flag-Status-Set-Register?lang=en#reg_aarch64_spmovsset_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-47-SPMOVSSET-EL0--System-Performance-Monitors-Overflow-Flag-Status-Set-Register?lang=en#reg_aarch64_spmovsset_el0">SPMOVSSET_EL0</a>\[n\] to 0.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TVFHH</sub>  
<div id="tvfhh">

The System PMU is also an observer of writes to the System PMU registers that makes indirect reads and indirect writes of the registers when counting events.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XFHMP</sub>  
<div id="xfhmp">

A direct write to a System PMU register that has been synchronized by a Context synchronization event on the PE performing the direct write will be observable to all observers in finite time.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BXJVP</sub>  
<div id="bxjvp">

A `DSB` instruction ordered after a direct write to a System PMU register does not complete until all observers observe the direct write. A Context synchronization event is required to create the order between the direct write and the `DSB` instruction.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YPSBB</sub>  
<div id="ypsbb">

Because a direct read from a System register in program order following a direct write to the same System register will observe the write to the register, reading back from that register also guarantees that all observers observe the direct write.

</div>

</div>
