##### ​H8.5.6 Reserved and unallocated
registers

##### H8.5.6 Reserved and unallocated registers

The default access requirements for reserved and unallocated registers are described in <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I1-Requirements-for-Memory-mapped-Components/-I1-3-Access-requirements-for-reserved-and-unallocated-registers?lang=en#cegbcacc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I1-Requirements-for-Memory-mapped-Components/-I1-3-Access-requirements-for-reserved-and-unallocated-registers?lang=en#cegbcacc">Access requirements for reserved and unallocated registers</a>.

> #### Note
>
> Reads of WO and writes to RO refers to the default access permissions for a register. For example, when the SLK field is 1, meaning that the relevant registers become RO, a memory-mapped write to a RW register is ignored, and not treated as a reserved access.

The following reserved registers are <span class="small">RES0</span> in all conditions, other than when debug power is off:

- All reserved CTI registers.

- For the debug registers, and Performance Monitors registers, if the implementation is CoreSight architecture compliant, and either <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is not implemented or the Core power domain is on, all reserved registers in the range `0xF00 - 0xFFC`. See <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-2-Management-register-access-permissions?lang=en#cihjgieg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-2-Management-register-access-permissions?lang=en#cihjgieg">Management register access permissions</a>.

Otherwise, the architecture defines that:

1.  <span id="cihcjcic">If</span> debug power is off, all register accesses, including reserved accesses, return an error.

2.  <span id="cihjdjch">For</span> reserved debug registers and Performance Monitors registers, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is implemented, and the Core power domain is off or in a low-power state, the response is an error. Otherwise, the response is a <span class="small">CONSTRAINED UNPREDICTABLE</span> choice of error or <span class="small">RES0</span>, when any of the following hold:

    Off  
    The Core power domain is either completely off or in a low-power state in which the Core power domain registers cannot be accessed.

    DLK  
    <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_doublelock" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_doublelock">FEAT_DoubleLock</a> is implemented and <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-5-DoubleLockStatus?lang=en#asl_func_doublelockstatus_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-5-DoubleLockStatus?lang=en#asl_func_doublelockstatus_0"><code>DoubleLockStatus</code></a>`()` == TRUE. The OS Double Lock is locked.

    OSLK  
    <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babeabbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babeabbd">OSLSR</a>.OSLK == 1. The OS Lock is locked.

3.  In addition, for reserved debug registers in the address ranges `0x400 - 0x4FC` and `0x800` `-` `0x8FC`, the response is a <span class="small">CONSTRAINED UNPREDICTABLE</span> choice of error or <span class="small">RES0</span> when conditions <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-5-External-debug-interface-register-access-permissions/-H8-5-6-Reserved-and-unallocated-registers?lang=en#cihcjcic" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-5-External-debug-interface-register-access-permissions/-H8-5-6-Reserved-and-unallocated-registers?lang=en#cihcjcic">1</a> or <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-5-External-debug-interface-register-access-permissions/-H8-5-6-Reserved-and-unallocated-registers?lang=en#cihjdjch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-5-External-debug-interface-register-access-permissions/-H8-5-6-Reserved-and-unallocated-registers?lang=en#cihjdjch">2</a> do not apply and:

    EDAD  
    <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-22-AllowExternalDebugAccess?lang=en#asl_func_allowexternaldebugaccess_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-22-AllowExternalDebugAccess?lang=en#asl_func_allowexternaldebugaccess_1"><code>AllowExternalDebugAccess</code></a>`()`== FALSE. External debug is disabled.

    > #### Note
    >
    > See also <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-5-External-debug-interface-register-access-permissions/-H8-5-3-Behavior-of-a-not-permitted-access?lang=en#cihhbjcd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-5-External-debug-interface-register-access-permissions/-H8-5-3-Behavior-of-a-not-permitted-access?lang=en#cihhbjcd">Behavior of a not permitted access</a>.

4.  In addition, for reserved Performance Monitors registers in the address ranges `0x000 - 0xEFC`, the response is a <span class="small">CONSTRAINED UNPREDICTABLE</span> choice of error or <span class="small">RES0</span> when conditions <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-5-External-debug-interface-register-access-permissions/-H8-5-6-Reserved-and-unallocated-registers?lang=en#cihcjcic" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-5-External-debug-interface-register-access-permissions/-H8-5-6-Reserved-and-unallocated-registers?lang=en#cihcjcic">1</a> or <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-5-External-debug-interface-register-access-permissions/-H8-5-6-Reserved-and-unallocated-registers?lang=en#cihjdjch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-5-External-debug-interface-register-access-permissions/-H8-5-6-Reserved-and-unallocated-registers?lang=en#cihjdjch">2</a> do not apply and:

    EPMAD  
    <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-24-AllowExternalPMUAccess?lang=en#asl_func_allowexternalpmuaccess_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-24-AllowExternalPMUAccess?lang=en#asl_func_allowexternalpmuaccess_1"><code>AllowExternalPMUAccess</code></a>`()` == FALSE. External Performance Monitor access is disabled.

    > #### Note
    >
    > See also <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-5-External-debug-interface-register-access-permissions/-H8-5-3-Behavior-of-a-not-permitted-access?lang=en#cihhbjcd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-5-External-debug-interface-register-access-permissions/-H8-5-3-Behavior-of-a-not-permitted-access?lang=en#cihhbjcd">Behavior of a not permitted access</a>.

5.  For reads of WO locations, the response is a <span class="small">CONSTRAINED UNPREDICTABLE</span> choice of error or <span class="small">RES0</span> when the architecture permits or requires a write to the location to return an error.

6.  For writes of RO locations, the response is a <span class="small">CONSTRAINED UNPREDICTABLE</span> choice of error or <span class="small">RES0</span> when the architecture permits or requires a read to the location to return an error.

7.  For reads and writes of locations for features that are not implemented, the response is a <span class="small">CONSTRAINED UNPREDICTABLE</span> choice of error or <span class="small">RES0</span> when the architecture permits or requires an access to the location to return an error if the feature is implemented.
