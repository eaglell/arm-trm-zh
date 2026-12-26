##### ​K10.7.1 Recording the call stacks from the
current PE

##### K10.7.1 Recording the call stacks from the current PE

<div class="documents-inline-definition-list">

S <sub>NNHCN</sub>  
<div id="nnhcn">

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-1-Recording-the-call-stacks-from-the-current-PE?lang=en#ex_babhaifda7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-7-Use-of-the-GCS-Extension/-K10-7-1-Recording-the-call-stacks-from-the-current-PE?lang=en#ex_babhaifda7">Example K10-8</a> shows an code sequence whereby code running on a PE can inspect the contents of the current GCS, and the synchronization that is required as part of that process.

Instructions 1, 7 and 8 are part of the program being recorded. All other instructions are part of Call stack recording software.

> <span class="documents-figcap"> Example K10-8 </span>
>
> <div>
>
> </div>
>
>     S.No.
>      Instruction
>     1      BL                  ; Produces a store to an address 0x100.
>     2      MRS x0,GCSPR_EL0
>     3      GCSB DSYNC          ; The Memory effect from instruction 1 is Ordered-before
>                                ; the Memory effect from instruction 4 as both access the same Location.
>     4      LDR x1,[x0]         ; Load from the address 0x100.
>     5      STR x1,[x2]         ; Store the Call stack elsewhere.
>     6      GCSB DSYNC          ; The Memory effect from instruction 4 is Ordered-before
>                                ; the Memory effect from instruction 7 as both access the same Location.
>     7      RET                 ; Produces a load from the address 0x100.
>     8      BL                  ; Produces a store to the address 0x100.

</div>

</div>
