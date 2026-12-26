##### ​H2.4.2 Executing instructions in Debug
state

##### H2.4.2 Executing instructions in Debug state

The instructions executed in Debug state must be either A64 instructions or T32 instructions, depending on the current Execution state.

Each instruction falls into one of the following groups:

- Debug state instructions. These are instructions that are changed in Debug state. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacdfibc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacdfibc">A64 instructions that are changed in Debug state</a> and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacfaeih" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacfaeih">T32 instructions that are changed in Debug state</a>.

- Instructions that are unchanged in Debug state. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacdhdji" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacdhdji">A64 instructions that are unchanged in Debug state</a> and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cachgbci" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cachgbci">T32 instructions that are unchanged in Debug state</a>. Where these sections describe the behavior of an instruction as unchanged in Debug state, or having the same behavior as in Non-debug state, and that instruction would generate an exception in Non-debug state, then the behavior of the exception is as described in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-7-Exceptions-in-Debug-state?lang=en#babifhhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-7-Exceptions-in-Debug-state?lang=en#babifhhd">Exceptions in Debug state</a>.

- Instructions that are <span class="small">UNPREDICTABLE</span> or <span class="small">CONSTRAINED UNPREDICTABLE</span> in Debug state. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#caceacac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#caceacac">A64 instructions that are <span class="small">CONSTRAINED UNPREDICTABLE</span> in Debug state</a> and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacijdbi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacijdbi">T32 instructions that are <span class="small">CONSTRAINED UNPREDICTABLE</span> in Debug state</a>.

All T32 instructions are treated as unconditional, regardless of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.IT. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-1-PSTATE-in-Debug-state?lang=en#babfhfdj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-1-PSTATE-in-Debug-state?lang=en#babfhfdj">PSTATE in Debug state</a>.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.SDD == 1, then exceptions from Non-secure, Secure, Realm state are never taken to Root state. If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is not implemented and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.SDD == 1, then an exception from Non-secure state is never taken to Secure state.

See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-4-Security-in-Debug-state?lang=en#babhghag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-4-Security-in-Debug-state?lang=en#babhghag">Security in Debug state</a>.

###### H2.4.2.1 Executing A64 instructions in Debug state

The following sections describe the behavior of the A64 instructions in Debug state:

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacdfibc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacdfibc">A64 instructions that are changed in Debug state</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacdhdji" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacdhdji">A64 instructions that are unchanged in Debug state</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#caceacac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#caceacac">A64 instructions that are <span class="small">CONSTRAINED UNPREDICTABLE</span> in Debug state</a>.

**H2.4.2.1.1 A64 instructions that are changed in Debug state**

The following instructions are defined in Debug state, but are <span class="small">UNDEFINED</span> in Non-debug state:

- `DCPS`.

  > #### Note
  >
  > `DCPS` can be <span class="small">UNDEFINED</span> in certain conditions in Debug state. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-6-Debug-state-operations--DCPS--DRPS--MRS--MSR?lang=en#dcps" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-6-Debug-state-operations--DCPS--DRPS--MRS--MSR?lang=en#dcps">DCPS&lt;n&gt;</a>.

- `DRPS`.

- `MRS` (<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-13-DLR-EL0--Debug-Link-Register?lang=en#reg_aarch64_dlr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-13-DLR-EL0--Debug-Link-Register?lang=en#reg_aarch64_dlr_el0">DLR_EL0</a>), `MRS` (<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-14-DSPSR-EL0--Debug-Saved-Program-Status-Register?lang=en#reg_aarch64_dspsr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-14-DSPSR-EL0--Debug-Saved-Program-Status-Register?lang=en#reg_aarch64_dspsr_el0">DSPSR_EL0</a>), `MSR` (<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-13-DLR-EL0--Debug-Link-Register?lang=en#reg_aarch64_dlr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-13-DLR-EL0--Debug-Link-Register?lang=en#reg_aarch64_dlr_el0">DLR_EL0</a>), `MSR` (<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-14-DSPSR-EL0--Debug-Saved-Program-Status-Register?lang=en#reg_aarch64_dspsr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-14-DSPSR-EL0--Debug-Saved-Program-Status-Register?lang=en#reg_aarch64_dspsr_el0">DSPSR_EL0</a>)

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> is implemented, then `MOVT` (table to scalar) and `MOVT` (scalar to table).

<!-- -->

The following instructions are defined in both Non-Debug and Debug states and have changed behavior in Debug state:

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve">FEAT_SVE</a> is implemented, then `CMPNE`(immediate) with byte element size.

  > #### Note
  >
  > In Debug state, `CMPNE`(immediate) with byte element size sets <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-13-DLR-EL0--Debug-Link-Register?lang=en#reg_aarch64_dlr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-13-DLR-EL0--Debug-Link-Register?lang=en#reg_aarch64_dlr_el0">DLR_EL0</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-14-DSPSR-EL0--Debug-Saved-Program-Status-Register?lang=en#reg_aarch64_dspsr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-14-DSPSR-EL0--Debug-Saved-Program-Status-Register?lang=en#reg_aarch64_dspsr_el0">DSPSR_EL0</a> to <span class="small">UNKNOWN</span> values. However, the instruction is unchanged with respect to the SVE vector and SVE predicate source and destination registers.

For more information, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-6-Debug-state-operations--DCPS--DRPS--MRS--MSR?lang=en#babigjhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-6-Debug-state-operations--DCPS--DRPS--MRS--MSR?lang=en#babigjhg">Debug state operations, DCPS, DRPS, MRS, MSR</a>.

**H2.4.2.1.2 A64 instructions that are unchanged in Debug state**

The following list shows the instructions that are unchanged in Debug state:

Any instruction that is UNDEFINED in Non-debug state  
This list of instructions excludes:

- Any instruction listed in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacdfibc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacdfibc">A64 instructions that are changed in Debug state</a>.

- Any instruction listed in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#caceacac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#caceacac">A64 instructions that are <span class="small">CONSTRAINED UNPREDICTABLE</span> in Debug state</a> that is <span class="small">UNDEFINED</span> because an enable or disable bit is not <span class="small">RES0</span> or <span class="small">RES1</span>

<!-- -->

Instructions that move System or Special-purpose registers to or from a general-purpose register  
This list of instructions:

- Includes the instructions to transfer a general-purpose register to or from the DTR, which can be executed at any Exception level.

- Excludes <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a> access instructions.

These instructions are:

- `MRS <special_reg>`, `MSR <special_reg>`.

  > #### Note
  >
  > This does not include NZCV, DAIF, DAIFSet, DAIFClr, SPSel, CurrentEL, PAN, UAO, DIT, TCO, and PM.

- `MRS` `<system_reg>`, `MSR <system_reg>`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sysreg128" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sysreg128">FEAT_SYSREG128</a> is implemented, then `MRRS` `<system_reg>`, `MSRR <system_reg>`.

<!-- -->

Floating-point moves between a SIMD&FP register and a general-purpose register  
These instructions are:

- `FMOV` (between a general-purpose register and a half-precision register).

- `FMOV` (between a general-purpose register and a single-precision register).

- `FMOV` (between a general-purpose register and a double-precision register).

- `FMOV` (between a general-purpose register and a SIMD element).

SIMD moves between a SIMD&FP register and a general-purpose register  
These instructions are:

- `INS` (from a general-purpose register to a SIMD element).

- `UMOV` (from a SIMD element to a general-purpose register).

<!-- -->

SVE instructions  
If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve">FEAT_SVE</a> is implemented, then these instructions are:

- `CPY` (immediate, zeroing) with byte element size and a shift amount of 0.

- `DUP`(scalar).

- `EXT`, destructive variant.

- `INSR`(scalar).

- `PMOV`(to predicate).

- `PMOV`(to vector).

- `PTRUE` with ALL constraint and byte element size.

- `RDFFR`(unpredicated).

- `RDVL`.

- `WRFFR`.

SME instructions  
If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a> is implemented, then these instructions are:

- `MOVA` (tile to vector, single), `MOVA` (vector to tile, single).

- `MRS SVCR`, `MSR SVCR`.

- `RDSVL`.

<!-- -->

Barriers  
These instructions are:

- `DMB`.

- `DSB`.

- `ISB`.

- `CSDB`.

- `SSBB`.

- `PSSBB`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_sb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_sb">FEAT_SB</a> is implemented, then `SB`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_spe">FEAT_SPE</a> is implemented, then `PSB`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe">FEAT_TRBE</a> is implemented, then `TSB`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_ras" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_ras">FEAT_RAS</a> is implemented, then `ESB`.

<!-- -->

Memory access instructions at various access sizes  
The following constraints apply:

- General purpose-registers only.

- One of the following addressing modes:

  - Unscaled (9-bit signed) immediate offset.

  - Immediate (9-bit signed) post-indexed.

  - Immediate (9-bit signed) pre-indexed.

  - Unprivileged (9-bit signed).

- Not literal.

- One of the following types:

  - (Single) register.

  - Exclusive.

  - Exclusive pair.

  - Acquire/Release.

  - Acquire/Release Exclusive.

  - Acquire/Release Exclusive pair.

- 32-bit and 64-bit target register variants.

These instructions are:

- `LDR`, `LDRB`, `LDRH`, `LDRSB`, `LDRSH`, `LDRSW` (immediate, not literal).

- `LDUR`, `LDURB`, `LDURH`, `LDURSB`, `LDURSH`, `LDURSW` (immediate).

- `LDTR`, `LDTRB`, `LDTRH`, `LDTRSB`, `LDTRSH`, `LDTRSW` (immediate).

- `LDAR`, `LDARB`, `LDARH`, `LDXR`, `LDXRB`, `LDXRH`, `LDAXR`, `LDAXRB`, `LDAXRH`.

- `LDXP`, `LDAXP`.

- `STR`, `STRB`, `STRH` (immediate).

- `STUR`, `STURB`, `STURH` (immediate).

- `STTR`,`STTRB`, `STTRH` (immediate).

- `STLR`, `STLRB`, `STLRH`, `STXR`, `STXRB`, `STXRH`, `STLXR`, `STLXRB`, `STLXRH`.

- `STXP`, `STLXP`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_lor" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_lor">FEAT_LOR</a> is implemented, then:

  - `LDLAR`, `LDLARB`, `LDLARH`.

  - `STLLR`, `STLLRB`, `STLLRH`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_lse" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_lse">FEAT_LSE</a> is implemented, then:

  - `CAS`, `CASB`, `CASH`, `CASP`.

  - `SWP`, `SWPB`, `SWPH`.

  - `LDADD`, `LDADDB`, `LDADDH`.

  - `LDCLR`, `LDCLRB`, `LDCLRH`.

  - `LDEOR`, `LDEORB`, `LDEORH`.

  - `LDSET`, `LDSETB`, `LDSETH`.

  - `LDSMAX`, `LDSMAXB`, `LDSMAXH`.

  - `LDSMIN`, `LDSMINB`, `LDSMINH`.

  - `LDUMAX`, `LDUMAXB`, `LDUMAXH`.

  - `LDUMIN`, `LDUMINB`, `LDUMINH`.

  - `STADD`, `STADDB`, `STADDH`.

  - `STCLR`, `STCLRB`, `STCLRH`.

  - `STEOR`, `STEORB`, `STEORH`.

  - `STSET`, `STSETB`, `STSETH`.

  - `STSMAX`, `STSMAXB`, `STSMAXH`.

  - `STSMIN`, `STSMINB`, `STSMINH`.

  - `STUMAX`, `STUMAXB`, `STUMAXH`.

  - `STUMIN`, `STUMINB`, `STUMINH`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lse128" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lse128">FEAT_LSE128</a> is implemented, then:

  - `LDCLRP`.

  - `LDSETP`.

  - `SWPP`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_lrcpc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_lrcpc">FEAT_LRCPC</a> is implemented, then `LDAPR, LDAPRB, LDAPRH`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lrcpc2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_lrcpc2">FEAT_LRCPC2</a> is implemented, then:

  - `LDAPURH, LDAPURSH, LDAPUR, LDAPURSW, LDAPURSB, LDAPURB`.

  - `STLUR, STLURH, STLURB`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_lrcpc3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_lrcpc3">FEAT_LRCPC3</a> is implemented, then:

  - `LDAP1`(SIMD&FP), `LDAPR, LDAPUR` (SIMD&FP), `LDAPUR`, `LDIAPP, STLR`.

  - `STL1`(SIMD&FP), `STILP`, `STLUR` (SIMD&FP).

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_ls64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_ls64">FEAT_LS64</a> is implemented, regardless of whether <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_ls64wb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_ls64wb">FEAT_LS64WB</a> is implemented, then:

  - `LD64B`.

  - `ST64B`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_ls64_v" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_ls64_v">FEAT_LS64_V</a> is implemented, then `ST64BV`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_ls64_accdata" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_ls64_accdata">FEAT_LS64_ACCDATA</a> is implemented, then `ST64BV0`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_lsui" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_lsui">FEAT_LSUI</a> is implemented:

  - `LDTXR`, `STTXR`.

  - `LDATXR`, `STLTXR`.

  - `CAST`, `CASAT`, `CASALT`, `CASLT`.

  - `CASPT`, `CASPAT`, `CASPALT`, `CASPLT`.

  - `SWPT`, `SWPTA`, `SWPTL`, `SWPTAL`.

  - `LDTADD`, `LDTADDA`, `LDTADDAL`, `LDTADDL`.

  - `LDTSET`, `LDTSETA`, `LDTSETAL`, `LDTSETL`.

  - `LDTCLR`, `LDTCLRA`, `LDTCLRAL`, `LDTCLRL`.

  - `STTADD`, `STTADDL`.

  - `STTSET`, `STTSETL`.

  - `STTCLR`, `STTCLRL`.

<!-- -->

Move immediate to general-purpose register  
These instructions are:

- `MOVZ`, `MOVN`, `MOVK` (immediate).

- `MOV` (between a general-purpose register and the stack pointer).

<!-- -->

System instructions, Send Event, NOP, Clear Exclusive, and Prediction  
In this context, the System instructions are the Cache maintenance instructions, TLB maintenance instructions, Address translation instructions, the prediction restriction instructions, and the check feature instruction.

These instructions are:

- `IC`.

- `DC`.

- `TLBI` and, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_d128" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_d128">FEAT_D128</a> is implemented, then `TLBIP`.

- `AT`.

- `SEV`, `SEVL`.

- `NOP`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_clrbhb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_clrbhb">FEAT_CLRBHB</a> is implemented, then `CLRBHB`.

- `CLREX`.

- `CFP`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_specres2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_specres2">FEAT_SPECRES2</a> is implemented, then `COSP`.

- `CPP`.

- `DVP`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_chk" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_chk">FEAT_CHK</a> is implemented, then `CHKFEAT`.

<!-- -->

Pointer authentication instructions  
These instructions are:

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_pauth" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_pauth">FEAT_PAuth</a> is implemented, then:

  - `AUTIA`, `AUTIAZ`, `AUTIZA`.

  - `AUTIB`, `AUTIBZ`, `AUTIZB`.

  - `AUTDA`, `AUTDZA`.

  - `AUTDB`, `AUTDZB`.

  - `PACIA`, `PACIAZ`, `PACIZA`.

  - `PACIB`, `PACIBZ`, `PACIZB`.

  - `PACDA`, `PACDZA`.

  - `PACDB`, `PACDZB`.

  - `PACGA`.

  - `XPACD`, `XPACI`, `XPACLRI`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr">FEAT_PAuth_LR</a> is not implemented or PSTATE.PACM is 0, then:

  - `AUTIASP`, `AUTIA1716`.

  - `AUTIBSP`, `AUTIB1716`.

  - `PACIASP`, `PACIA1716`.

  - `PACIBSP`, `PACIB1716`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr">FEAT_PAuth_LR</a> is implemented, then:

  - `PACIA171615` and `PACIB171615`.

  - `AUTIA171615` and `AUTIB171615`.

<!-- -->

Memory Tagging Extension instructions  
These instructions are:

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte">FEAT_MTE</a> is implemented, then:

  - `ADDG`.

  - `SUBG`.

  - `STG` (signed offset).

  - `STZG` (signed offset).

  - `ST2G` (signed offset).

  - `STZ2G (signed offset)`.

  - `STGP (signed offset)`.

  - `LDG`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2">FEAT_MTE2</a> is implemented, then:

  - `LDGM`.

  - `STGM`.

  - `STZGM`.

BRBE instructions  
These instructions are:

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_brbe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_brbe">FEAT_BRBE</a> is implemented, then:

  - `BRB IALL`.

  - `BRB INJ`.

GCS instructions  
These instructions are:

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs">FEAT_GCS</a> is implemented, then:

  - `GCSB`.

  - `GCSPUSHM, GCSPOPM`.

  - `GCSPUSHX, GCSPOPX`.

  - `GCSSS1, GCSSS2`.

  - `GCSSTR, GCSSTTR`.

**H2.4.2.1.3 A64 instructions that are <span class="small">CONSTRAINED UNPREDICTABLE</span> in Debug state**

This subsection describes all instructions that are not listed in either:

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacdfibc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacdfibc">A64 instructions that are changed in Debug state</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacdhdji" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacdhdji">A64 instructions that are unchanged in Debug state</a>.

These instructions are <span class="small">CONSTRAINED UNPREDICTABLE</span> in Debug state. In general, the permissible behaviors are:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as a `NOP`.

- If the instruction reads the PC or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>, it uses an <span class="small">UNKNOWN</span> value.

- If the instruction modifies the PC or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>, other than by advancing the PC to the sequentially next instruction, it sets <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-13-DLR-EL0--Debug-Link-Register?lang=en#reg_aarch64_dlr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-13-DLR-EL0--Debug-Link-Register?lang=en#reg_aarch64_dlr_el0">DLR_EL0</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-14-DSPSR-EL0--Debug-Saved-Program-Status-Register?lang=en#reg_aarch64_dspsr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-14-DSPSR-EL0--Debug-Saved-Program-Status-Register?lang=en#reg_aarch64_dspsr_el0">DSPSR_EL0</a> to <span class="small">UNKNOWN</span> values.

- If the instruction is similar to a Debug state instruction, it executes as that Debug state instruction.

- The instruction has the same behavior as in Non-debug state.

The following list shows the permissible behaviors for A64 instruction in Debug state. An instruction might appear multiple times in the list, in which case the choice of permissible behaviors is any of those listed. An example of this is `CCMP`.

Exception-generating instructions  
These instructions are:

- `SVC`.

- `HVC`.

- `SMC`.

- `BRK`.

- `HLT`.

These instructions behave in one of the following ways:

- They are <span class="small">UNDEFINED</span>.

- They execute as a `NOP`.

- `SVC` behaves as `DCPS1`.

- `HVC` behaves as `DCPS2`.

- `SMC` behaves as `DCPS3`.

- They generate the exception that the instruction would generate in Non-debug state. The exception is taken as described in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-7-Exceptions-in-Debug-state?lang=en#babifhhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-7-Exceptions-in-Debug-state?lang=en#babifhhd">Exceptions in Debug state</a>.

  > #### Note
  >
  > `SMC` does not generate a Secure Monitor Call exception if EDSCR.SDD is 1.

<!-- -->

Instructions that explicitly write to the PC (branches)  
These instructions are:

- `B`, `B.cond`, `BL`, `BLR`, `BR`, `CBZ`, `CBNZ`, `RET`, `TBZ`, `TBNZ`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_hbc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_hbc">FEAT_HBC</a> is implemented, then `BC.cond`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_pauth" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_pauth">FEAT_PAuth</a> is implemented, then `RETAA`, `RETAB`, `BRAA`, `BRAB`, `BLRAA`, `BLRAB`, `BLRAAZ`, `BLRABZ`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr">FEAT_PAuth_LR</a> is implemented, then `RETAASPPC`, `RETABSPPC`, `RETAASPPCR`, `RETABSPPCR`.

These instructions behave in one of the following ways:

- They are <span class="small">UNDEFINED</span>.

- They execute as a `NOP`.

- They execute as in Non-debug state without branching and set <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-14-DSPSR-EL0--Debug-Saved-Program-Status-Register?lang=en#reg_aarch64_dspsr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-14-DSPSR-EL0--Debug-Saved-Program-Status-Register?lang=en#reg_aarch64_dspsr_el0">DSPSR_EL0</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-13-DLR-EL0--Debug-Link-Register?lang=en#reg_aarch64_dlr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-13-DLR-EL0--Debug-Link-Register?lang=en#reg_aarch64_dlr_el0">DLR_EL0</a> to <span class="small">UNKNOWN</span> values.

<!-- -->

Exception return and related instructions  
These instructions are:

- `ERET`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_pauth" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_pauth">FEAT_PAuth</a> is implemented, then `ERETAA`, `ERETAB`.

These instructions behave in one of the following ways:

- They are <span class="small">UNDEFINED</span>.

- They execute as a `NOP`.

- They execute as in Non-debug state without branching, set <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-14-DSPSR-EL0--Debug-Saved-Program-Status-Register?lang=en#reg_aarch64_dspsr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-14-DSPSR-EL0--Debug-Saved-Program-Status-Register?lang=en#reg_aarch64_dspsr_el0">DSPSR_EL0</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-13-DLR-EL0--Debug-Link-Register?lang=en#reg_aarch64_dlr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-13-DLR-EL0--Debug-Link-Register?lang=en#reg_aarch64_dlr_el0">DLR_EL0</a> to <span class="small">UNKNOWN</span> values, and either:

  - Execute the `DRPS` operation instead of performing an exception return, using <span class="small">UNKNOWN</span> SPSR values.

  - Do not change the Exception level.

<!-- -->

Instructions that request entry to a low-power state  
These instructions are:

- `WFE`, `WFI`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_wfxt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_wfxt">FEAT_WFxT</a> is implemented, then `WFET`, `WFIT`.

These instructions behave in one of the following ways:

- They are <span class="small">UNDEFINED</span>.

- They execute as a `NOP`.

- They generate a synchronous exception if the corresponding instruction would be trapped in Non-debug state. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-8-Configurable-instruction-controls?lang=en#d1babhdfhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-8-Configurable-instruction-controls?lang=en#d1babhdfhd">Configurable instruction controls</a>.

- A `WFE` instruction clears the Event register if it is set.

> #### Note
>
> This means that these instructions must not suspend execution.

<!-- -->

Instructions that read the PC  
These instructions are:

- `LDR` (literal), `LDRSW` (literal).

- `ADR`, `ADRP`.

- `PRFM` (literal).

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr">FEAT_PAuth_LR</a> is implemented, then:

  - `AUTIASPPC` (immediate), `AUTIBSPPC` (immediate).

  - `PACIASPPC`, `PACIBSPPC`.

  - `PACNBIASPPC`, `PACNBIBSPPC`.

  - `RETAASPPC`, `RETABSPPC`.

These instructions behave in one of the following ways:

- They are <span class="small">UNDEFINED</span>.

- They execute as a `NOP`.

- They execute as in Non-debug state, using an <span class="small">UNKNOWN</span> value for the PC operand.

<!-- -->

Instructions that explicitly modify <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>, other than `DCPS` and `DRPS`  
These instructions are:

- `ADDS`, `SUBS`, `ADCS`, `SBCS`, `ANDS`, `BICS`, `CCMN`, `CCMP`.

- `FCMP`, `FCMPE`, `FCCMP`, `FCCMPE`.

- `MSR DAIFSet` (immediate), `MSR DAIFClr` (immediate), `MSR SPSel` (immediate).

- `MSR NZCV` (register), `MSR DAIF` (register), `MSR SPSel` (register).

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_pan" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_pan">FEAT_PAN</a> is implemented, then:

  - `MSR PAN` (immediate).

  - `MSR PAN` (register).

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_uao" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_uao">FEAT_UAO</a> is implemented, then:

  - `MSR UAO` (immediate).

  - `MSR UAO` (register).

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_flagm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_flagm">FEAT_FlagM</a> is implemented, then:

  - `CFINV`.

  - `RMIF`.

  - `SETF8`.

  - `SETF16`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_dit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_dit">FEAT_DIT</a> is implemented, then `MSR DIT`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_flagm2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_flagm2">FEAT_FlagM2</a> is implemented, then:

  - `AXFLAG`.

  - `XAFLAG`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte">FEAT_MTE</a> is implemented, then `MSR TCO`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_rng" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_rng">FEAT_RNG</a> is implemented, then:

  - `MRS RNDR`.

  - `MRS RNDRRS`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_nmi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_nmi">FEAT_NMI</a> is implemented, then:

  - `MSR ALLINT` (immediate).

  - `MSR ALLINT` (register).

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_ebep" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_ebep">FEAT_EBEP</a> is implemented, then:

  - `MSR PM` (immediate).

  - `MSR PM` (register).

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_mops" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_mops">FEAT_MOPS</a> is implemented, then:

  - `CPYFP`, `CPYFPN`, `CPYFPRN`, `CPYFPRT`, `CPYFPRTN`, `CPYFPRTRN`, `CPYFPRTWN`, `CPYFPT`, `CPYFPTN`, `CPYFPTRN`, `CPYFPTWN`, `CPYFPWN`, `CPYFPWT`, `CPYFPWTN`, `CPYFPWTRN`, `CPYFPWTWN`.

  - `CPYP`, `CPYPN`, `CPYPRN`, `CPYPRT`, `CPYPRTN`, `CPYPRTRN`, `CPYPRTWN`, `CPYPT`, `CPYPTN`, `CPYPTRN`, `CPYPTWN`, `CPYPWN`, `CPYPWT`, `CPYPWTN`, `CPYPWTRN`, `CPYPWTWN`.

  - `SETP`, `SETPN`, `SETPT`, `SETPTN`.

  - `SETGP`, `SETGPN`, `SETGPT`, `SETGPTN`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve">FEAT_SVE</a> is implemented, then:

  - `ANDS`, `BICS`, `EORS`, `NANDS`, `NORS`, `ORNS`, `ORRS`, `PTEST`.

  - `BRKAS`, `BRKBS`, `BRKNS`, `BRKPAS`, `BRKPBS`.

  - `CMPEQ`, `CMPGE`, `CMPGT`, `CMPHI`, `CMPHS`, `CMPLE`, `CMPLO`, `CMPLS`, `CMPLT`, `CMPNE` (except `CMPNE`(immediate) with byte element size).

  - `MATCH`, `NMATCH`.

  - `PFIRST`, `PNEXT`, `CTERMEQ`, `CTERMNE`.

  - `PTRUES`.

  - `RDFFRS`.

  - `WHILEGE`, `WHILEGT`, `WHILEHI`, `WHILEHS` (predicate).

  - `WHILELE`, `WHILELO`, `WHILELS`, `WHILELT` (predicate).

  - `WHILERW`, `WHILEWR`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> or <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sve2p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sve2p1">FEAT_SVE2p1</a> is implemented, then:

  - `WHILEGE`, `WHILEGT`, `WHILEHI`, `WHILEHS` (predicate pair).

  - `WHILELE`, `WHILELO`, `WHILELS`, `WHILELT` (predicate pair).

  - `WHILEGE`, `WHILEGT`, `WHILEHI`, `WHILEHS` (predicate as counter).

  - `WHILELE`, `WHILELO`, `WHILELS`, `WHILELT` (predicate as counter).

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr">FEAT_PAuth_LR</a> is implemented, then:

  - `PACM`.

These instructions behave in one of the following ways:

- They are <span class="small">UNDEFINED</span>.

- They execute as a `NOP`.

- They execute as in Non-debug state, setting <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-14-DSPSR-EL0--Debug-Saved-Program-Status-Register?lang=en#reg_aarch64_dspsr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-14-DSPSR-EL0--Debug-Saved-Program-Status-Register?lang=en#reg_aarch64_dspsr_el0">DSPSR_EL0</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-13-DLR-EL0--Debug-Link-Register?lang=en#reg_aarch64_dlr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-13-DLR-EL0--Debug-Link-Register?lang=en#reg_aarch64_dlr_el0">DLR_EL0</a>, and any PSTATE field written by the instruction to <span class="small">UNKNOWN</span> values.

<!-- -->

Instructions that read <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.{N, Z, C, V} or other <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a> fields  
These instructions are:

- `CSEL`, `CSINC`, `CSINV`, `CSNEG`, `CCMN`, `CCMP`, `FCSEL`, `FCCMP`, `FCCMPE`.

- `ADC`, `ADCS`, `SBC`, `SBCS`.

- `MRS NZCV`, `MRS DAIF`, `MRS SPSel`, `MRS CurrentEL`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_pan" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_pan">FEAT_PAN</a> is implemented, then `MRS PAN`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_uao" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_uao">FEAT_UAO</a> is implemented, then `MRS UAO`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_flagm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_flagm">FEAT_FlagM</a> is implemented, then `CFINV`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_flagm2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_flagm2">FEAT_FlagM2</a> is implemented, then `AXFLAG`, `XAFLAG`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_dit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_dit">FEAT_DIT</a> is implemented, then `MRS DIT`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte">FEAT_MTE</a> is implemented, then `MRS TCO`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_nmi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_nmi">FEAT_NMI</a> is implemented, then `MRS ALLINT`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_ebep" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_ebep">FEAT_EBEP</a> is implemented, then `MRS PM`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_mops" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_mops">FEAT_MOPS</a> is implemented, then:

  - `CPYFM`, `CPYFMN`, `CPYFMRN`, `CPYFMRT`, `CPYFMRTN`, `CPYFMRTRN`, `CPYFMRTWN`, `CPYFMT`, `CPYFMTN`, `CPYFMTRN`, `CPYFMTWN`, `CPYFMWN`, `CPYFMWT`, `CPYFMWTN`, `CPYFMWTRN`, `CPYFMWTWN`.

  - `CPYFE`, `CPYFEN`, `CPYFERN`, `CPYFERT`, `CPYFERTN`, `CPYFERTRN`, `CPYFERTWN`, `CPYFET`, `CPYFETN`, `CPYFETRN`, `CPYFETWN`, `CPYFEWN`, `CPYFEWT`, `CPYFEWTN`, `CPYFEWTRN`, `CPYFEWTWN`.

  - `CPYM`, `CPYMN`, `CPYMRN`, `CPYMRT`, `CPYMRTN`, `CPYMRTRN`, `CPYMRTWN`, `CPYMT`, `CPYMTN`, `CPYMTRN`, `CPYMTWN`, `CPYMWN`, `CPYMWT`, `CPYMWTN`, `CPYMWTRN`, `CPYMWTWN`.

  - `CPYE`, `CPYEN`, `CPYERN`, `CPYERT`, `CPYERTN`, `CPYERTRN`, `CPYERTWN`, `CPYET`, `CPYETN`, `CPYETRN`, `CPYETWN`, `CPYEWN`, `CPYEWT`, `CPYEWTN`, `CPYEWTRN`, `CPYEWTWN`.

  - `SETM`, `SETMN`, `SETMT`, `SETMTN`.

  - `SETE`, `SETEN`, `SETET`, `SETETN`.

  - `SETGM`, `SETGMN`, `SETGMT`, `SETGMTN`.

  - `SETGE`, `SETGEN`, `SETGET`, `SETGETN`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sve">FEAT_SVE</a> is implemented, then all SVE instructions that use a predicate.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_the">FEAT_THE</a> is implemented, then `RCW` and `RCWS`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr">FEAT_PAuth_LR</a> is implemented, then:

  - If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.PACM is 1, then `PACIASP`, `PACIBSP`, `PACIA1716`, `PACIB1716`, `AUTIASP`, `AUTIBSP`, `AUTIA1716`, `AUTIB1716`, `RETAA`, and `RETAB`.

These instructions behave in one of the following ways:

- They are <span class="small">UNDEFINED</span>.

- They execute as a `NOP`.

- They execute as in Non-debug state:

  - For the conditional operations and those that use Condition flags as an input, these instructions use <span class="small">UNKNOWN</span> values for the Condition flag.

  - For the `MRS` instruction, they return an <span class="small">UNKNOWN</span> value.

  - For the `RCW` and `RCWS` instructions, they return an <span class="small">UNKNOWN</span> value.

  - For the `PACIASP` and `PACIBSP` instructions when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.PACM is 1, they use an <span class="small">UNKNOWN</span> value for the PC operand.

<!-- -->

Hint instructions  
If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_dgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_dgh">FEAT_DGH</a> is implemented, then this instruction is:

- `DGH`.

This instruction behaves in one of the following ways:

- It executes as a `NOP`.

- It executes as in Non-debug state.

All other instructions  
These instructions behave in one of the following ways:

- They are <span class="small">UNDEFINED</span>.

- They execute as a `NOP`.

- They execute as in Non-debug state.

> #### Note
>
> This includes instructions defined as <span class="small">UNPREDICTABLE</span> or <span class="small">CONSTRAINED UNPREDICTABLE</span> in Non-debug state. These instructions are <span class="small">UNPREDICTABLE</span> or <span class="small">CONSTRAINED UNPREDICTABLE</span> in Debug state.

###### H2.4.2.2 Executing T32 instructions in Debug state

The following sections describe the behavior of the T32 instructions in Debug state:

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacfaeih" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacfaeih">T32 instructions that are changed in Debug state</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cachgbci" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cachgbci">T32 instructions that are unchanged in Debug state</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacijdbi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacijdbi">T32 instructions that are <span class="small">CONSTRAINED UNPREDICTABLE</span> in Debug state</a>.

**H2.4.2.2.1 T32 instructions that are changed in Debug state**

The following T32 instructions are defined in Debug state, but are <span class="small">UNDEFINED</span> in Non-debug state:

- `DCPS`.

  > #### Note
  >
  > `DCPS` can be <span class="small">UNDEFINED</span> in certain conditions in Debug state. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-6-Debug-state-operations--DCPS--DRPS--MRS--MSR?lang=en#dcps" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-6-Debug-state-operations--DCPS--DRPS--MRS--MSR?lang=en#dcps">DCPS&lt;n&gt;</a>.

- `MRC p15,3,<Rt>,c4,c5,0` (DSPSR).

- `MCR p15,3,<Rt>,c4,c5,0` (DSPSR).

- `MRC p15,3,<Rt>,c4,c5,1` (DLR).

- `MCR p15,3,<Rt>,c4,c5,1` (DLR).

In addition, `ERET` executes the DRPS operation in Debug state.

For more information, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-6-Debug-state-operations--DCPS--DRPS--MRS--MSR?lang=en#babigjhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-6-Debug-state-operations--DCPS--DRPS--MRS--MSR?lang=en#babigjhg">Debug state operations, DCPS, DRPS, MRS, MSR</a>.

**H2.4.2.2.2 T32 instructions that are unchanged in Debug state**

The following list shows the instructions that are unchanged in Debug state. Any T32 instruction that uses the PC or APSR.{N, Z, C, V} as the source or destination register is not included in the list. Moreover, the list includes only the 32-bit T32 encodings.

Any instruction that is UNDEFINED in Non-debug state  
The list of instructions:

- Excludes any instruction listed in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacfaeih" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacfaeih">T32 instructions that are changed in Debug state</a>.

- Excludes any instruction listed in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacijdbi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacijdbi">T32 instructions that are <span class="small">CONSTRAINED UNPREDICTABLE</span> in Debug state</a> that is <span class="small">UNDEFINED</span> because an enable or disable bit is not <span class="small">RES0</span> or <span class="small">RES1</span>.

Instructions that move System or Special-purpose registers to or from a general-purpose register  
The list of instructions:

- Includes the instructions to transfer a general-purpose register to or from the DTR, which can be executed at any Exception level.

- Excludes APSR and CPSR access instructions.

- Excludes instructions for accessing banked registers for the current mode.

These instructions are:

- `MRS <banked_reg>, MSR <banked_reg>`.

  > #### Note
  >
  > This does not apply to cases which are <span class="small">UNPREDICTABLE</span> or <span class="small">CONSTRAINED UNPREDICTABLE</span> in Non-debug state in the current mode.

- `MRC, MCR`.

  > #### Note
  >
  > This includes all allocated System registers in the (`coproc` == `0b111x`) encoding space other than an `MRC` move to APSR_nzcv.

- `MRS SPSR`, `MSR SPSR_fsxc` (register).

- `VMRS <vfp_system_reg>, VMSR <vfp_system_reg>`.

  > #### Note
  >
  > This includes all allocated Advanced SIMD and floating-point System registers, other than an a `VMRS` move to APSR_nzcv.

Floating-point moves between a SIMD&FP register and a general-purpose register  
These instructions are:

- `VMOV` (between a general-purpose register and a single-precision register).

- `VMOV` (between a general-purpose register and a doubleword floating-point register).

SIMD moves between a SIMD&FP register and a general-purpose register  
These instructions are:

- `VMOV` (between a general-purpose register and a scalar).

Barriers  
These instructions are:

- `CSDB`.

- `DMB`.

- `DSB`.

- `ISB`.

- `PSSBB`.

- `SSBB`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_ras" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_ras">FEAT_RAS</a> is implemented, then `ESB`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_sb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_sb">FEAT_SB</a> is implemented, then `SB`.

Memory access instructions at various access sizes  
The following constraints apply:

- General purpose-registers only.

- One of the following addressing modes:

  - Immediate (8-bit or 12-bit) offset.

  - Immediate (8-bit) post-indexed.

  - Immediate (8-bit) pre-indexed.

  - Unprivileged (8-bit).

- Not literal.

- One of the following types:

  - (Single) register.

  - Dual.

  - Exclusive.

  - Exclusive doubleword.

  - Acquire/Release.

  - Acquire/Release Exclusive.

  - Acquire/Release Exclusive doubleword.

These instructions are:

- `LDR.W, LDRB.W, LDRH.W, LDRD, LDRSB.W, LDRSH.W` (immediate, not literal).

- `LDRT, LDRBT, LDRHT, LDRSBT, LDRSHT`(immediate).

- `LDREX, LDREXB, LDREXH, LDA, LDAB, LDAH, LDAEX, LDAEXB, LDAEXH`.

- `LDREXD, LDAEXD`.

- `STR.W, STRB.W, STRH.W, STRD` (immediate).

- `STRT, STRBT, STRHT` ( immediate).

- `STREX, STREXB, STREXH, STL, STLB, STLH, STLEX, STLEXB, STLEXH`.

- `STREXD, STLEXD`.

Move to general-purpose register  
These instructions are:

- `MOVW`, `MOVT`(immediate).

System instructions, Send Event, `NOP`, and Clear Exclusive  
The System instructions are Cache maintenance instructions, TLB maintenance instructions, and Address translation instructions. These are encoded in the (`coproc` == `0b1111`) System register encoding space.

These instructions are:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-80-ICIALLU--Instruction-Cache-Invalidate-All-to-PoU?lang=en#reg_aarch32_iciallu" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-80-ICIALLU--Instruction-Cache-Invalidate-All-to-PoU?lang=en#reg_aarch32_iciallu">ICIALLU</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-81-ICIALLUIS--Instruction-Cache-Invalidate-All-to-PoU--Inner-Shareable?lang=en#reg_aarch32_icialluis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-81-ICIALLUIS--Instruction-Cache-Invalidate-All-to-PoU--Inner-Shareable?lang=en#reg_aarch32_icialluis">ICIALLUIS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-82-ICIMVAU--Instruction-Cache-line-Invalidate-by-VA-to-PoU?lang=en#reg_aarch32_icimvau" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-82-ICIMVAU--Instruction-Cache-line-Invalidate-by-VA-to-PoU?lang=en#reg_aarch32_icimvau">ICIMVAU</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-39-DCCIMVAC--Data-Cache-line-Clean-and-Invalidate-by-VA-to-PoC?lang=en#reg_aarch32_dccimvac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-39-DCCIMVAC--Data-Cache-line-Clean-and-Invalidate-by-VA-to-PoC?lang=en#reg_aarch32_dccimvac">DCCIMVAC</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-40-DCCISW--Data-Cache-line-Clean-and-Invalidate-by-Set-Way?lang=en#reg_aarch32_dccisw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-40-DCCISW--Data-Cache-line-Clean-and-Invalidate-by-Set-Way?lang=en#reg_aarch32_dccisw">DCCISW</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-41-DCCMVAC--Data-Cache-line-Clean-by-VA-to-PoC?lang=en#reg_aarch32_dccmvac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-41-DCCMVAC--Data-Cache-line-Clean-by-VA-to-PoC?lang=en#reg_aarch32_dccmvac">DCCMVAC</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-42-DCCMVAU--Data-Cache-line-Clean-by-VA-to-PoU?lang=en#reg_aarch32_dccmvau" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-42-DCCMVAU--Data-Cache-line-Clean-by-VA-to-PoU?lang=en#reg_aarch32_dccmvau">DCCMVAU</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-43-DCCSW--Data-Cache-line-Clean-by-Set-Way?lang=en#reg_aarch32_dccsw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-43-DCCSW--Data-Cache-line-Clean-by-Set-Way?lang=en#reg_aarch32_dccsw">DCCSW</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-44-DCIMVAC--Data-Cache-line-Invalidate-by-VA-to-PoC?lang=en#reg_aarch32_dcimvac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-44-DCIMVAC--Data-Cache-line-Invalidate-by-VA-to-PoC?lang=en#reg_aarch32_dcimvac">DCIMVAC</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-45-DCISW--Data-Cache-line-Invalidate-by-Set-Way?lang=en#reg_aarch32_dcisw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-45-DCISW--Data-Cache-line-Invalidate-by-Set-Way?lang=en#reg_aarch32_dcisw">DCISW</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-137-TLBIALL--TLB-Invalidate-All?lang=en#reg_aarch32_tlbiall" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-137-TLBIALL--TLB-Invalidate-All?lang=en#reg_aarch32_tlbiall">TLBIALL</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-138-TLBIALLH--TLB-Invalidate-All--Hyp-mode?lang=en#reg_aarch32_tlbiallh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-138-TLBIALLH--TLB-Invalidate-All--Hyp-mode?lang=en#reg_aarch32_tlbiallh">TLBIALLH</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-139-TLBIALLHIS--TLB-Invalidate-All--Hyp-mode--Inner-Shareable?lang=en#reg_aarch32_tlbiallhis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-139-TLBIALLHIS--TLB-Invalidate-All--Hyp-mode--Inner-Shareable?lang=en#reg_aarch32_tlbiallhis">TLBIALLHIS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-140-TLBIALLIS--TLB-Invalidate-All--Inner-Shareable?lang=en#reg_aarch32_tlbiallis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-140-TLBIALLIS--TLB-Invalidate-All--Inner-Shareable?lang=en#reg_aarch32_tlbiallis">TLBIALLIS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-141-TLBIALLNSNH--TLB-Invalidate-All--Non-Secure-Non-Hyp?lang=en#reg_aarch32_tlbiallnsnh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-141-TLBIALLNSNH--TLB-Invalidate-All--Non-Secure-Non-Hyp?lang=en#reg_aarch32_tlbiallnsnh">TLBIALLNSNH</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-142-TLBIALLNSNHIS--TLB-Invalidate-All--Non-Secure-Non-Hyp--Inner-Shareable?lang=en#reg_aarch32_tlbiallnsnhis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-142-TLBIALLNSNHIS--TLB-Invalidate-All--Non-Secure-Non-Hyp--Inner-Shareable?lang=en#reg_aarch32_tlbiallnsnhis">TLBIALLNSNHIS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-143-TLBIASID--TLB-Invalidate-by-ASID-match?lang=en#reg_aarch32_tlbiasid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-143-TLBIASID--TLB-Invalidate-by-ASID-match?lang=en#reg_aarch32_tlbiasid">TLBIASID</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-144-TLBIASIDIS--TLB-Invalidate-by-ASID-match--Inner-Shareable?lang=en#reg_aarch32_tlbiasidis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-144-TLBIASIDIS--TLB-Invalidate-by-ASID-match--Inner-Shareable?lang=en#reg_aarch32_tlbiasidis">TLBIASIDIS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-145-TLBIIPAS2--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2?lang=en#reg_aarch32_tlbiipas2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-145-TLBIIPAS2--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2?lang=en#reg_aarch32_tlbiipas2">TLBIIPAS2</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-146-TLBIIPAS2IS--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2--Inner-Shareable?lang=en#reg_aarch32_tlbiipas2is" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-146-TLBIIPAS2IS--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2--Inner-Shareable?lang=en#reg_aarch32_tlbiipas2is">TLBIIPAS2IS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-147-TLBIIPAS2L--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2--Last-level?lang=en#reg_aarch32_tlbiipas2l" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-147-TLBIIPAS2L--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2--Last-level?lang=en#reg_aarch32_tlbiipas2l">TLBIIPAS2L</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-148-TLBIIPAS2LIS--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbiipas2lis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-148-TLBIIPAS2LIS--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbiipas2lis">TLBIIPAS2LIS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-149-TLBIMVA--TLB-Invalidate-by-VA?lang=en#reg_aarch32_tlbimva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-149-TLBIMVA--TLB-Invalidate-by-VA?lang=en#reg_aarch32_tlbimva">TLBIMVA</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-150-TLBIMVAA--TLB-Invalidate-by-VA--All-ASID?lang=en#reg_aarch32_tlbimvaa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-150-TLBIMVAA--TLB-Invalidate-by-VA--All-ASID?lang=en#reg_aarch32_tlbimvaa">TLBIMVAA</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-151-TLBIMVAAIS--TLB-Invalidate-by-VA--All-ASID--Inner-Shareable?lang=en#reg_aarch32_tlbimvaais" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-151-TLBIMVAAIS--TLB-Invalidate-by-VA--All-ASID--Inner-Shareable?lang=en#reg_aarch32_tlbimvaais">TLBIMVAAIS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-152-TLBIMVAAL--TLB-Invalidate-by-VA--All-ASID--Last-level?lang=en#reg_aarch32_tlbimvaal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-152-TLBIMVAAL--TLB-Invalidate-by-VA--All-ASID--Last-level?lang=en#reg_aarch32_tlbimvaal">TLBIMVAAL</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-153-TLBIMVAALIS--TLB-Invalidate-by-VA--All-ASID--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbimvaalis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-153-TLBIMVAALIS--TLB-Invalidate-by-VA--All-ASID--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbimvaalis">TLBIMVAALIS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-154-TLBIMVAH--TLB-Invalidate-by-VA--Hyp-mode?lang=en#reg_aarch32_tlbimvah" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-154-TLBIMVAH--TLB-Invalidate-by-VA--Hyp-mode?lang=en#reg_aarch32_tlbimvah">TLBIMVAH</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-155-TLBIMVAHIS--TLB-Invalidate-by-VA--Hyp-mode--Inner-Shareable?lang=en#reg_aarch32_tlbimvahis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-155-TLBIMVAHIS--TLB-Invalidate-by-VA--Hyp-mode--Inner-Shareable?lang=en#reg_aarch32_tlbimvahis">TLBIMVAHIS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-156-TLBIMVAIS--TLB-Invalidate-by-VA--Inner-Shareable?lang=en#reg_aarch32_tlbimvais" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-156-TLBIMVAIS--TLB-Invalidate-by-VA--Inner-Shareable?lang=en#reg_aarch32_tlbimvais">TLBIMVAIS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-157-TLBIMVAL--TLB-Invalidate-by-VA--Last-level?lang=en#reg_aarch32_tlbimval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-157-TLBIMVAL--TLB-Invalidate-by-VA--Last-level?lang=en#reg_aarch32_tlbimval">TLBIMVAL</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-158-TLBIMVALH--TLB-Invalidate-by-VA--Last-level--Hyp-mode?lang=en#reg_aarch32_tlbimvalh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-158-TLBIMVALH--TLB-Invalidate-by-VA--Last-level--Hyp-mode?lang=en#reg_aarch32_tlbimvalh">TLBIMVALH</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-159-TLBIMVALHIS--TLB-Invalidate-by-VA--Last-level--Hyp-mode--Inner-Shareable?lang=en#reg_aarch32_tlbimvalhis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-159-TLBIMVALHIS--TLB-Invalidate-by-VA--Last-level--Hyp-mode--Inner-Shareable?lang=en#reg_aarch32_tlbimvalhis">TLBIMVALHIS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-160-TLBIMVALIS--TLB-Invalidate-by-VA--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbimvalis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-160-TLBIMVALIS--TLB-Invalidate-by-VA--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbimvalis">TLBIMVALIS</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-9-ATS12NSOPR--Address-Translate-Stages-1-and-2-Non-secure-Only-PL1-Read?lang=en#reg_aarch32_ats12nsopr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-9-ATS12NSOPR--Address-Translate-Stages-1-and-2-Non-secure-Only-PL1-Read?lang=en#reg_aarch32_ats12nsopr">ATS12NSOPR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-10-ATS12NSOPW--Address-Translate-Stages-1-and-2-Non-secure-Only-PL1-Write?lang=en#reg_aarch32_ats12nsopw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-10-ATS12NSOPW--Address-Translate-Stages-1-and-2-Non-secure-Only-PL1-Write?lang=en#reg_aarch32_ats12nsopw">ATS12NSOPW</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-11-ATS12NSOUR--Address-Translate-Stages-1-and-2-Non-secure-Only-Unprivileged-Read?lang=en#reg_aarch32_ats12nsour" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-11-ATS12NSOUR--Address-Translate-Stages-1-and-2-Non-secure-Only-Unprivileged-Read?lang=en#reg_aarch32_ats12nsour">ATS12NSOUR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-12-ATS12NSOUW--Address-Translate-Stages-1-and-2-Non-secure-Only-Unprivileged-Write?lang=en#reg_aarch32_ats12nsouw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-12-ATS12NSOUW--Address-Translate-Stages-1-and-2-Non-secure-Only-Unprivileged-Write?lang=en#reg_aarch32_ats12nsouw">ATS12NSOUW</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-13-ATS1CPR--Address-Translate-Stage-1-Current-state-PL1-Read?lang=en#reg_aarch32_ats1cpr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-13-ATS1CPR--Address-Translate-Stage-1-Current-state-PL1-Read?lang=en#reg_aarch32_ats1cpr">ATS1CPR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-15-ATS1CPW--Address-Translate-Stage-1-Current-state-PL1-Write?lang=en#reg_aarch32_ats1cpw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-15-ATS1CPW--Address-Translate-Stage-1-Current-state-PL1-Write?lang=en#reg_aarch32_ats1cpw">ATS1CPW</a>. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-17-ATS1CUR--Address-Translate-Stage-1-Current-state-Unprivileged-Read?lang=en#reg_aarch32_ats1cur" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-17-ATS1CUR--Address-Translate-Stage-1-Current-state-Unprivileged-Read?lang=en#reg_aarch32_ats1cur">ATS1CUR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-18-ATS1CUW--Address-Translate-Stage-1-Current-state-Unprivileged-Write?lang=en#reg_aarch32_ats1cuw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-18-ATS1CUW--Address-Translate-Stage-1-Current-state-Unprivileged-Write?lang=en#reg_aarch32_ats1cuw">ATS1CUW</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-19-ATS1HR--Address-Translate-Stage-1-Hyp-mode-Read?lang=en#reg_aarch32_ats1hr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-19-ATS1HR--Address-Translate-Stage-1-Hyp-mode-Read?lang=en#reg_aarch32_ats1hr">ATS1HR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-20-ATS1HW--Address-Translate-Stage-1-Hyp-mode-Write?lang=en#reg_aarch32_ats1hw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-20-ATS1HW--Address-Translate-Stage-1-Hyp-mode-Write?lang=en#reg_aarch32_ats1hw">ATS1HW</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-21-BPIALL--Branch-Predictor-Invalidate-All?lang=en#reg_aarch32_bpiall" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-21-BPIALL--Branch-Predictor-Invalidate-All?lang=en#reg_aarch32_bpiall">BPIALL</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-22-BPIALLIS--Branch-Predictor-Invalidate-All--Inner-Shareable?lang=en#reg_aarch32_bpiallis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-22-BPIALLIS--Branch-Predictor-Invalidate-All--Inner-Shareable?lang=en#reg_aarch32_bpiallis">BPIALLIS</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-23-BPIMVA--Branch-Predictor-Invalidate-by-VA?lang=en#reg_aarch32_bpimva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-23-BPIMVA--Branch-Predictor-Invalidate-by-VA?lang=en#reg_aarch32_bpimva">BPIMVA</a>.

- `SEV.W`, `SEVL.W`.

- `NOP.W`.

- `CLREX`.

**H2.4.2.2.3 T32 instructions that are <span class="small">CONSTRAINED UNPREDICTABLE</span> in Debug state**

This subsection describes all instruction not listed in either:

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacfaeih" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cacfaeih">T32 instructions that are changed in Debug state</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cachgbci" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-2-Executing-instructions-in-Debug-state?lang=en#cachgbci">T32 instructions that are unchanged in Debug state</a>.

These instructions are <span class="small">CONSTRAINED UNPREDICTABLE</span> in Debug state. In general, the permissible behaviors are:

- The instruction generates an Undefined Instruction exception.

- The instruction executes as a `NOP`.

- If the instruction reads the PC or <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>, it uses an <span class="small">UNKNOWN</span> value.

- If the instruction modifies the PC or <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>, other than by advancing the PC to the sequentially next instruction, it sets <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-29-DLR--Debug-Link-Register?lang=en#reg_aarch32_dlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-29-DLR--Debug-Link-Register?lang=en#reg_aarch32_dlr">DLR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-30-DSPSR--Debug-Saved-Program-Status-Register?lang=en#reg_aarch32_dspsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-30-DSPSR--Debug-Saved-Program-Status-Register?lang=en#reg_aarch32_dspsr">DSPSR</a>, and if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9">FEAT_Debugv8p9</a> is implemented, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-31-DSPSR2--Debug-Saved-Process-State-Register-2?lang=en#reg_aarch32_dspsr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-31-DSPSR2--Debug-Saved-Process-State-Register-2?lang=en#reg_aarch32_dspsr2">DSPSR2</a>, to <span class="small">UNKNOWN</span> values.

- If the instruction is similar to a Debug state instruction, it executes as that Debug state instruction.

- The instruction has the same behavior as in Non-debug state.

The following list shows the permissible behaviors for T32 instruction in Debug state. An instruction might appear multiple times in the list, in which case the choice of permissible behaviors is any of those listed.

Exception-generating instructions  
These instructions are:

- `SVC`.

- `HVC`.

- `SMC`.

- `UDF`.

- `BKPT`.

- `HLT`.

These instructions behave in one of the following ways:

- They are <span class="small">UNDEFINED</span>.

- They execute as a `NOP`.

- `SVC` behaves as `DCPS1`.

- `HVC` behaves as `DCPS2`.

- `SMC` behaves as `DCPS3`.

- They generate the exception the instruction would generate in Non-debug state. The exception is taken as described in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-7-Exceptions-in-Debug-state?lang=en#babifhhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-4-Behavior-in-Debug-state/-H2-4-7-Exceptions-in-Debug-state?lang=en#babifhhd">Exceptions in Debug state</a>.

  > #### Note
  >
  > `SMC` must not generate a Secure Monitor Call exception if EDSCR.SDD is 1.

Instructions that explicitly write to the PC (branches)  
These instructions are:

- `B, B` (conditional), `CBZ, CBNZ BL`.

- `BX, BLX` ( register or immediate).

- `BXJ, TBB, TBH`.

- `MOV pc` and related instructions.

- `LDR pc, LDM` (with a register list includes the PC), `POP` (with a register list that includes the PC).

These instructions behave in one of the following ways:

- They are <span class="small">UNDEFINED</span>.

- They execute as a `NOP`.

- They execute as in Non-debug state without branching and set <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babjjiaj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babjjiaj">DLR</a>, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babccghh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babccghh">DSPSR</a>, and if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9">FEAT_Debugv8p9</a> is implemented, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-31-DSPSR2--Debug-Saved-Process-State-Register-2?lang=en#reg_aarch32_dspsr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-31-DSPSR2--Debug-Saved-Process-State-Register-2?lang=en#reg_aarch32_dspsr2">DSPSR2</a>, to <span class="small">UNKNOWN</span> values.

Exception return and related instructions, other than ERET  
These instructions are:

- `SRS, RFE, SUBS pc, lr`, and related instructions.

These instructions behave in one of the following ways:

- They are <span class="small">UNDEFINED</span>.

- They execute as a `NOP`.

- They execute as in Non-debug state without branching, setting <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babjjiaj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babjjiaj">DLR</a>, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babccghh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babccghh">DSPSR</a>, and if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9">FEAT_Debugv8p9</a> is implemented, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-31-DSPSR2--Debug-Saved-Process-State-Register-2?lang=en#reg_aarch32_dspsr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-31-DSPSR2--Debug-Saved-Process-State-Register-2?lang=en#reg_aarch32_dspsr2">DSPSR2</a>, to <span class="small">UNKNOWN</span> values, and either:

  - Execute the DRPS operation instead of performing an exception return, using <span class="small">UNKNOWN</span> SPSR values.

  - Not changing Exception level or PE mode.

Instructions that request entry to a low-power state  
These instructions are:

- `WFE`, `WFI`, `WFET`, `WFIT`

These instructions behave in one of the following ways:

- They are <span class="small">UNDEFINED</span>.

- They execute as a `NOP`.

- They generate a synchronous exception if the corresponding instruction would be trapped in Non-debug state. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-22-Configurable-instruction-controls?lang=en#babhdfhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-22-Configurable-instruction-controls?lang=en#babhdfhd">Configurable instruction controls</a>.

- A `WFE` instruction is permitted to clear the Event register if it is set.

> #### Note
>
> This means that these instructions must not suspend execution.

Instructions that read the PC  
These instructions are:

- `LDR` (literal), `LDRB` (literal), `LDRH` (literal), `LDRSB` (literal), `LDRSH` (literal).

- `ADR`, `ADRL, ADRH`.

- `PLD` (literal), `PLI` (literal).

These instructions behave in one of the following ways:

- They are <span class="small">UNDEFINED</span>.

- They execute as a `NOP`.

- They execute as in Non-debug state using an <span class="small">UNKNOWN</span> value for the PC operand.

Instructions that explicitly modify <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>, other than `DCPS` and `ERET`  
These instructions are:

- `CMP, TST, TEQ, CMN`.

- `<opc>S`.

- `MRC p14,0,APSR_nzcv,c0,c1,0` (accessing DBGDSCRint).

- `CPS, SETEND, IT`.

- `MSR CPSR` (immediate), `MSR CPSR` (register), `MSR APSR` (immediate), `MSR APSR` (register).

- `VMRS APSR_nzcv, FPSCR`.

- `QADD, QDADD, QSUB, QDSUB`.

- `SMLABB`, `SMLABT`, `SMLATB`, `SMLATT`, `SMLAD`, `SMLAWB`, `SMLAWT`, `SMLSD`, `SMUAD`.

- `SSAT, SSAT16, USAT, USAT16`.

- `SADD`, `SADD8`, `SADD16`, `SASX`, `SSAX`, `SSUB`, `SSUB8`, `SSUB16`.

- `UADD`, `UADD8`, `UADD16`, `UASX`, `USAX`, `USUB`, `USUB8`, `USUB16`.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_pan" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_pan">FEAT_PAN</a> is implemented, then `SETPAN`.

These instructions behave in one of the following ways:

- They are <span class="small">UNDEFINED</span>.

- They execute as a `NOP`.

- They execute as in Non-debug state, setting <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babjjiaj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babjjiaj">DLR</a>, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babccghh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babccghh">DSPSR</a>, and if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9">FEAT_Debugv8p9</a> is implemented, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-31-DSPSR2--Debug-Saved-Process-State-Register-2?lang=en#reg_aarch32_dspsr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-31-DSPSR2--Debug-Saved-Process-State-Register-2?lang=en#reg_aarch32_dspsr2">DSPSR2</a>, and any PSTATE field written by the instruction to <span class="small">UNKNOWN</span> values.

Instructions that read <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.{N, Z, C, V} or other <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a> fields  
These instructions are:

- `SEL`, `VSEL`.

- `ADC`, `SBC`, all instructions with an `RRX` shift.

- `MRS CPSR`.

These instructions behave in one of the following ways:

- They are <span class="small">UNDEFINED</span>.

- They execute as a `NOP`.

- They execute as in Non-debug state:

  - For the conditional operations and those using the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.C flag as an input, these instructions use an <span class="small">UNKNOWN</span> value for the Condition flag.

  - For the `MRS` instruction, they return an <span class="small">UNKNOWN</span> value.

All other instructions  
These instructions behave in one of the following ways:

- They are <span class="small">UNDEFINED</span>.

- They execute as a `NOP`.

- They have the same behavior as in Non-debug state.

> #### Note
>
> This includes instructions defined as <span class="small">UNPREDICTABLE</span> or <span class="small">CONSTRAINED UNPREDICTABLE</span> in Non-debug state. These instructions are <span class="small">CONSTRAINED UNPREDICTABLE</span> in Debug state. This includes some T32 instructions that specify R15 as a destination or source register.
>
> <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> Behaviors</a> describes the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior for these instructions. In Debug state these <span class="small">CONSTRAINED UNPREDICTABLE</span> choices are further restricted:
>
> - Instructions that specify R15 as a destination register:
>
>   - Are not permitted to branch, because the architecture does not define a branch operation in Debug state.
>   - Might set <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-29-DLR--Debug-Link-Register?lang=en#reg_aarch32_dlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-29-DLR--Debug-Link-Register?lang=en#reg_aarch32_dlr">DLR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-30-DSPSR--Debug-Saved-Program-Status-Register?lang=en#reg_aarch32_dspsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-30-DSPSR--Debug-Saved-Program-Status-Register?lang=en#reg_aarch32_dspsr">DSPSR</a>, and if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_debugv8p9">FEAT_Debugv8p9</a> is implemented, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-31-DSPSR2--Debug-Saved-Process-State-Register-2?lang=en#reg_aarch32_dspsr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-31-DSPSR2--Debug-Saved-Process-State-Register-2?lang=en#reg_aarch32_dspsr2">DSPSR2</a>, to <span class="small">UNKNOWN</span> values.
>   - Might have any of the other permitted behaviors.
>
>   <!-- -->
>
>   <!-- -->
>
> - Instructions that specify R15 as a source operand:
>
>   - Cannot use PC + offset, because there is no architecturally-defined PC in Debug state.
>
>   - Might have any of the other permitted behaviors, including using an <span class="small">UNKNOWN</span> value.
