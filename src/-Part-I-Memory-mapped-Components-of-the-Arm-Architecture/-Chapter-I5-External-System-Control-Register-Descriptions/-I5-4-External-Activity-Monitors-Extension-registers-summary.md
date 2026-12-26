#### ​I5.4 External Activity Monitors Extension
registers summary

#### I5.4 External Activity Monitors Extension registers summary

The memory-mapped interface to the Activity Monitors Extension registers provides read-only access to:

- Read-only copies of the Activity Monitors Extension System registers, with the exception of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babccfef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babccfef">AMUSERENR</a>.

- An implementation identification register, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-24-AMIIDR--Activity-Monitors-Implementation-Identification-Register?lang=en#reg_amu_amiidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-24-AMIIDR--Activity-Monitors-Implementation-Identification-Register?lang=en#reg_amu_amiidr">AMIIDR</a>.

- If they are implemented, the <span class="small">OPTIONAL</span> Activity Monitors CoreSight and ID registers.

The locations of the registers are defined as offsets from a base address. The base address of the memory-mapped view must be aligned to a 4KB boundary, but is otherwise <span class="small">IMPLEMENTATION DEFINED</span>. <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-4-External-Activity-Monitors-Extension-registers-summary/-I5-4-1-Activity-Monitors-external-register-views?lang=en#cjacgeeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-4-External-Activity-Monitors-Extension-registers-summary/-I5-4-1-Activity-Monitors-external-register-views?lang=en#cjacgeeh">Activity Monitors external register views</a> defines this memory map.
