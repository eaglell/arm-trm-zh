##### ​D24.2.189
SMCR_EL1, SME Control Register (EL1)

##### D24.2.189 SMCR_EL1, SME Control Register (EL1)

The SMCR_EL1 characteristics are:

Purpose  
This register controls aspects of Streaming SVE that are visible at Exception levels EL1 and EL0.

<!-- -->

Configuration  
This register is present only when FEAT_SME is implemented. Otherwise, direct accesses to SMCR_EL1 are <span class="small">UNDEFINED</span>.

This register has no effect if the PE is not in Streaming SVE mode.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this register has no effect on execution at EL0.

<!-- -->

Attributes  
SMCR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_smcr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5fb?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5fb" />

</div>

<span id="field_aarch64_smcr_el1_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_smcr_el1_fieldset_0_fa64">FA64, bit \[31\]</span>  
<span id="field_aarch64_smcr_el1_fieldset_0_fa64_fa64">When FEAT_SME_FA64 is implemented:</span>  
Controls whether execution of an A64 instruction at EL1 is considered legal when executed in Streaming SVE mode.

When the Effective value of HCR_EL2.{E2H, TGE} is not {1, 1}, controls whether execution of an A64 instruction at EL0 is considered legal when executed in Streaming SVE mode.

| **FA64** | **Meaning**                                                                                                                                                                                                                     |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | This control does not cause any instruction to be treated as legal when executed in Streaming SVE mode.                                                                                                                         |
| `'1'`    | This control causes all implemented A64 instructions to be treated as legal when executed in Streaming SVE mode at EL1 and EL0, if they are treated as legal at more privileged Exception levels in the current Security state. |

Arm recommends that portable SME software should not rely on this optional feature, and that operating systems should provide a means to test for compliance with this recommendation.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_smcr_el1_fieldset_0_fa64_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_smcr_el1_fieldset_0_ezt0">EZT0, bit \[30\]</span>  
<span id="field_aarch64_smcr_el1_fieldset_0_ezt0_ezt0">When FEAT_SME2 is implemented:</span>  
Traps execution at EL1 and EL0 of the LDR, LUTI2, LUTI4, MOVT, STR, and ZERO instructions that access the ZT0 register to EL1, or to EL2 when EL2 is implemented and enabled in the current Security state and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1.

The exception is reported using <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-44-ESR-EL1--Exception-Syndrome-Register--EL1-?lang=en#reg_aarch64_esr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-44-ESR-EL1--Exception-Syndrome-Register--EL1-?lang=en#reg_aarch64_esr_el1">ESR_EL1</a>.EC or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-45-ESR-EL2--Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_esr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-45-ESR-EL2--Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_esr_el2">ESR_EL2</a>.EC value `0x1D`, with an ISS code of `0x0000004`, at a lower priority than a trap due to PSTATE.SM or PSTATE.ZA.

| **EZT0** | **Meaning**                                                                       |
|----------|-----------------------------------------------------------------------------------|
| `'0'`    | This control causes execution of these instructions at EL1 and EL0 to be trapped. |
| `'1'`    | This control does not cause execution of any instruction to be trapped.           |

Changes to this field only affect whether instructions that access ZT0 are trapped. They do not affect the contents of ZT0, which remain valid so long as PSTATE.ZA is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_smcr_el1_fieldset_0_ezt0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch64_SMCR_EL1_fieldset_0_Reserved">Bits \[29:4\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_smcr_el1_fieldset_0_len">LEN, bits \[3:0\]</span>  
Requests an Effective Streaming SVE vector length (SVL) at EL1 of (LEN+1)\*128 bits. This field also defines the Effective Streaming SVE vector length at EL0 when EL2 is not implemented, or EL2 is not enabled in the current Security state, or the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is not {1, 1}.

The Streaming SVE vector length can be any power of two from 128 bits to 2048 bits inclusive. An implementation can support any subset of the architecturally permitted lengths.

When the PE is in Streaming SVE mode, the Effective SVE vector length (VL) is equal to SVL.

When FEAT_SVE is implemented, and the PE is not in Streaming SVE mode, VL is equal to the Effective Non-streaming SVE vector length. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-234-ZCR-EL1--SVE-Control-Register--EL1-?lang=en#reg_aarch64_zcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-234-ZCR-EL1--SVE-Control-Register--EL1-?lang=en#reg_aarch64_zcr_el1">ZCR_EL1</a>.

All values of this field are allocated request encodings. A value that does not correspond to an implemented length is not reserved.

For all purposes other than returning the result of a direct read of SMCR_EL1, the PE selects the Effective Streaming SVE vector length by performing checks in the following order:

1.  If the requested length is less than the minimum implemented Streaming SVE vector length, then the Effective length is the minimum implemented Streaming SVE vector length.

2.  If EL2 is implemented and enabled in the current Security state, and the requested length is greater than the Effective length at EL2, then the Effective length at EL2 is used.

3.  If EL3 is implemented and the requested length is greater than the Effective length at EL3, then the Effective length at EL3 is used.

4.  Otherwise, the Effective length is the highest supported Streaming SVE vector length that is less than or equal to the requested length.

An indirect read of SMCR_EL1.LEN appears to occur in program order relative to a direct write of the same register, without the need for explicit synchronization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing SMCR_EL1

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, without explicit synchronization, accesses from EL3 using the accessor name `SMCR_EL1` or `SMCR_EL12` are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SMCR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0001'` | `'0010'` | `'110'` |

    if !IsFeatureImplemented(FEAT_SME) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().ESM == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if CPACR_EL1().SMEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL1, 0x1D);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TSM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif ELIsInHost(EL2) && CPTR_EL2().SMEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif HaveEL(EL3) && CPTR_EL3().ESM == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x1D);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            X{64}(t) = NVMem(0x1F0);
        else
            X{64}(t) = DirectReadSMCR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if !ELIsInHost(EL2) && CPTR_EL2().TSM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif ELIsInHost(EL2) && CPTR_EL2().SMEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif HaveEL(EL3) && CPTR_EL3().ESM == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x1D);
            end;
        elsif ELIsInHost(EL2) then
            X{64}(t) = DirectReadSMCR_EL2();
        else
            X{64}(t) = DirectReadSMCR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().ESM == '0' then
            AArch64_SystemAccessTrap(EL3, 0x1D);
        else
            X{64}(t) = DirectReadSMCR_EL1();
        end;
    end;

###### `MSR SMCR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0001'` | `'0010'` | `'110'` |

    if !IsFeatureImplemented(FEAT_SME) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().ESM == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if CPACR_EL1().SMEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL1, 0x1D);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TSM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif ELIsInHost(EL2) && CPTR_EL2().SMEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif HaveEL(EL3) && CPTR_EL3().ESM == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x1D);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            NVMem(0x1F0) = X{64}(t);
        else
            DirectWriteSMCR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if !ELIsInHost(EL2) && CPTR_EL2().TSM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif ELIsInHost(EL2) && CPTR_EL2().SMEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x1D);
        elsif HaveEL(EL3) && CPTR_EL3().ESM == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x1D);
            end;
        elsif ELIsInHost(EL2) then
            DirectWriteSMCR_EL2(X{64}(t));
        else
            DirectWriteSMCR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().ESM == '0' then
            AArch64_SystemAccessTrap(EL3, 0x1D);
        else
            DirectWriteSMCR_EL1(X{64}(t));
        end;
    end;

###### `When FEAT_VHE is implemented MRS <Xt>, SMCR_EL12`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'0001'` | `'0010'` | `'110'` |

    if !IsFeatureImplemented(FEAT_SME) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_VHE) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && CPTR_EL3().ESM == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '101' then
            X{64}(t) = NVMem(0x1F0);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            if CPTR_EL2().SMEN IN {'x0'} then
                AArch64_SystemAccessTrap(EL2, 0x1D);
            elsif HaveEL(EL3) && CPTR_EL3().ESM == '0' then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x1D);
                end;
            else
                X{64}(t) = DirectReadSMCR_EL1();
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            if CPTR_EL3().ESM == '0' then
                AArch64_SystemAccessTrap(EL3, 0x1D);
            else
                X{64}(t) = DirectReadSMCR_EL1();
            end;
        else
            Undefined();
        end;
    end;

###### `When FEAT_VHE is implemented MSR SMCR_EL12, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'0001'` | `'0010'` | `'110'` |

    if !IsFeatureImplemented(FEAT_SME) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_VHE) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && CPTR_EL3().ESM == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '101' then
            NVMem(0x1F0) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            if CPTR_EL2().SMEN IN {'x0'} then
                AArch64_SystemAccessTrap(EL2, 0x1D);
            elsif HaveEL(EL3) && CPTR_EL3().ESM == '0' then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x1D);
                end;
            else
                DirectWriteSMCR_EL1(X{64}(t));
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            if CPTR_EL3().ESM == '0' then
                AArch64_SystemAccessTrap(EL3, 0x1D);
            else
                DirectWriteSMCR_EL1(X{64}(t));
            end;
        else
            Undefined();
        end;
    end;
