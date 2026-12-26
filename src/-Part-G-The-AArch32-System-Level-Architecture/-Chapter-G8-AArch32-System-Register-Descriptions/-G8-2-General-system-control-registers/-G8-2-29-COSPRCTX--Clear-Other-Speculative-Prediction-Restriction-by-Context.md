##### ​G8.2.29
COSPRCTX, Clear Other Speculative Prediction Restriction by
Context

##### G8.2.29 COSPRCTX, Clear Other Speculative Prediction Restriction by Context

The COSPRCTX characteristics are:

Purpose  
Clear Other Speculative Prediction Restriction by Context applies to prediction resources not managed by other speculation restriction System instructions.

The actions of code in the target execution context or contexts appearing in program order before the instruction cannot exploitatively control any predictions occurring after the instruction is complete and synchronized.

This instruction applies to all speculative access except:

- Cache Prefetch predictions.
- Control Flow predictions.
- Data Value predictions.

This instruction is guaranteed to be complete following a DSB that covers both read and write behavior on the PE that executed the original restriction instruction, and a subsequent Context Synchronization event is required to ensure that the effect of the completion of the instructions is synchronized to the current execution.

> #### Note
>
> This instruction does not require the invalidation of Cache Allocation Resources so long as the behavior described for completion of this instruction is met by the implementation.
>
> On some implementations, the instruction is likely to take a significant number of cycles to execute. This instruction is expected to be used rarely, such as on the roll-over of an ASID or VMID, but should not be used on every context switch.

<!-- -->

Configuration  
This instruction is present only when FEAT_AA32 is implemented and FEAT_SPECRES2 is implemented. Otherwise, direct accesses to COSPRCTX are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
COSPRCTX is a 32-bit System instruction.

###### Field descriptions

<div id="aarch32_cosprctx_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad0a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad0a" />

</div>

<span id="field_aarch32_cosprctx_fieldset_0_reserved">Bits \[31:28\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_cosprctx_fieldset_0_gvmid">GVMID, bit \[27\]</span>  
Execution of this instruction applies to all VMIDs or a specified VMID.

| **GVMID** | **Meaning**                                                           |
|-----------|-----------------------------------------------------------------------|
| `'0'`     | Applies to specified VMID for an EL0 or EL1 target execution context. |
| `'1'`     | Applies to all VMIDs for an EL0 or EL1 target execution context.      |

For target execution contexts other than EL0 or EL1, this field is <span class="small">RES0</span>.

If the instruction is executed at EL0 or EL1, then this field has an Effective value of 0.

If EL2 is not implemented or not enabled for the target Security state, this field is <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_cosprctx_fieldset_0_ns">NS, bit \[26\]</span>  
Security State.

| **NS** | **Meaning**       |
|--------|-------------------|
| `'0'`  | Secure state.     |
| `'1'`  | Non-secure state. |

If the instruction is executed in Non-secure state, this field is treated as 1.

<!-- -->

<span id="field_aarch32_cosprctx_fieldset_0_el">EL, bits \[25:24\]</span>  
Exception Level. Indicates the Exception level of the target execution context.

| **EL** | **Meaning** | **Applies when**             |
|--------|-------------|------------------------------|
| `'00'` | EL0.        |                              |
| `'01'` | EL1         |                              |
| `'10'` | EL2         | When FEAT_EL2 is implemented |
| `'11'` | EL3         | When FEAT_EL3 is implemented |

If the instruction is executed at an Exception level lower than the specified level, or is specified to apply to a combination of Exception level and Security state that is not implemented, this instruction is treated as a NOP.

<!-- -->

<span id="field_aarch32_cosprctx_fieldset_0_vmid">VMID, bits \[23:16\]</span>  
Only applies when bit\[27\] is 0 and the target execution context is either:

- EL1.
- EL0 when EL2 is using AArch32 or the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is not {1, 1}.

Otherwise this field is <span class="small">RES0</span>.

When the instruction is executed at EL1, this field is treated as the current VMID.

When the instruction is executed at EL0, this field is treated as the current VMID if any of the following are true:

- EL2 is using AArch32.
- The Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is not {1, 1}.

When the instruction is executed at EL0 and the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this field is ignored.

If EL2 is not implemented or not enabled for the target Security state, this field is <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch32_COSPRCTX_fieldset_0_Reserved">Bits \[15:9\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_cosprctx_fieldset_0_gasid">GASID, bit \[8\]</span>  
Execution of this instruction applies to all ASIDs, or a specified ASID.

| **GASID** | **Meaning**                                                    |
|-----------|----------------------------------------------------------------|
| `'0'`     | Applies to specified ASID for an EL0 target execution context. |
| `'1'`     | Applies to all ASIDs for an EL0 target execution context.      |

For target execution contexts other than EL0, this field is <span class="small">RES0</span>.

If the instruction is executed at EL0, this field has an Effective value of 0.

<!-- -->

<span id="field_aarch32_cosprctx_fieldset_0_asid">ASID, bits \[7:0\]</span>  
Only applies to an EL0 target execution context and when bit\[8\] is 0.

Otherwise, this field is <span class="small">RES0</span>.

When the instruction is executed at EL0, this field is treated as the current ASID.

###### Executing COSPRCTX

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0111'` | `'0011'` | `'110'`  |

    if !(IsFeatureImplemented(FEAT_AA32) && IsFeatureImplemented(FEAT_SPECRES2)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && SCTLR_EL1().EnRCTX == '0' then
            AArch64_AArch32SystemAccessTraptoEL1orEL2(0x03);
        elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && SCTLR().EnRCTX == '0' then
            if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TGE == '1' then
                AArch64_AArch32SystemAccessTrap(EL2, 0x03);
            elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TGE == '1' then
                AArch32_TakeHypTrapException(0x00);
            else
                Undefined();
            end;
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectivelyAtEL0NotInHost() && HSTR_EL2().T7 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T7 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGITR_EL2().COSPRCTX == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EffectivelyAtEL0InHost() && SCTLR_EL2().EnRCTX == '0' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        else
            AArch32_RestrictPrediction(R(t), RestrictType_Other);
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T7 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T7 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            AArch32_RestrictPrediction(R(t), RestrictType_Other);
        end;
    elsif PSTATE.EL == EL2 then
        AArch32_RestrictPrediction(R(t), RestrictType_Other);
    elsif PSTATE.EL == EL3 then
        AArch32_RestrictPrediction(R(t), RestrictType_Other);
    end;
