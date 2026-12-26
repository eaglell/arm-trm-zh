##### ​C5.1.2 System instruction class encoding
overview

##### C5.1.2 System instruction class encoding overview

The encoding of the System instruction class describes each instruction as being either:

- A transfer to a System register. This is a System instruction with the semantics of a write.

- A transfer from a System register. This is a System instruction with the semantics of a read.

A System instruction that initiates an operation operates as if it was making a transfer to a register.

In the AArch64 instruction set, the decode structure for the System instruction class is:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b13e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b13e" />

</div>

Except for encodings allocated to <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-173-HINTE?lang=en#isa_hinte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-173-HINTE?lang=en#isa_hinte"><code>HINTE</code></a> if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_hinte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_hinte">FEAT_HINTE</a> is implemented, the value of `L` indicates the transfer direction:

0  
Transfer to System register.

1  
Transfer from System register.

The `op0` field is the top-level encoding of the System instruction type. Its possible values are:

`0b00`  
These encodings provide:

- Instructions with an immediate field for accessing <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>, the current PE state.

- The architectural hint instructions.

- Barriers and the `CLREX` instruction.

For more information about these encodings, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-3-op0----0b00--architectural-hints--barriers-and-CLREX--and-PSTATE-access?lang=en#babdbfic" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-3-op0----0b00--architectural-hints--barriers-and-CLREX--and-PSTATE-access?lang=en#babdbfic">op0 == <code>0b00</code>, architectural hints, barriers and CLREX, and PSTATE access</a>.

<!-- -->

`0b01`  
These encodings provide:

- Cache maintenance instructions.

- TLB maintenance instructions.

- Address translation instructions.

- Prediction restriction instructions.

- BRBE instructions.

- Instrumentation Trace Extension instructions.

- Guarded Control Stack instructions.

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gpc3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_rme_gpc3">FEAT_RME_GPC3</a> instructions.

> #### Note
>
> These are equivalent to operations in the AArch32 (`coproc` == `0b1111`) encoding space.

For more information, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-4-op0----0b01--cache-maintenance--TLB-maintenance--address-translation--prediction-restriction--BRBE--Trace-Extension--Guarded-Control-Stack--and-FEAT-RME-GPC3-instructions?lang=en#babejjje" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-4-op0----0b01--cache-maintenance--TLB-maintenance--address-translation--prediction-restriction--BRBE--Trace-Extension--Guarded-Control-Stack--and-FEAT-RME-GPC3-instructions?lang=en#babejjje">op0 == <code>0b01</code>, cache maintenance, TLB maintenance, address translation, prediction restriction, BRBE, Trace Extension, Guarded Control Stack instructions, and FEAT_RME_GPC3 instructions</a>.

<!-- -->

`0b10`  
These encodings provide moves to and from:

- Legacy AArch32 System registers for execution environments, to provide access to these registers from higher Exception levels that are using AArch64.

- Debug, PMU, System PMU, and trace registers.

> #### Note
>
> These are equivalent to the registers in the AArch32 (`coproc` == `0b1110`) encoding space.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D23-AArch64-System-Register-Encoding/-D23-2-Moves-to-and-from-debug-and-trace-System-registers?lang=en#babfdeij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D23-AArch64-System-Register-Encoding/-D23-2-Moves-to-and-from-debug-and-trace-System-registers?lang=en#babfdeij">Moves to and from debug and trace System registers</a>.

<!-- -->

`0b11`  
These encodings provide:

- Moves to and from Non-debug System registers. The accessed registers provide system control, and system status information.

  > #### Note
  >
  > The accessed registers are equivalent to the registers in the AArch32 (`coproc` == `0b1111`) encoding space.

- Access to Special-purpose registers.

For more information, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-5-op0----0b11--Moves-to-and-from-non-debug-System-registers-and-Special-purpose-registers?lang=en#cihdehgb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-5-op0----0b11--Moves-to-and-from-non-debug-System-registers-and-Special-purpose-registers?lang=en#cihdehgb">Instructions for accessing Special-purpose registers</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D23-AArch64-System-Register-Encoding/-D23-3-Moves-to-and-from-non-debug-System-registers--Special-purpose-registers/-D23-3-1-Instructions-for-accessing-non-debug-System-registers?lang=en#beijbefg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D23-AArch64-System-Register-Encoding/-D23-3-Moves-to-and-from-non-debug-System-registers--Special-purpose-registers/-D23-3-1-Instructions-for-accessing-non-debug-System-registers?lang=en#beijbefg">Instructions for accessing non-debug System registers</a>.

###### C5.1.2.1 <span class="small">UNDEFINED</span> behaviors

In the System register instruction encoding space, the following principles apply:

- All unallocated encodings are treated as <span class="small">UNDEFINED</span>.

- Encodings with `L` == 1 and `op0` == `0b0x` are <span class="small">UNDEFINED</span>, except for the following:

  - Encodings in the area reserved for <span class="small">IMPLEMENTATION DEFINED</span> use, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-4-op0----0b01--cache-maintenance--TLB-maintenance--address-translation--prediction-restriction--BRBE--Trace-Extension--Guarded-Control-Stack--and-FEAT-RME-GPC3-instructions?lang=en#babeiaih" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-4-op0----0b01--cache-maintenance--TLB-maintenance--address-translation--prediction-restriction--BRBE--Trace-Extension--Guarded-Control-Stack--and-FEAT-RME-GPC3-instructions?lang=en#babeiaih">Reserved encoding space for <span class="small">IMPLEMENTATION DEFINED</span> instructions</a>.

  - Encodings allocated to <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-173-HINTE?lang=en#isa_hinte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-173-HINTE?lang=en#isa_hinte"><code>HINTE</code></a> if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_hinte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_hinte">FEAT_HINTE</a> is implemented.

For registers and operations that are accessible from a particular Exception level, any attempt to access those registers from a lower Exception level is <span class="small">UNDEFINED</span>.

If a particular Exception level:

- Defines a register to be RO, then any attempt to write to that register, at that Exception level, is <span class="small">UNDEFINED</span>. This means that any access to that register with `L` == 0 is <span class="small">UNDEFINED</span>.

- Defines a register to be WO, then any attempt to read from that register, at that Exception level, is <span class="small">UNDEFINED</span>. This means that any access to that register with `L` == 1 is <span class="small">UNDEFINED</span>.

For <span class="small">IMPLEMENTATION DEFINED</span> encoding spaces, the treatment of the encodings is <span class="small">IMPLEMENTATION DEFINED</span>, but see the recommendation in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-1-Principles-of-the-System-instruction-class-encoding?lang=en#babbicci" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-1-Principles-of-the-System-instruction-class-encoding?lang=en#babbicci">Principles of the System instruction class encoding</a>.
