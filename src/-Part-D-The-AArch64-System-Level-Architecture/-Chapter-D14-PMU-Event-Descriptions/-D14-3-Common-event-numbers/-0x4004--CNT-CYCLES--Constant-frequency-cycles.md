##### ​0x4004, CNT_CYCLES, Constant
frequency cycles

##### `0x4004`, CNT_CYCLES, Constant frequency cycles

The counter increments at a constant frequency when the PE is not in `WFI` or `WFE` state, equal to the rate of increment of the System Counter, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-19-CNTPCT-EL0--Counter-timer-Physical-Count-Register?lang=en#reg_aarch64_cntpct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-19-CNTPCT-EL0--Counter-timer-Physical-Count-Register?lang=en#reg_aarch64_cntpct_el0">CNTPCT_EL0</a>.

When the PE is in `WFI` or `WFE` state:

- If FEAT_PMUv3p9 is implemented, then the counter does not count.

- Otherwise, it is <span class="small">IMPLEMENTATION SPECIFIC</span> whether the counter counts.

PMCEID0_EL0\[36\] reads as 1 if this event is implemented and 0 otherwise.
