#### ​H8.5 External debug interface register
access permissions

#### H8.5 External debug interface register access permissions

Some external accesses to debug registers and Performance Monitor registers are not permitted and return an error response if:

- The Core power domain is powered down or is in low-power state where the registers cannot be accessed.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babeabbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babeabbd">OSLSR</a>.OSLK == 1. The OS Lock is locked.

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_doublelock" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_doublelock">FEAT_DoubleLock</a> is implemented and <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-5-DoubleLockStatus?lang=en#asl_func_doublelockstatus_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-5-DoubleLockStatus?lang=en#asl_func_doublelockstatus_0"><code>DoubleLockStatus</code></a>`()` == TRUE. The OS Double Lock is locked.

- The access is disabled by either the authentication interface or secure monitor.

Not all registers are affected in all of these cases. For more information, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-5-External-debug-interface-register-access-permissions/-H8-5-4-External-debug-interface-register-access-permissions-summary?lang=en#cihijifd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-5-External-debug-interface-register-access-permissions/-H8-5-4-External-debug-interface-register-access-permissions-summary?lang=en#cihijifd">External debug interface register access permissions summary</a>.
