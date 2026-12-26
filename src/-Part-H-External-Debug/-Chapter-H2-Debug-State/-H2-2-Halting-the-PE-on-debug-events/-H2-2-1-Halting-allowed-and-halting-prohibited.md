##### ​H2.2.1 Halting allowed and halting
prohibited

##### H2.2.1 Halting allowed and halting prohibited

Halting can be either allowed or prohibited:

- Halting is always prohibited in Debug state.

- Halting is always prohibited when <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-5-DoubleLockStatus?lang=en#asl_func_doublelockstatus_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-5-DoubleLockStatus?lang=en#asl_func_doublelockstatus_0"><code>DoubleLockStatus</code></a>`()` == TRUE.

  - This means that <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_doublelock" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_doublelock">FEAT_DoubleLock</a> is implemented and OS Double lock is locked.

- Halting is also controlled by the <span class="small">IMPLEMENTATION DEFINED</span> authentication interface, and is prohibited when all of the following apply:

  - The PE is in Non-secure state and <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-28-ExternalInvasiveDebugEnabled?lang=en#asl_func_externalinvasivedebugenabled_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-28-ExternalInvasiveDebugEnabled?lang=en#asl_func_externalinvasivedebugenabled_0"><code>ExternalInvasiveDebugEnabled</code></a>`()` == FALSE.

  - The PE is in Secure state and <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-35-ExternalSecureInvasiveDebugEnabled?lang=en#asl_func_externalsecureinvasivedebugenabled_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-35-ExternalSecureInvasiveDebugEnabled?lang=en#asl_func_externalsecureinvasivedebugenabled_0"><code>ExternalSecureInvasiveDebugEnabled</code></a>`()` == FALSE.

  - The PE is in Realm state and <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-31-ExternalRealmInvasiveDebugEnabled?lang=en#asl_func_externalrealminvasivedebugenabled_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-31-ExternalRealmInvasiveDebugEnabled?lang=en#asl_func_externalrealminvasivedebugenabled_0"><code>ExternalRealmInvasiveDebugEnabled</code></a>`()` == FALSE.

  - The PE is in Root state and <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-33-ExternalRootInvasiveDebugEnabled?lang=en#asl_func_externalrootinvasivedebugenabled_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-33-ExternalRootInvasiveDebugEnabled?lang=en#asl_func_externalrootinvasivedebugenabled_0"><code>ExternalRootInvasiveDebugEnabled</code></a>`()` == FALSE.

- Otherwise, halting is allowed.

<!-- -->

<!-- -->

For more information, see:

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-2-Halting-the-PE-on-debug-events/-H2-2-8-Pseudocode-description-of-Halting-on-debug-events?lang=en#babejbha" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-2-Halting-the-PE-on-debug-events/-H2-2-8-Pseudocode-description-of-Halting-on-debug-events?lang=en#babejbha">Pseudocode description of Halting on debug events</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H1-About-External-Debug/-H1-3-Required-debug-authentication?lang=en#chdcffea" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H1-About-External-Debug/-H1-3-Required-debug-authentication?lang=en#chdcffea">Required debug authentication</a>.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface?lang=en#cacbjead" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface?lang=en#cacbjead">Recommended External Debug Interface</a>.
