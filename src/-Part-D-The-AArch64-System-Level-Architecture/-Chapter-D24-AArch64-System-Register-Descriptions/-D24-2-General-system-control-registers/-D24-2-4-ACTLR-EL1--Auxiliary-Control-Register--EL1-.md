##### ​D24.2.4
ACTLR_EL1, Auxiliary Control Register (EL1)

##### D24.2.4 ACTLR_EL1, Auxiliary Control Register (EL1)

The ACTLR_EL1 characteristics are:

Purpose  
Provides <span class="small">IMPLEMENTATION DEFINED</span> configuration and control options for execution at EL1 and EL0.

> #### Note
>
> Arm recommends the contents of this register have no effect on the PE when the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, and instead the configuration and control fields are provided by the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-5-ACTLR-EL2--Auxiliary-Control-Register--EL2-?lang=en#reg_aarch64_actlr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-5-ACTLR-EL2--Auxiliary-Control-Register--EL2-?lang=en#reg_aarch64_actlr_el2">ACTLR_EL2</a> register. This avoids the need for software to manage the contents of these register when switching between a Guest OS and a Host OS.

<!-- -->

Configuration  
AArch64 System register ACTLR_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-1-ACTLR--Auxiliary-Control-Register?lang=en#reg_aarch32_actlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-1-ACTLR--Auxiliary-Control-Register?lang=en#reg_aarch32_actlr">ACTLR[31:0]</a>.

AArch64 System register ACTLR_EL1 bits \[63:32\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-2-ACTLR2--Auxiliary-Control-Register-2?lang=en#reg_aarch32_actlr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-2-ACTLR2--Auxiliary-Control-Register-2?lang=en#reg_aarch32_actlr2">ACTLR2[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ACTLR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ACTLR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_actlr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f1d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f1d" />

</div>

<span id="field_aarch64_actlr_el1_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[63:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing ACTLR_EL1

If the <span class="small">IMPLEMENTATION DEFINED</span> ACTLR_EL12 accessor is implemented, the following behaviors are also implemented:

- MRS/MSR to ACTLR_EL1 from EL2 when the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1 accesses <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-5-ACTLR-EL2--Auxiliary-Control-Register--EL2-?lang=en#reg_aarch64_actlr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-5-ACTLR-EL2--Auxiliary-Control-Register--EL2-?lang=en#reg_aarch64_actlr_el2">ACTLR_EL2</a>.
- MRS/MSR to ACTLR_EL1 from EL1 when the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{NV2, NV1, NV} is {1,0,1} accesses ACTLR_EL1 directly and is not transformed to a memory access.
- MRS/MSR to ACTLRALIAS_EL1 behaves in the same way as ACTLR_EL1.

If FEAT_SRMASK is implemented, MSR to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-4-ACTLR-EL1--Auxiliary-Control-Register--EL1-?lang=en#reg_aarch64_actlr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-4-ACTLR-EL1--Auxiliary-Control-Register--EL1-?lang=en#reg_aarch64_actlr_el1">ACTLR_EL1</a> at EL1 are masked by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-2-ACTLRMASK-EL1--Auxiliary-Control-Masking-Register--EL1-?lang=en#reg_aarch64_actlrmask_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-2-ACTLRMASK-EL1--Auxiliary-Control-Masking-Register--EL1-?lang=en#reg_aarch64_actlrmask_el1">ACTLRMASK_EL1</a>.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ACTLR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0001'` | `'0000'` | `'001'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TACR == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && (!HaveEL(EL3) || SCR_EL3().FGTEn2 == '1') && HFGRTR2_EL2().ACTLR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'1x1'} && (!ImpDefBool("IMPLEMENTED_ACTLR_ELx accessor behavior") || EffectiveHCR_EL2_NVx() == '111') then
            X{64}(t) = NVMem(0x118);
        else
            X{64}(t) = DirectReadACTLR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if ImpDefBool("IMPLEMENTED_ACTLR_ELx accessor behavior") && ELIsInHost(EL2) then
            X{64}(t) = DirectReadACTLR_EL2();
        else
            X{64}(t) = DirectReadACTLR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadACTLR_EL1();
    end;

###### `MSR ACTLR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0001'` | `'0000'` | `'001'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TACR == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && (!HaveEL(EL3) || SCR_EL3().FGTEn2 == '1') && HFGWTR2_EL2().ACTLR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'1x1'} && (!ImpDefBool("IMPLEMENTED_ACTLR_ELx accessor behavior") || EffectiveHCR_EL2_NVx() == '111') then
            NVMem(0x118) = X{64}(t);
        else
            DirectWriteACTLR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if ImpDefBool("IMPLEMENTED_ACTLR_ELx accessor behavior") && ELIsInHost(EL2) then
            DirectWriteACTLR_EL2(X{64}(t));
        else
            DirectWriteACTLR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteACTLR_EL1(X{64}(t));
    end;

###### `When an implementation implements ACTLR_ELx accessor behavior and FEAT_VHE is implemented MRS <Xt>, ACTLR_EL12`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'0001'` | `'0000'` | `'001'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif !(ImpDefBool("IMPLEMENTED_ACTLR_ELx accessor behavior") && IsFeatureImplemented(FEAT_VHE)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '101' then
            X{64}(t) = NVMem(0x118);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            X{64}(t) = DirectReadACTLR_EL1();
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            X{64}(t) = DirectReadACTLR_EL1();
        else
            Undefined();
        end;
    end;

###### `When an implementation implements ACTLR_ELx accessor behavior and FEAT_VHE is implemented MSR ACTLR_EL12, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'0001'` | `'0000'` | `'001'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif !(ImpDefBool("IMPLEMENTED_ACTLR_ELx accessor behavior") && IsFeatureImplemented(FEAT_VHE)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '101' then
            NVMem(0x118) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            DirectWriteACTLR_EL1(X{64}(t));
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            DirectWriteACTLR_EL1(X{64}(t));
        else
            Undefined();
        end;
    end;

###### `When FEAT_SRMASK is implemented MRS <Xt>, ACTLRALIAS_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0001'` | `'0100'` | `'101'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TACR == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HFGRTR2_EL2().nACTLRALIAS_EL1 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'1x1'} && (!ImpDefBool("IMPLEMENTED_ACTLR_ELx accessor behavior") || EffectiveHCR_EL2_NVx() == '111') then
            X{64}(t) = NVMem(0x118);
        else
            X{64}(t) = DirectReadACTLR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if ImpDefBool("IMPLEMENTED_ACTLR_ELx accessor behavior") && ELIsInHost(EL2) then
            X{64}(t) = DirectReadACTLR_EL2();
        else
            X{64}(t) = DirectReadACTLR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadACTLR_EL1();
    end;

###### `When FEAT_SRMASK is implemented MSR ACTLRALIAS_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0001'` | `'0100'` | `'101'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TACR == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HFGWTR2_EL2().nACTLRALIAS_EL1 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'1x1'} && (!ImpDefBool("IMPLEMENTED_ACTLR_ELx accessor behavior") || EffectiveHCR_EL2_NVx() == '111') then
            NVMem(0x118) = X{64}(t);
        else
            DirectWriteACTLR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if ImpDefBool("IMPLEMENTED_ACTLR_ELx accessor behavior") && ELIsInHost(EL2) then
            DirectWriteACTLR_EL2(X{64}(t));
        else
            DirectWriteACTLR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteACTLR_EL1(X{64}(t));
    end;
