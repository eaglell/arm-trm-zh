##### ​F1.8.2 Pseudocode details of system
calls

##### F1.8.2 Pseudocode details of system calls

The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-44-AArch32-CallSupervisor?lang=en#asl_func_aarch32_callsupervisor_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-44-AArch32-CallSupervisor?lang=en#asl_func_aarch32_callsupervisor_1"><code>AArch32_CallSupervisor</code></a>`()` pseudocode function generates a Supervisor Call exception. Valid execution of the `SVC` instruction calls this function.

The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-43-AArch32-CallHypervisor?lang=en#asl_func_aarch32_callhypervisor_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-43-AArch32-CallHypervisor?lang=en#asl_func_aarch32_callhypervisor_1"><code>AArch32_CallHypervisor</code></a>`()` pseudocode function generates an HVC exception. Valid execution of the `HVC` instruction calls this function.
