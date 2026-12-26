##### ​C5.6.2
COSP RCTX, Clear Other Speculative Prediction Restriction by
Context

##### C5.6.2 COSP RCTX, Clear Other Speculative Prediction Restriction by Context

The COSP RCTX characteristics are:

Purpose  
Clear Other Speculative Prediction Restriction by Context applies to all prediction resources not managed by other speculation restriction System instructions.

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
>
> This instruction applies to speculative accesses resulting from address predictions.

<!-- -->

Configuration  
This instruction is present only when FEAT_SPECRES2 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to COSP RCTX are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
COSP RCTX is a 64-bit System instruction.

###### Field descriptions

<div id="aarch64_cosp_rctx_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed8984a?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed8984a" />

</div>

<span id="field_aarch64_cosp_rctx_fieldset_0_reserved">Bits \[63:49\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_cosp_rctx_fieldset_0_gvmid">GVMID, bit \[48\]</span>  
Execution of this instruction applies to all VMIDs or a specified VMID.

| **GVMID** | **Meaning**                                                           |
|-----------|-----------------------------------------------------------------------|
| `'0'`     | Applies to specified VMID for an EL0 or EL1 target execution context. |
| `'1'`     | Applies to all VMIDs for an EL0 or EL1 target execution context.      |

For target execution contexts other than EL0 and EL1, this field is <span class="small">RES0</span>.

If the instruction is executed at EL0 or EL1, this field has an Effective value of 0.

If EL2 is not implemented or not enabled for the target Security state, this field is <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_cosp_rctx_fieldset_0_vmid">VMID, bits \[47:32\]</span>  
Only applies when bit\[48\] is 0 and the target execution context is either:

- EL1.
- EL0 when the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is not {1, 1}.

Otherwise this field is <span class="small">RES0</span>.

When the instruction is executed at EL1, this field is treated as the current VMID.

When the instruction is executed at EL0 and the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is not {1, 1}, this field is treated as the current VMID.

When the instruction is executed at EL0 and the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this field is ignored.

If EL2 is not implemented or not enabled for the target Security state, this field is <span class="small">RES0</span>.

If the implementation supports 16 bits of VMID, then the upper 8 bits of the VMID must be written to 0 by software when the context being affected only uses 8 bits.

<!-- -->

<span id="field_AArch64_COSP_RCTX_fieldset_0_Reserved">Bits \[31:28\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_cosp_rctx_fieldset_0_nse">NSE, bit \[27\]</span>  
<span id="field_aarch64_cosp_rctx_fieldset_0_nse_nse">When FEAT_RME is implemented:</span>  
Together with the NS field, selects the Security state.

For a description of the values derived by evaluating NS and NSE together, see COSP_RCTX.NS.

<span id="field_aarch64_cosp_rctx_fieldset_0_nse_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_cosp_rctx_fieldset_0_ns">NS, bit \[26\]</span>  
<span id="field_aarch64_cosp_rctx_fieldset_0_ns_ns">When FEAT_RME is implemented:</span>  
Together with the NSE field, selects the Security state.

| NSE   | NS    | Meaning                                                    |
|-------|-------|------------------------------------------------------------|
| `'0'` | `'0'` | If FEAT_Secure is implemented, Secure. Otherwise reserved. |
| `'0'` | `'1'` | Non-secure.                                                |
| `'1'` | `'0'` | Root.                                                      |
| `'1'` | `'1'` | Realm.                                                     |

Some Effective values are determined by the current Security state:

- When executed in Secure state, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of NSE is 0.
- When executed in Non-secure state, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of {NSE, NS} is {0, 1}.
- When executed in Realm state, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of {NSE, NS} is {1, 1}.

This instruction is treated as a NOP when executed at EL3 and either:

- COSP_RCTX.{NSE, NS} selects a reserved value.
- COSP_RCTX.{NSE, NS} == {1, 0} and COSP_RCTX.EL has a value other than `'11'`.

<span id="field_AArch64_COSP_RCTX_fieldset_0_NS_NS">Otherwise:</span>  
Security State.

| **NS** | **Meaning**       |
|--------|-------------------|
| `'0'`  | Secure state.     |
| `'1'`  | Non-secure state. |

When executed in Non-secure state, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of NS is 1.

<!-- -->

<span id="field_aarch64_cosp_rctx_fieldset_0_el">EL, bits \[25:24\]</span>  
Exception Level. Indicates the Exception level of the target execution context.

| **EL** | **Meaning** | **Applies when**             |
|--------|-------------|------------------------------|
| `'00'` | EL0.        |                              |
| `'01'` | EL1         |                              |
| `'10'` | EL2         | When FEAT_EL2 is implemented |
| `'11'` | EL3         | When FEAT_EL3 is implemented |

If the instruction is executed at an Exception level lower than the specified level, or is specified to apply to a combination of Exception level and Security state that is not implemented, this instruction is treated as a NOP.

<!-- -->

Bits \[23:17\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_cosp_rctx_fieldset_0_gasid">GASID, bit \[16\]</span>  
Execution of this instruction applies to all ASIDs, or a specified ASID.

| **GASID** | **Meaning**                                                    |
|-----------|----------------------------------------------------------------|
| `'0'`     | Applies to specified ASID for an EL0 target execution context. |
| `'1'`     | Applies to all ASIDs for an EL0 target execution context.      |

For target execution contexts other than EL0, this field is <span class="small">RES0</span>.

If the instruction is executed at EL0, this field has an Effective value of 0.

<!-- -->

<span id="field_aarch64_cosp_rctx_fieldset_0_asid">ASID, bits \[15:0\]</span>  
Only applies to an EL0 target execution context and when bit\[16\] is 0.

Otherwise, this field is <span class="small">RES0</span>.

When the instruction is executed at EL0, this field is treated as the current ASID.

If the implementation supports 16 bits of ASID, then the upper 8 bits of the ASID must be written to 0 by software when the context being affected only uses 8 bits.

###### Executing COSP RCTX

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `COSP RCTX, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'011'` | `'0111'` | `'0011'` | `'110'` |

    if !(IsFeatureImplemented(FEAT_SPECRES2) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif EffectivelyAtEL0NotInHost() then
        if SCTLR_EL1().EnRCTX == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGITR_EL2().COSPRCTX == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            AArch64_RestrictPrediction(X{64}(t), RestrictType_Other);
        end;
    elsif EffectivelyAtEL0InHost() then
        if SCTLR_EL2().EnRCTX == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            AArch64_RestrictPrediction(X{64}(t), RestrictType_Other);
        end;
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGITR_EL2().COSPRCTX == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            AArch64_RestrictPrediction(X{64}(t), RestrictType_Other);
        end;
    elsif PSTATE.EL == EL2 then
        AArch64_RestrictPrediction(X{64}(t), RestrictType_Other);
    elsif PSTATE.EL == EL3 then
        AArch64_RestrictPrediction(X{64}(t), RestrictType_Other);
    end;
