##### ​0x8127, PMU_SNAPSHOT,
Successful PMU capture event

##### `0x8127`, PMU_SNAPSHOT, Successful PMU capture event

The counter counts each PMU snapshot Capture event that was successful, that is, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-22-PMSSCR-EL1--Performance-Monitors-Snapshot-Status-and-Capture-Register?lang=en#reg_aarch64_pmsscr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-22-PMSSCR-EL1--Performance-Monitors-Snapshot-Status-and-Capture-Register?lang=en#reg_aarch64_pmsscr_el1">PMSSCR_EL1</a>.NC is set to 0.

It is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the counter counts successful Capture events when the PE is in Debug state.
