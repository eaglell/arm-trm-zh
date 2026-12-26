##### ​K10.4.2 Example data sharing use of the
STSHH and PRFM IR instructions

##### K10.4.2 Example data sharing use of the STSHH and PRFM IR instructions

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-4-Use-of-the-FEAT-PCDPHINT-STSHH-and-PRFM-IR-hint-instructions/-K10-4-2-Example-data-sharing-use-of-the-STSHH-and-PRFM-IR-instructions?lang=en#ex_data_sharing_between_threads_example" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-4-Use-of-the-FEAT-PCDPHINT-STSHH-and-PRFM-IR-hint-instructions/-K10-4-2-Example-data-sharing-use-of-the-STSHH-and-PRFM-IR-instructions?lang=en#ex_data_sharing_between_threads_example">Example K10-2</a> shows a common pattern for data sharing between two threads:

> <span class="documents-figcap"> Example K10-2 Example of data sharing between two threads </span>
>
> <div>
>
> </div>
>
>     P0:             P1:
>     STR <payload>   SEVL
>     STLR <flag>     LOOP:
>                     WFE
>                     LDAXR <flag>
>                     CMP <flag>, <expected value>    ; Test to see if flag has been updated.
>                     B.NE LOOP                       ; Branch back to WFE and wait if flag not updated.
>                     LDR <payload>
>                     CLREX

With <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-429-STSHH?lang=en#isa_stshh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-429-STSHH?lang=en#isa_stshh"><code>STSHH</code></a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-317-PRFM--immediate-?lang=en#isa_prfm_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-317-PRFM--immediate-?lang=en#isa_prfm_imm"><code>PRFM IR</code> (immediate)</a>, the following can be used instead:

> <span class="documents-figcap"> Example K10-3 Example usage of STSHH and PRFM IR in data sharing between threads </span>
>
> <div>
>
> </div>
>
>     P0:             P1:
>     STSHH STRM      SEVL
>     STR <payload>   LOOP:
>     STSHH STRM      WFE
>     STLR <flag>     LDAXR <flag>
>                     CMP <flag>, <expected value>    ; test to see if flag has been updated.
>                     B.EQ READY                      ; branch over the PRFM if the flag has been set.
>                     PRFM IR <payload>
>                     B.NE LOOP                       ; branch back to WFE and wait if flag not updated.
>                     READY:
>                     LDR <payload>
>                     CLREX

In <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-4-Use-of-the-FEAT-PCDPHINT-STSHH-and-PRFM-IR-hint-instructions/-K10-4-2-Example-data-sharing-use-of-the-STSHH-and-PRFM-IR-instructions?lang=en#ex_stshh_and_prfm_irimmediate_in_data_sharing_example_2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-4-Use-of-the-FEAT-PCDPHINT-STSHH-and-PRFM-IR-hint-instructions/-K10-4-2-Example-data-sharing-use-of-the-STSHH-and-PRFM-IR-instructions?lang=en#ex_stshh_and_prfm_irimmediate_in_data_sharing_example_2">Example K10-3</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-429-STSHH?lang=en#isa_stshh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-429-STSHH?lang=en#isa_stshh"><code>STSHH</code></a> uses the STRM policy because the producing thread does not read from the locations, and there must be a consumption by another thread before the producing thread updates the locations again.
