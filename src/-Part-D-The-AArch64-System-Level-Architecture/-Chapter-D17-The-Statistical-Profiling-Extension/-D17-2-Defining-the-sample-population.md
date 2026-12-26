#### ​D17.2 Defining the sample population

#### D17.2 Defining the sample population

All samples are taken from a *population of operations*. The population is dynamic rather than static. That is, if a program executes the same operation multiple times (for example, because of loops and subroutines) then that operation appears multiple times in the population.

The operations are one of the following:

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe_archinst" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe_archinst">FEAT_SPE_ArchInst</a> is implemented, architecture instructions.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe_archinst" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe_archinst">FEAT_SPE_ArchInst</a> is not implemented, <span class="small">IMPLEMENTATION DEFINED</span> microarchitectural operations (micro-ops).

*Architecture instruction* means a single instruction that is defined by the A-profile instruction set architecture in AArch64 state.

An architecture instruction might create one or more micro-ops at any point in the execution pipeline. The definition of a micro-op is <span class="small">IMPLEMENTATION SPECIFIC</span>. An architecture instruction might create more than one micro-op for each instruction. A micro-op might also be removed or merged with another micro-op in the Execution stream, so an architecture instruction might create no micro-ops for an instruction. Any arbitrary translation of architecture instructions to an equivalent sequence of micro-ops is permitted.

This means that the relationship between a micro-op and an architecturally executed instruction is <span class="small">IMPLEMENTATION DEFINED</span>, and an architectural instruction of one type might be sampled as a micro-op of a different type. See also <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-2-Information-collected-for-micro-ops?lang=en#babdcifjd6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-2-Information-collected-for-micro-ops?lang=en#babdcifjd6">Information collected for micro-ops</a>. In some implementations, the relationship between architecture instructions and micro-ops might vary over time.

> #### Note
>
> Sampling from architecture instructions does not require that the instruction is architecturally executed.
