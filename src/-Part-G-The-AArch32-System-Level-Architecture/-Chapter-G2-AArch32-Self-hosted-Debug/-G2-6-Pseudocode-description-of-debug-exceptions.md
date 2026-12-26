#### ​G2.6 Pseudocode description of debug
exceptions

#### G2.6 Pseudocode description of debug exceptions

The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-19-AArch32-Abort?lang=en#asl_func_aarch32_abort_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-19-AArch32-Abort?lang=en#asl_func_aarch32_abort_1"><code>AArch32_Abort</code></a>`()` function processes <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-454-FaultRecord?lang=en#asl_type_faultrecord" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-454-FaultRecord?lang=en#asl_type_faultrecord"><code>FaultRecord</code></a>`()`, as described in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-8-Pseudocode-description-of-general-memory-System-instructions/-G4-8-7-Abort-exceptions?lang=en#beibdebj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-8-Pseudocode-description-of-general-memory-System-instructions/-G4-8-7-Abort-exceptions?lang=en#beibdebj">Abort exceptions</a>, and generates:

- Data Abort exceptions for watchpoints.

- Prefetch Abort exceptions for all other debug exceptions.
