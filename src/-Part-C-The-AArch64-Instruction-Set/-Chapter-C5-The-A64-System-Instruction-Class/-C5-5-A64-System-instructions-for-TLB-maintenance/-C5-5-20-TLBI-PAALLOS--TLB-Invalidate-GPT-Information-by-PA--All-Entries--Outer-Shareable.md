##### ​C5.5.20
TLBI PAALLOS, TLB Invalidate GPT Information by PA, All Entries,
Outer Shareable

##### C5.5.20 TLBI PAALLOS, TLB Invalidate GPT Information by PA, All Entries, Outer Shareable

The TLBI PAALLOS characteristics are:

Purpose  
Invalidates cached copies of GPT entries from TLBs. Details:

- The invalidation applies to TLB entries containing GPT information that relates to a physical address.

- The invalidation applies to all TLB entries containing GPT information.

- The invalidation affects all TLBs in the Outer Shareable domain.

The full set of TLB maintenance instructions that invalidate cached GPT entries is: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-19-TLBI-PAALL--TLB-Invalidate-GPT-Information-by-PA--All-Entries--Local?lang=en#reg_aarch64_tlbi_paall" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-19-TLBI-PAALL--TLB-Invalidate-GPT-Information-by-PA--All-Entries--Local?lang=en#reg_aarch64_tlbi_paall">TLBI PAALL</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-20-TLBI-PAALLOS--TLB-Invalidate-GPT-Information-by-PA--All-Entries--Outer-Shareable?lang=en#reg_aarch64_tlbi_paallos" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-20-TLBI-PAALLOS--TLB-Invalidate-GPT-Information-by-PA--All-Entries--Outer-Shareable?lang=en#reg_aarch64_tlbi_paallos">TLBI PAALLOS</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-27-TLBI-RPALOS--TLB-Range-Invalidate-GPT-Information-by-PA--Last-level--Outer-Shareable?lang=en#reg_aarch64_tlbi_rpalos" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-27-TLBI-RPALOS--TLB-Range-Invalidate-GPT-Information-by-PA--Last-level--Outer-Shareable?lang=en#reg_aarch64_tlbi_rpalos">TLBI RPALOS</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-28-TLBI-RPAOS--TLB-Range-Invalidate-GPT-Information-by-PA--Outer-Shareable?lang=en#reg_aarch64_tlbi_rpaos" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-28-TLBI-RPAOS--TLB-Range-Invalidate-GPT-Information-by-PA--Outer-Shareable?lang=en#reg_aarch64_tlbi_rpaos">TLBI RPAOS</a>.

These instructions have the same ordering, observability, and completion behavior as all other TLBI instructions.

<!-- -->

Configuration  
This instruction is present only when FEAT_RME is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to TLBI PAALLOS are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TLBI PAALLOS is a 64-bit System instruction.

###### Field descriptions

This instruction has no applicable fields.

The value in the register specified by \<Xt\> is ignored.

###### Executing TLBI PAALLOS

The Rt field should be set to `'11111'`. If the Rt field is not set to `'11111'`, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction behaves as if the Rt field is set to `'11111'`.

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `TLBI PAALLOS{, <Xt>}`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'110'` | `'1000'` | `'0001'` | `'100'` |

    if !(IsFeatureImplemented(FEAT_RME) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        AArch64_TLBI_PAALL(Broadcast_OSH);
    end;
