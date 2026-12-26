##### ​K1.2.7 The Activity Monitors
Extension

##### K1.2.7 The Activity Monitors Extension

If \<n\> is greater than the number of architected activity monitor event counters, reads and writes of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-9-AMEVCNTR0-n--EL0--Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_aarch64_amevcntr0n_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-9-AMEVCNTR0-n--EL0--Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_aarch64_amevcntr0n_el0">AMEVCNTR0&lt;n&gt;_EL0</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-13-AMEVTYPER0-n--EL0--Activity-Monitors-Event-Type-Registers-0--n---0---3?lang=en#reg_aarch64_amevtyper0n_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-13-AMEVTYPER0-n--EL0--Activity-Monitors-Event-Type-Registers-0--n---0---3?lang=en#reg_aarch64_amevtyper0n_el0">AMEVTYPER0&lt;n&gt;_EL0</a> are <span class="small">CONSTRAINED UNPREDICTABLE</span>, and the following behaviors are permitted:

- Accesses to the register are <span class="small">UNDEFINED</span>.

- Accesses to the register behave as RAZ/WI.

- Accesses to the register execute as a NOP.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-3-AMCGCR-EL0--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_aarch64_amcgcr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-3-AMCGCR-EL0--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_aarch64_amcgcr_el0">AMCGCR_EL0</a>.CG0NC identifies the number of architected activity monitor event counters.

If \<n\> is greater than the number of auxiliary activity monitor event counters, reads and writes of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0">AMEVCNTR1&lt;n&gt;_EL0</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-14-AMEVTYPER1-n--EL0--Activity-Monitors-Event-Type-Registers-1--n---0---15?lang=en#reg_aarch64_amevtyper1n_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-14-AMEVTYPER1-n--EL0--Activity-Monitors-Event-Type-Registers-1--n---0---15?lang=en#reg_aarch64_amevtyper1n_el0">AMEVTYPER1&lt;n&gt;_EL0</a> are <span class="small">CONSTRAINED UNPREDICTABLE</span>, and the following behaviors are permitted:

- Accesses to the register are <span class="small">UNDEFINED</span>.

- Accesses to the register behave as RAZ/WI.

- Accesses to the register execute as a NOP.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-3-AMCGCR-EL0--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_aarch64_amcgcr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-3-AMCGCR-EL0--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_aarch64_amcgcr_el0">AMCGCR_EL0</a>.CG1NC identifies the number of auxiliary activity monitor event counters.

If the number of auxiliary activity monitor event counters that are implemented is zero, reads and writes of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-5-AMCNTENCLR1-EL0--Activity-Monitors-Count-Enable-Clear-Register-1?lang=en#reg_aarch64_amcntenclr1_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-5-AMCNTENCLR1-EL0--Activity-Monitors-Count-Enable-Clear-Register-1?lang=en#reg_aarch64_amcntenclr1_el0">AMCNTENCLR1_EL0</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-6-AMCNTENSET0-EL0--Activity-Monitors-Count-Enable-Set-Register-0?lang=en#reg_aarch64_amcntenset0_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-6-AMCNTENSET0-EL0--Activity-Monitors-Count-Enable-Set-Register-0?lang=en#reg_aarch64_amcntenset0_el0">AMCNTENSET0_EL0</a> are <span class="small">CONSTRAINED UNPREDICTABLE</span>, and the following behaviors are permitted:

- Accesses to the register are <span class="small">UNDEFINED</span>.

- Accesses to the register behave as RAZ/WI.

- Accesses to the register execute as a NOP.

> #### Note
>
> The number of auxiliary activity monitor event counters that are implemented is zero exactly when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-1-AMCFGR-EL0--Activity-Monitors-Configuration-Register?lang=en#reg_aarch64_amcfgr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-1-AMCFGR-EL0--Activity-Monitors-Configuration-Register?lang=en#reg_aarch64_amcfgr_el0">AMCFGR_EL0</a>.NCG is `0b0000`.
