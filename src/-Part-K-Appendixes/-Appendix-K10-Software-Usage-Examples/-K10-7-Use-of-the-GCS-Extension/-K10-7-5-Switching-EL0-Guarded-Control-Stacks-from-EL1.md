##### ​K10.7.5 Switching EL0 Guarded Control
Stacks from EL1

##### K10.7.5 Switching EL0 Guarded Control Stacks from EL1

<div class="documents-inline-definition-list">

S <sub>VSNDV</sub>  
<div id="vsndv">

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-5-Switching-EL0-Guarded-Control-Stacks-from-EL1?lang=en#ex_babjgcbfh4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-5-Switching-EL0-Guarded-Control-Stacks-from-EL1?lang=en#ex_babjgcbfh4">Example K10-12</a> and <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-5-Switching-EL0-Guarded-Control-Stacks-from-EL1?lang=en#ex_babihcegb4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-5-Switching-EL0-Guarded-Control-Stacks-from-EL1?lang=en#ex_babihcegb4">Example K10-13</a> show code sequences for EL1 software switching the Guarded Control Stack of EL0 tasks. The EL1 software switches out Task 1 prior to confirming that Task 2 is ready for switching.

> <span class="documents-figcap"> Example K10-12 Switching out an EL0 stack prior to synchronizing incoming stack </span>
>
> <div>
>
> </div>
>
>     S.No.
>      Instruction
>            <Task 1 is executed at EL0 and an exception is taken to EL1>
>     1      ADR  x1, PCB1           ; Load the address of a memory structure that
>                                    ; Stores the context of Task 1
>     2      MRS  x0, GCSCRE0_EL1
>     3      STR  x0,[x1],#0x8       ; Save GCSCRE0_EL1 of Task 1
>     4      MRS  x0, GCSPR_EL0
>     5      STR  x0,[x1],#0x8       ; Save GCSPR_EL0 of Task 1
>     6      GCSB DSYNC              ; Synchronize GCS data of Task 1
>     7      MOV  x0,#0x1
>     8      STLR x0,[x1]            ; Save a flag to indicate that Task 1 is switched out
>     9      ADR  x2, PCB2           ; Load the address of a memory structure that
>                                    ; Stores the context of Task 2
>     10 loop: LDAR x0,[x2,#0x10]
>     11     CBZ  x0, loop           ; Wait till Task 2 is switched out by some other PE
>     12     GCSB DSYNC              ; Synchronize GCS data of Task 2
>     13     LDR  x0,[x2],#0x8
>     14     MSR  GCSCRE0_EL1,x0     ; Set GCSCRE0_EL1 of Task 2
>     15     LDR  x0,[x2],#0x8
>     16     MSR  GCSPR_EL0,x0       ; Set GCSPR_EL0 of Task 2
>     17     ISB
>            <An ERET will be executed to resume EL0 execution of Task 2>

> <span class="documents-figcap"> Example K10-13 Switching out an EL0 stack after synchronizing incoming stack </span>
>
> <div>
>
> </div>
>
>     S.No.
>      Instruction
>            <Task 1 is executed at EL0 and an exception is taken to EL1>
>     1      ADR  x2, PCB2           ; Load the address of a memory structure that
>                                    ; Stores the context of Task 2
>     2 loop: LDAR x0,[x2,#0x10]
>     3      CBZ  x0, loop           ; Wait till Task 2 is switched out by some other PE
>     4      GCSB DSYNC              ; Synchronize GCS data of Task 1 and Task 2
>     5      ADR  x1, PCB1           ; Load the address of a memory structure that
>                                    ; Stores the context of Task 1
>     6      MRS  x0, GCSCRE0_EL1
>     7      STR  x0,[x1],#0x8       ; Save GCSCRE0_EL1 of Task 1
>     8      MRS  x0, GCSPR_EL0
>     9      STR  x0,[x1],#0x8       ; Save GCSPR_EL0 of Task 1
>     10     MOV  x0,#0x1
>     11     STLR x0,[x1]            ; Save a flag to indicate that Task 1 is switched out
>     12     LDR  x0,[x2],#0x8
>     13     MSR  GCSCRE0_EL1,x0     ; Set GCSCRE0_EL1 of Task 2
>     14     LDR  x0,[x2],#0x8
>     15     MSR  GCSPR_EL0,x0       ; Set GCSPR_EL0 of Task 2
>     16     ISB
>            <An ERET will be executed to resume EL0 execution of Task 2>

</div>

</div>
