##### ​K1.1.19 The Activity Monitors
Extension

##### K1.1.19 The Activity Monitors Extension

The following subsections describe <span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors when accessing the Activity Monitors registers in AArch32 state:

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-19-The-Activity-Monitors-Extension?lang=en#chdieiea" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-19-The-Activity-Monitors-Extension?lang=en#chdieiea"><span class="small">CONSTRAINED UNPREDICTABLE</span> accesses to AMEVCNTR0&lt;n&gt; and AMEVTYPER0&lt;n&gt;</a>.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-19-The-Activity-Monitors-Extension?lang=en#chddacae" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-19-The-Activity-Monitors-Extension?lang=en#chddacae"><span class="small">CONSTRAINED UNPREDICTABLE</span> accesses to AMEVCNTR1&lt;n&gt; and AMEVTYPER1&lt;n&gt;</a>.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-19-The-Activity-Monitors-Extension?lang=en#chdbecbb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-19-The-Activity-Monitors-Extension?lang=en#chdbecbb"><span class="small">CONSTRAINED UNPREDICTABLE</span> accesses to AMCNTENCLR1 and AMCNTENSET1</a>.

###### K1.1.19.1 <span class="small">CONSTRAINED UNPREDICTABLE</span> accesses to AMEVCNTR0\<n\> and AMEVTYPER0\<n\>

If \<n\> is greater than the number of architected activity monitor event counters, reads and writes of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-8-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_aarch32_amevcntr0n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-8-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_aarch32_amevcntr0n">AMEVCNTR0&lt;n&gt;</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-10-AMEVTYPER0-n---Activity-Monitors-Event-Type-Registers-0--n---0---3?lang=en#reg_aarch32_amevtyper0n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-10-AMEVTYPER0-n---Activity-Monitors-Event-Type-Registers-0--n---0---3?lang=en#reg_aarch32_amevtyper0n">AMEVTYPER0&lt;n&gt;</a> are <span class="small">CONSTRAINED UNPREDICTABLE</span>, and the following behaviors are permitted:

- Accesses to the register are <span class="small">UNDEFINED</span>.

- Accesses to the register behave as RAZ/WI.

- Accesses to the register execute as a NOP.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-2-AMCGCR--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_aarch32_amcgcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-2-AMCGCR--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_aarch32_amcgcr">AMCGCR</a>.CG0NC identifies the number of architected activity monitor event counters.

###### K1.1.19.2 <span class="small">CONSTRAINED UNPREDICTABLE</span> accesses to AMEVCNTR1\<n\> and AMEVTYPER1\<n\>

If \<n\> is greater than the number of auxiliary activity monitor event counters, reads and writes of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-9-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch32_amevcntr1n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-9-AMEVCNTR1-n---Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch32_amevcntr1n">AMEVCNTR1&lt;n&gt;</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-11-AMEVTYPER1-n---Activity-Monitors-Event-Type-Registers-1--n---0---15?lang=en#reg_aarch32_amevtyper1n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-11-AMEVTYPER1-n---Activity-Monitors-Event-Type-Registers-1--n---0---15?lang=en#reg_aarch32_amevtyper1n">AMEVTYPER1&lt;n&gt;</a> are <span class="small">CONSTRAINED UNPREDICTABLE</span>, and the following behaviors are permitted:

- Accesses to the register are <span class="small">UNDEFINED</span>.

- Accesses to the register behave as RAZ/WI.

- Accesses to the register execute as a NOP.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-2-AMCGCR--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_aarch32_amcgcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-2-AMCGCR--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_aarch32_amcgcr">AMCGCR</a>.CG1NC identifies the number of auxiliary activity monitor event counters.

###### K1.1.19.3 <span class="small">CONSTRAINED UNPREDICTABLE</span> accesses to AMCNTENCLR1 and AMCNTENSET1

If the number of auxiliary activity monitor event counters that are implemented is zero, reads and writes of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-4-AMCNTENCLR1--Activity-Monitors-Count-Enable-Clear-Register-1?lang=en#reg_aarch32_amcntenclr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-4-AMCNTENCLR1--Activity-Monitors-Count-Enable-Clear-Register-1?lang=en#reg_aarch32_amcntenclr1">AMCNTENCLR1</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-6-AMCNTENSET1--Activity-Monitors-Count-Enable-Set-Register-1?lang=en#reg_aarch32_amcntenset1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-6-AMCNTENSET1--Activity-Monitors-Count-Enable-Set-Register-1?lang=en#reg_aarch32_amcntenset1">AMCNTENSET1</a> are <span class="small">CONSTRAINED UNPREDICTABLE</span>, and the following behaviors are permitted:

- Accesses to the register are <span class="small">UNDEFINED</span>.

- Accesses to the register behave as RAZ/WI.

- Accesses to the register execute as a NOP.

> #### Note
>
> The number of auxiliary activity monitor event counters that are implemented is zero exactly when <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-1-AMCFGR--Activity-Monitors-Configuration-Register?lang=en#reg_aarch32_amcfgr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-1-AMCFGR--Activity-Monitors-Configuration-Register?lang=en#reg_aarch32_amcfgr">AMCFGR</a>.NCG is `0b0000`.
