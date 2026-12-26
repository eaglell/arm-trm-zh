##### ​D23.3.2 Reserved encodings for
IMPLEMENTATION DEFINED registers

##### D23.3.2 Reserved encodings for <span class="small">IMPLEMENTATION DEFINED</span> registers

The System register encoding space with `op0` == `0b11` reserves the following encodings for <span class="small">IMPLEMENTATION DEFINED</span> registers:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898d9?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898d9" />

</div>

The value of `L` defines the access type and the use of `Rt` as follows:

0  
Write the value in `Rt` to the <span class="small">IMPLEMENTATION DEFINED</span> register.

1  
Read the value of the <span class="small">IMPLEMENTATION DEFINED</span> register to `Rt`.

For more information about these encodings, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-172-S3--op1---Cn---Cm---op2---IMPLEMENTATION-DEFINED-Registers?lang=en#reg_aarch64_s3_op1_cn_cm_op2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-172-S3--op1---Cn---Cm---op2---IMPLEMENTATION-DEFINED-Registers?lang=en#reg_aarch64_s3_op1_cn_cm_op2">S3_&lt;op1&gt;_&lt;Cn&gt;_&lt;Cm&gt;_&lt;op2&gt;, <span class="small">IMPLEMENTATION DEFINED</span> Registers</a>.

As that section describes, any <span class="small">IMPLEMENTATION DEFINED</span> registers are accessed in a similar way to architecturally-defined System registers, using `MRS`, `MRRS`, `MSR`, and `MSRR` instructions, see:

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-289-MRS?lang=en#isa_mrs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-289-MRS?lang=en#isa_mrs">MRS</a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-288-MRRS?lang=en#isa_mrrs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-288-MRRS?lang=en#isa_mrrs">MRRS</a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-290-MSR--immediate-?lang=en#isa_msr_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-290-MSR--immediate-?lang=en#isa_msr_imm">MSR (immediate)</a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-291-MSR--register-?lang=en#isa_msr_reg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-291-MSR--register-?lang=en#isa_msr_reg">MSR (register)</a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-292-MSRR?lang=en#isa_msrr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-292-MSRR?lang=en#isa_msrr">MSRR</a>.

Accesses to these registers that are not trapped are permitted to be <span class="small">UNDEFINED</span>. Arm recommends that <span class="small">IMPLEMENTATION DEFINED</span> registers that are not <span class="small">UNDEFINED</span> follow the principles in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-1-Principles-of-the-System-instruction-class-encoding?lang=en#babbicci" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-1-Principles-of-the-System-instruction-class-encoding?lang=en#babbicci">Principles of the System instruction class encoding</a>.

The Arm architecture guarantees not to define any register name prefixed with *IMP\_* as part of the standard Arm architecture.

> #### Note
>
> Arm strongly recommends that any register names created in the <span class="small">IMPLEMENTATION DEFINED</span> register spaces be prefixed with *IMP\_* and postfixed with *\_ELx*, where appropriate.
