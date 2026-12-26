##### ​K10.5.1 Example usage of the SHUH
instruction in a thread barrier implementation

##### K10.5.1 Example usage of the SHUH instruction in a thread barrier implementation

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_cmh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_cmh">FEAT_CMH</a> provides a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-371-SHUH?lang=en#isa_shuh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-371-SHUH?lang=en#isa_shuh"><code>SHUH</code></a> instruction, that PE software can use to hint to the memory system that if the next instruction in program order generates an Explicit Memory Effect, then it is to a location that one or more other threads of execution are likely to subsequently update, and that there is a performance benefit to ensuring that subsequent updates by other threads of execution complete with minimal latency.

One example use of the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-371-SHUH?lang=en#isa_shuh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-371-SHUH?lang=en#isa_shuh"><code>SHUH</code></a> instruction is in thread barrier code. Thread barriers provide a synchronization point that ensures all threads of execution have reached that point before any participating threads continue execution. Thread barriers are common between parallel sections of code in various applications. A typical thread barrier implementation might include a counting variable to detect when all threads have reached the synchronization point. <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-5-Use-of-the-FEAT-CMH-SHUH-and-STCPH-hint-instructions/-K10-5-1-Example-usage-of-the-SHUH-instruction-in-a-thread-barrier-implementation?lang=en#ex_shuh_example" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-5-Use-of-the-FEAT-CMH-SHUH-and-STCPH-hint-instructions/-K10-5-1-Example-usage-of-the-SHUH-instruction-in-a-thread-barrier-implementation?lang=en#ex_shuh_example">Example K10-4</a> shows a code section that operates on this count value while detecting the last synchronizing thread.

> <span class="documents-figcap"> Example K10-4 Thread barrier implementation without SHUH </span>
>
> <div>
>
> </div>
>
>     MOV      w8, #-1           ; Set the increment value
>     LDADDAL  w8, w9, [x0]      ; Perform LDADD with ACQ_REL semantics
>         ; Each participating thread is likely to allocate the line UNIQUE to perform the
>         ; increment
>     ADD      w8, w8, w9        ; Local copy to reflect the updated value
>     CBZ      w8, <set FLAG>    ; Identify last thread based on return value

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-5-Use-of-the-FEAT-CMH-SHUH-and-STCPH-hint-instructions/-K10-5-1-Example-usage-of-the-SHUH-instruction-in-a-thread-barrier-implementation?lang=en#ex_shuh_in_thread_barrierexample" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-5-Use-of-the-FEAT-CMH-SHUH-and-STCPH-hint-instructions/-K10-5-1-Example-usage-of-the-SHUH-instruction-in-a-thread-barrier-implementation?lang=en#ex_shuh_in_thread_barrierexample">Example K10-5</a> shows how the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-371-SHUH?lang=en#isa_shuh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-371-SHUH?lang=en#isa_shuh"><code>SHUH</code></a> hint instruction might be used.

> <span class="documents-figcap"> Example K10-5 Thread barrier implementation with SHUH </span>
>
> <div>
>
> </div>
>
>     MOV      w8, #-1           ; Set the increment value
>     SHUH                       ; Hint to perform the operation far
>     LDADDAL  w8, w9, [x0]      ; Perform LDADD with ACQ_REL semantics
>         ; Increment performed in the memory system outside the PE for maximal throughput
>     ADD      w8, w8, w9        ; Local copy to reflect the updated value
>     CBZ      w8, <set FLAG>    ; Identify last thread based on return value

If multiple threads of execution reach this code concurrently, their overall update throughput will be enhanced if each update optimizes latency of subsequent updates. Note that after executing this code, each thread will not subsequently access the count location until the last thread updates a flag at a different location. Therefore, no subsequent access to the location by this thread of execution is expected.
