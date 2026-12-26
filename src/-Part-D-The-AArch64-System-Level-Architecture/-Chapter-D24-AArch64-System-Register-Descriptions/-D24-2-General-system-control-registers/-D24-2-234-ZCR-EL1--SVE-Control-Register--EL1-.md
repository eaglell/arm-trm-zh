##### ​D24.2.234
ZCR_EL1, SVE Control Register (EL1)

##### D24.2.234 ZCR_EL1, SVE Control Register (EL1)

The ZCR_EL1 characteristics are:

Purpose  
This register controls aspects of SVE visible at Exception levels EL1 and EL0.

<!-- -->

Configuration  
This register is present only when FEAT_SVE is implemented. Otherwise, direct accesses to ZCR_EL1 are <span class="small">UNDEFINED</span>.

This register has no effect when FEAT_SME is implemented and the PE is in Streaming SVE mode.

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, this register has no effect on execution at EL0.

<!-- -->

Attributes  
ZCR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_zcr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3f4?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3f4" />

</div>

<span id="field_aarch64_zcr_el1_fieldset_0_reserved">Bits \[63:4\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_zcr_el1_fieldset_0_len">LEN, bits \[3:0\]</span>  
Requests an Effective Non-streaming SVE vector length at EL1 of (LEN+1)\*128 bits. This field also defines the Effective Non-streaming SVE vector length at EL0 when EL2 is not implemented, or EL2 is not enabled in the current Security state, or the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is not {1, 1}.

The Non-streaming SVE vector length can be any power of two from 128 bits to 2048 bits inclusive. An implementation can support a subset of the architecturally permitted lengths. An implementation is required to support all lengths that are powers of two, from 128 bits up to its maximum implemented Non-streaming SVE vector length.

When FEAT_SME is not implemented, or the PE is not in Streaming SVE mode, the Effective SVE vector length (VL) is equal to the Effective Non-streaming SVE vector length.

When FEAT_SME is implemented and the PE is in Streaming SVE mode, VL is equal to the Effective Streaming SVE vector length. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-189-SMCR-EL1--SME-Control-Register--EL1-?lang=en#reg_aarch64_smcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-189-SMCR-EL1--SME-Control-Register--EL1-?lang=en#reg_aarch64_smcr_el1">SMCR_EL1</a>.

All values of this field are allocated request encodings. A value that does not correspond to an implemented length is not reserved.

For all purposes other than returning the result of a direct read of ZCR_EL1, the PE selects the Effective Non-streaming SVE vector length by performing checks in the following order:

1.  If EL2 is implemented and enabled in the current Security state, and the requested length is greater than the Effective length at EL2, then the Effective length at EL2 is used.

2.  If EL3 is implemented and the requested length is greater than the Effective length at EL3, then the Effective length at EL3 is used.

3.  Otherwise, the Effective length is the highest supported Non-streaming SVE vector length that is less than or equal to the requested length.

An indirect read of ZCR_EL1.LEN appears to occur in program order relative to a direct write of the same register, without the need for explicit synchronization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing ZCR_EL1

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, without explicit synchronization, accesses from EL3 using the accessor name `ZCR_EL1` or `ZCR_EL12` are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ZCR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0001'` | `'0010'` | `'000'` |

    if !IsFeatureImplemented(FEAT_SVE) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().EZ == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if CPACR_EL1().ZEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL1, 0x19);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TZ == '1' then
            AArch64_SystemAccessTrap(EL2, 0x19);
        elsif ELIsInHost(EL2) && CPTR_EL2().ZEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x19);
        elsif HaveEL(EL3) && CPTR_EL3().EZ == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x19);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            X{64}(t) = NVMem(0x1E0);
        else
            X{64}(t) = DirectReadZCR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if !ELIsInHost(EL2) && CPTR_EL2().TZ == '1' then
            AArch64_SystemAccessTrap(EL2, 0x19);
        elsif ELIsInHost(EL2) && CPTR_EL2().ZEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x19);
        elsif HaveEL(EL3) && CPTR_EL3().EZ == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x19);
            end;
        elsif ELIsInHost(EL2) then
            X{64}(t) = DirectReadZCR_EL2();
        else
            X{64}(t) = DirectReadZCR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().EZ == '0' then
            AArch64_SystemAccessTrap(EL3, 0x19);
        else
            X{64}(t) = DirectReadZCR_EL1();
        end;
    end;

###### `MSR ZCR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0001'` | `'0010'` | `'000'` |

    if !IsFeatureImplemented(FEAT_SVE) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().EZ == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if CPACR_EL1().ZEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL1, 0x19);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TZ == '1' then
            AArch64_SystemAccessTrap(EL2, 0x19);
        elsif ELIsInHost(EL2) && CPTR_EL2().ZEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x19);
        elsif HaveEL(EL3) && CPTR_EL3().EZ == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x19);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            NVMem(0x1E0) = X{64}(t);
        else
            DirectWriteZCR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if !ELIsInHost(EL2) && CPTR_EL2().TZ == '1' then
            AArch64_SystemAccessTrap(EL2, 0x19);
        elsif ELIsInHost(EL2) && CPTR_EL2().ZEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x19);
        elsif HaveEL(EL3) && CPTR_EL3().EZ == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x19);
            end;
        elsif ELIsInHost(EL2) then
            DirectWriteZCR_EL2(X{64}(t));
        else
            DirectWriteZCR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().EZ == '0' then
            AArch64_SystemAccessTrap(EL3, 0x19);
        else
            DirectWriteZCR_EL1(X{64}(t));
        end;
    end;

###### `When FEAT_VHE is implemented MRS <Xt>, ZCR_EL12`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'0001'` | `'0010'` | `'000'` |

    if !IsFeatureImplemented(FEAT_SVE) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_VHE) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && CPTR_EL3().EZ == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '101' then
            X{64}(t) = NVMem(0x1E0);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            if CPTR_EL2().ZEN IN {'x0'} then
                AArch64_SystemAccessTrap(EL2, 0x19);
            elsif HaveEL(EL3) && CPTR_EL3().EZ == '0' then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x19);
                end;
            else
                X{64}(t) = DirectReadZCR_EL1();
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            if CPTR_EL3().EZ == '0' then
                AArch64_SystemAccessTrap(EL3, 0x19);
            else
                X{64}(t) = DirectReadZCR_EL1();
            end;
        else
            Undefined();
        end;
    end;

###### `When FEAT_VHE is implemented MSR ZCR_EL12, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'0001'` | `'0010'` | `'000'` |

    if !IsFeatureImplemented(FEAT_SVE) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_VHE) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && CPTR_EL3().EZ == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '101' then
            NVMem(0x1E0) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            if CPTR_EL2().ZEN IN {'x0'} then
                AArch64_SystemAccessTrap(EL2, 0x19);
            elsif HaveEL(EL3) && CPTR_EL3().EZ == '0' then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x19);
                end;
            else
                DirectWriteZCR_EL1(X{64}(t));
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            if CPTR_EL3().EZ == '0' then
                AArch64_SystemAccessTrap(EL3, 0x19);
            else
                DirectWriteZCR_EL1(X{64}(t));
            end;
        else
            Undefined();
        end;
    end;
