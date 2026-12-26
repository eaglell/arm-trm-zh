#### ​I5.6 Generic Timer memory-mapped registers
overview

#### I5.6 Generic Timer memory-mapped registers overview

The Generic Timer memory-mapped registers are implemented as multiple register frames, with each register frame having its own base address, as follows:

- A single CNTCTLBase register frame, at base address CNTCTLBase.

- Between one and seven CNTBase*N* register frames, each with its own base address CNTBase*N*.

- For each CNTBase*N* register frame, if required, a CNTEL0Base*N* register frame, at base address CNTEL0Base*N*, that provides an EL0 view of the CNTBase*N* register frame.

For more information, see:

- <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components?lang=en#cjhgggic" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components?lang=en#cjhgggic">Memory-mapped timer components</a>.

- <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-2-The-CNTBaseN-and-CNTEL0BaseN-frames?lang=en#bgbffcbc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-2-The-CNTBaseN-and-CNTEL0BaseN-frames?lang=en#bgbffcbc">The CNTBaseN and CNTEL0BaseN frames</a>. This section includes the memory map of the CNTBase*N* and CNTBase*N* register frames.

- <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#bgbihgaj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#bgbihgaj">The CNTCTLBase frame</a>. This section includes the memory map of the CNTCTLBase register frame.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K6-Additional-Information-for-Implementations-of-the-Generic-Timer/-K6-1-Providing-a-complete-set-of-features-in-a-system-level-implementation?lang=en#bgbifjfe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K6-Additional-Information-for-Implementations-of-the-Generic-Timer/-K6-1-Providing-a-complete-set-of-features-in-a-system-level-implementation?lang=en#bgbifjfe">Providing a complete set of features in a system level implementation</a> gives an implementation example for a system level implementation of the Generic Timer.
