##### ​I3.1.3 Synchronization of changes to the
memory-mapped views

##### I3.1.3 Synchronization of changes to the memory-mapped views

<div class="documents-inline-definition-list">

I <sub>CJJNX</sub>  
<div id="cjjnx">

Synchronization complies with <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I1-Requirements-for-Memory-mapped-Components/-I1-2-Synchronization-of-memory-mapped-registers?lang=en#chdhgbbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I1-Requirements-for-Memory-mapped-Components/-I1-2-Synchronization-of-memory-mapped-registers?lang=en#chdhgbbd">Synchronization of memory-mapped registers</a>.

In particular, if a Performance Monitor is visible in both System register and an external view, and is accessed simultaneously through these two mechanisms, the behavior must be as if the accesses occurred atomically and in any order. For more information, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-3-Synchronization-of-changes-to-the-external-debug-registers?lang=en#ciheghgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-3-Synchronization-of-changes-to-the-external-debug-registers?lang=en#ciheghgh">Synchronization of changes to the external debug registers</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YWTNH</sub>  
<div id="ywtnh">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_pmuv3_extpmn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_pmuv3_extpmn">FEAT_PMUv3_EXTPMN</a> is implemented, then external accesses to <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-6-PMCCR--PMU-Configuration-Control-Register?lang=en#reg_pmu_pmccr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-6-PMCCR--PMU-Configuration-Control-Register?lang=en#reg_pmu_pmccr">PMCCR</a>.OSLO are required to be observable to the indirect reads made in determining the response to subsequent external accesses without explicit synchronization.

</div>

</div>
