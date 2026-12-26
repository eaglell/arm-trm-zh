##### ​H3.6.2 Pseudocode description of OS Unlock
Catch debug event

##### H3.6.2 Pseudocode description of OS Unlock Catch debug event

The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-90-CheckOSUnlockCatch?lang=en#asl_func_checkosunlockcatch_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-90-CheckOSUnlockCatch?lang=en#asl_func_checkosunlockcatch_0"><code>CheckOSUnlockCatch</code></a>`()` function is called when the OS Lock is unlocked.

The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-93-CheckPendingOSUnlockCatch?lang=en#asl_func_checkpendingosunlockcatch_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-93-CheckPendingOSUnlockCatch?lang=en#asl_func_checkpendingosunlockcatch_0"><code>CheckPendingOSUnlockCatch</code></a>`()` function is called before an instruction is executed. If an OS Unlock Catch is pending, it generates the debug event.
