##### ​H3.7.1 Pseudocode description of Reset
Catch debug event

##### H3.7.1 Pseudocode description of Reset Catch debug event

The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-95-CheckResetCatch?lang=en#asl_func_checkresetcatch_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-95-CheckResetCatch?lang=en#asl_func_checkresetcatch_0"><code>CheckResetCatch</code></a>`()` function is called after reset before executing any instruction.

The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-94-CheckPendingResetCatch?lang=en#asl_func_checkpendingresetcatch_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-94-CheckPendingResetCatch?lang=en#asl_func_checkpendingresetcatch_0"><code>CheckPendingResetCatch</code></a>`()` function is called before an instruction is executed. If a Reset Catch is pending, it generates the Reset Catch debug event.
