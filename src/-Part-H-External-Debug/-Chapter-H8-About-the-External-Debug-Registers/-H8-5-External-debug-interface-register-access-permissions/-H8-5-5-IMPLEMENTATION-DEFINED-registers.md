##### ​H8.5.5 IMPLEMENTATION
DEFINED registers

##### H8.5.5 <span class="small">IMPLEMENTATION DEFINED</span> registers

Register access permissions for <span class="small">IMPLEMENTATION DEFINED</span> debug, Performance Monitors, and CTI registers are <span class="small">IMPLEMENTATION DEFINED</span>, other than as follows:

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is implemented, then all of the following apply:

  - All debug and Performance Monitors registers, including <span class="small">IMPLEMENTATION DEFINED</span> registers, are implemented in the Core power domain and accesses return an error when the Core power domain is off or in a low-power state.

  - CTI registers, including <span class="small">IMPLEMENTATION DEFINED</span> registers, are implemented in the Debug power domain.

- When memory-mapped access to the external debug interface is supported, the additional constraints in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-4-Memory-mapped-accesses-to-the-external-debug-interface/-H8-4-1-Register-access-permissions-for-memory-mapped-accesses?lang=en#ciheihgc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-4-Memory-mapped-accesses-to-the-external-debug-interface/-H8-4-1-Register-access-permissions-for-memory-mapped-accesses?lang=en#ciheihgc">Register access permissions for memory-mapped accesses</a> apply to <span class="small">IMPLEMENTATION DEFINED</span> registers.
