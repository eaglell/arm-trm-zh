##### ​B2.6.1 Instruction Synchronization
Barrier

##### B2.6.1 Instruction Synchronization Barrier

An `ISB` instruction ensures that all instructions that come after the `ISB` instruction in program order are fetched from the cache or memory after the `ISB` instruction has completed. Using an `ISB` ensures that the effects of context-changing operations executed before the `ISB` are visible to the instructions fetched after the `ISB` instruction. Examples of context-changing operations that require the insertion of an `ISB` instruction to ensure the effects of the operation are visible to instructions fetched after the `ISB` instruction are:

- Completed cache and TLB maintenance instructions.

- Changes to System registers.

Any context-changing operations appearing in program order after the `ISB` instruction take effect only after the `ISB` has been executed.

The pseudocode function for the operation of an `ISB` is <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-639-InstructionSynchronizationBarrier?lang=en#asl_func_instructionsynchronizationbarrier_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-639-InstructionSynchronizationBarrier?lang=en#asl_func_instructionsynchronizationbarrier_0"><code>InstructionSynchronizationBarrier</code></a>`()`.

See also <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-8-Pseudocode-description-of-general-memory-System-instructions/-D7-8-8-Memory-barriers?lang=en#chdhfihd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-8-Pseudocode-description-of-general-memory-System-instructions/-D7-8-8-Memory-barriers?lang=en#chdhfihd">Memory barriers</a>.
