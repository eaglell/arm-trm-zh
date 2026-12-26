##### ​C5.5.27
TLBI RPALOS, TLB Range Invalidate GPT Information by PA, Last
level, Outer Shareable

##### C5.5.27 TLBI RPALOS, TLB Range Invalidate GPT Information by PA, Last level, Outer Shareable

The TLBI RPALOS characteristics are:

Purpose  
Invalidates cached copies of GPT entries from TLBs. Details:

- The invalidation applies to TLB entries containing GPT information that relates to a physical address.

- The invalidation affects all TLBs in the Outer Shareable domain.

- Invalidates TLB entries containing GPT information from the final level of the GPT walk that relates to the supplied physical address.

- Invalidations are range-based, invalidating TLB entries starting from the address in BaseADDR, within the range as specified by SIZE.

The full set of TLB maintenance instructions that invalidate cached GPT entries is: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-19-TLBI-PAALL--TLB-Invalidate-GPT-Information-by-PA--All-Entries--Local?lang=en#reg_aarch64_tlbi_paall" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-19-TLBI-PAALL--TLB-Invalidate-GPT-Information-by-PA--All-Entries--Local?lang=en#reg_aarch64_tlbi_paall">TLBI PAALL</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-20-TLBI-PAALLOS--TLB-Invalidate-GPT-Information-by-PA--All-Entries--Outer-Shareable?lang=en#reg_aarch64_tlbi_paallos" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-20-TLBI-PAALLOS--TLB-Invalidate-GPT-Information-by-PA--All-Entries--Outer-Shareable?lang=en#reg_aarch64_tlbi_paallos">TLBI PAALLOS</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-27-TLBI-RPALOS--TLB-Range-Invalidate-GPT-Information-by-PA--Last-level--Outer-Shareable?lang=en#reg_aarch64_tlbi_rpalos" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-27-TLBI-RPALOS--TLB-Range-Invalidate-GPT-Information-by-PA--Last-level--Outer-Shareable?lang=en#reg_aarch64_tlbi_rpalos">TLBI RPALOS</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-28-TLBI-RPAOS--TLB-Range-Invalidate-GPT-Information-by-PA--Outer-Shareable?lang=en#reg_aarch64_tlbi_rpaos" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-5-A64-System-instructions-for-TLB-maintenance/-C5-5-28-TLBI-RPAOS--TLB-Range-Invalidate-GPT-Information-by-PA--Outer-Shareable?lang=en#reg_aarch64_tlbi_rpaos">TLBI RPAOS</a>.

These instructions have the same ordering, observability, and completion behavior as all other TLBI instructions.

<!-- -->

Configuration  
This instruction is present only when FEAT_RME is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to TLBI RPALOS are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TLBI RPALOS is a 64-bit System instruction.

###### Field descriptions

<div id="aarch64_tlbi_rpalos_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f22?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f22" />

</div>

<span id="field_aarch64_tlbi_rpalos_fieldset_0_reserved">Bits \[63:49\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_tlbi_rpalos_fieldset_0_size">SIZE, bits \[48:44\]</span>  
Size of the range for invalidation.

If SIZE is a reserved value, no TLB entries are required to be invalidated.

| **SIZE**  | **Meaning** |
|-----------|-------------|
| `'00000'` | 4KB.        |
| `'00001'` | 16KB.       |
| `'00010'` | 64KB.       |
| `'00011'` | 2MB.        |
| `'00100'` | 32MB.       |
| `'00101'` | 512MB.      |
| `'00110'` | 1GB.        |
| `'00111'` | 16GB.       |
| `'01000'` | 64GB.       |
| `'01001'` | 512GB.      |

All other values are reserved.

If SIZE gives a range smaller than the configured physical granule size in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.PGS, then the Effective value of SIZE is taken to be the size configured by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.PGS.

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.PGS is configured to a reserved value, no TLB entries are required to be invalidated.

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.PGS is configured to different values at the broadcasting PE and receiving PE, no TLB entries are required to be invalidated at the receiving PE.

<!-- -->

<span id="fieldset_aarch64_tlbi_rpalos_fieldset_0_address55_52">Address\[55:52\], bits \[43:40\]</span>  
<span id="field_aarch64_tlbi_rpalos_fieldset_0_address55_52_address55_52">When FEAT_D128 is implemented:</span>  
Extension to Address. For more information, see Address.

<span id="field_aarch64_tlbi_rpalos_fieldset_0_address55_52_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_tlbi_rpalos_fieldset_0_address">Address, bits \[39:0\]</span>  
The starting address for the range of the maintenance instruction.

This field is decoded with reference to the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a>.PGS to give BaseADDR as follows:

| GPCCR_EL3.PGS | BaseADDR                       |
|---------------|--------------------------------|
| `'00'` (4KB)  | BaseADDR\[51:12\] = Xt\[39:0\] |
| `'10'` (16KB) | BaseADDR\[51:14\] = Xt\[39:2\] |
| `'01'` (64KB) | BaseADDR\[51:16\] = Xt\[39:4\] |

Other bits of BaseADDR are treated as zero, to give the Effective value of BaseADDR.

If the Effective value of BaseADDR is not aligned to the size of the Effective value of SIZE, no TLB entries are required to be invalidated.

If the Effective value of BaseADDR targets an address above the implemented PA range that <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.PARange indicates, no TLB entries are required to be invalidated.

If ID_AA64MMFR0_EL1.PARange is `'0111'`, Address\[55:52\] form the upper part of the BaseADDR value. Otherwise, Address\[55:52\] are <span class="small">RES0</span>.

###### Executing TLBI RPALOS

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `TLBI RPALOS{, <Xt>}`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'110'` | `'1000'` | `'0100'` | `'111'` |

    if !(IsFeatureImplemented(FEAT_RME) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        AArch64_TLBI_RPA(TLBILevel_Last, X{64}(t), Broadcast_OSH);
    end;
