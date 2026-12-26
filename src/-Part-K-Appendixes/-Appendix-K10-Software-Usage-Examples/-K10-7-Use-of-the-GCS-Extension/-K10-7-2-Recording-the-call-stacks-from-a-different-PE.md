##### ​K10.7.2 Recording the call stacks from a
different PE

##### K10.7.2 Recording the call stacks from a different PE

<div class="documents-inline-definition-list">

S <sub>MLWCC</sub>  
<div id="mlwcc">

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-2-Recording-the-call-stacks-from-a-different-PE?lang=en#ex_babfgieff6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-2-Recording-the-call-stacks-from-a-different-PE?lang=en#ex_babfgieff6">Example K10-9</a> shows an code sequence of code running on PE1 where the call stack is being recorded by the GCS, and PE2 is consuming the call stack from the GCS.

Instructions 1, 9 and 10 from PE1 are part of the program being recorded. All other instructions are part of Call stack recording software.

x1 is a pointer to a shared variable whose initial value is 0.

> <span class="documents-figcap"> Example K10-9 </span>
>
> <div>
>
> </div>
>
> PE1:
>
>     S.No.
>      Instruction
>     1      BL              ; Produces a store to an address 0x100
>     2      GCSB DSYNC      ; Instructions which observe the Memory effect from instruction 4
>                            ; also observe the Memory effect from instruction 1
>     3      MOV x0,#1
>     4      STLR x0,[x1]    ; Set flag to 1
>       loop1:
>     5      LDAR x0,[x1]
>     6      SUB x0,x0,#0x1
>     7      CBZ loop1
>     8      GCSB DSYNC      ; Instructions with Memory effects that are Ordered-before
>                            ; Memory effects from instruction 5 are also Ordered-before
>                            ; Memory effects from instruction 10.
>     9      RET             ; Produces a load from the address 0x100
>     10     BL              ; Produces a store to the address 0x100
>
> PE2:
>
>     S.No.
>      Instruction
>       loop2:
>     1      LDAR x0,[x1]
>     2      CBZ loop2
>     3      LDR             ; Load from the address 0x100
>     4      STR             ; Store the Call stack elsewhere
>     5      MOV x0,#2
>     6      STLR x0,[x1]    ; Set flag to 2

</div>

</div>
