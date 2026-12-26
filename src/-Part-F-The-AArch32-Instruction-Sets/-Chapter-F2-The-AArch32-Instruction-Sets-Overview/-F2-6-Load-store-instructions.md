#### ​F2.6 Load/store instructions

#### F2.6 Load/store instructions

<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-6-Load-store-instructions?lang=en#tbl_babdfaeg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-6-Load-store-instructions?lang=en#tbl_babdfaeg">Table F2-12</a> summarizes the general-purpose register load/store instructions in the T32 and A32 instruction sets. Some of these instructions can also operate on the PC. See also:

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-7-Load-store-multiple-instructions?lang=en#chdbgfhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-7-Load-store-multiple-instructions?lang=en#chdbgfhi">Load/store multiple instructions</a>.

- <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-10-Synchronization-and-semaphores?lang=en#cegdaeag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-10-Synchronization-and-semaphores?lang=en#cegdaeag">Synchronization and semaphores</a>, for more information about the Load-Exclusive and Store-Exclusive instructions.

- <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-3-Definition-of-the-memory-model/-E2-3-5-Memory-barriers?lang=en#aa32chdbdidf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-3-Definition-of-the-memory-model/-E2-3-5-Memory-barriers?lang=en#aa32chdbdidf">Load-Acquire, Store-Release</a>, for more information about the Load-Acquire/Store-Release and Load-Acquire Exclusive/Store-Release Exclusive instructions.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-11-Advanced-SIMD-and-floating-point-load-store-instructions?lang=en#babijbbi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-11-Advanced-SIMD-and-floating-point-load-store-instructions?lang=en#babijbbi">Advanced SIMD and floating-point load/store instructions</a>.

Load/store instructions have several options for addressing memory. For more information, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-6-Load-store-instructions/-F2-6-6-Addressing-modes?lang=en#babdfjdh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-6-Load-store-instructions/-F2-6-6-Addressing-modes?lang=en#babdfjdh">Addressing modes</a>.

<div>

|                          | Load    | Store  | Unprivileged |         | Exclusive |          | Load- Acquire | Store- Release | Exclusive     |                |
|--------------------------|---------|--------|--------------|---------|-----------|----------|---------------|----------------|---------------|----------------|
| Data type                |         |        | Load         | Store   | Load      | Store    |               |                | Load- Acquire | Store- Release |
| 32-bit word              | `LDR`   | `STR`  | `LDRT`       | `STRT`  | `LDREX`   | `STREX`  | `LDA`         | `STL`          | `LDAEX`       | `STLEX`        |
| 16-bit halfword          | \-      | `STRH` | \-           | `STRHT` | \-        | `STREXH` | `LDAH`        | `STLH`         | `LDAEXH`      | `STLEXH`       |
| 16-bit unsigned halfword | `LDRH`  | \-     | `LDRHT`      | `-`     | `LDREXH`  | \-       | \-            | \-             | \-            | \-             |
| 16-bit signed halfword   | `LDRSH` | \-     | `LDRSHT`     | \-      | \-        | \-       | \-            | \-             | \-            | \-             |
| 8-bit byte               | \-      | `STRB` | \-           | `STRBT` | \-        | `STREXB` | `LDAB`        | `STLB`         | `LDAEXB`      | `STLEXB`       |
| 8-bit unsigned byte      | `LDRB`  | `-`    | `LDRBT`      | \-      | `LDREXB`  | \-       | \-            | \-             | \-            | \-             |
| 8-bit signed byte        | `LDRSB` | \-     | `LDRSBT`     | \-      | \-        | \-       | \-            | \-             | \-            | \-             |
| Two 32-bit words         | `LDRD`  | `STRD` | \-           | \-      | \-        | \-       | \-            | \-             | \-            | \-             |
| 64-bit doubleword        | \-      | \-     | \-           | \-      | `LDREXD`  | `STREXD` | \-            | \-             | `LDAEXD`      | `STLEXD`       |

Table F2-12 Load/store instructions

</div>
