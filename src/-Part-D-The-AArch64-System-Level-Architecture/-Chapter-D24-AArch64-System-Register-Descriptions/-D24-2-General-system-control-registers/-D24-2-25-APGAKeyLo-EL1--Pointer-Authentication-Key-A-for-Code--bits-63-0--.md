##### ​D24.2.25
APGAKeyLo_EL1, Pointer Authentication Key A for Code
(bits[63:0])

##### D24.2.25 APGAKeyLo_EL1, Pointer Authentication Key A for Code (bits\[63:0\])

The APGAKeyLo_EL1 characteristics are:

Purpose  
Holds bits\[63:0\] of key used for generic pointer authentication code.

> #### Note
>
> The term APGAKey_EL1 is used to describe the concatenation of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-24-APGAKeyHi-EL1--Pointer-Authentication-Key-A-for-Code--bits-127-64--?lang=en#reg_aarch64_apgakeyhi_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-24-APGAKeyHi-EL1--Pointer-Authentication-Key-A-for-Code--bits-127-64--?lang=en#reg_aarch64_apgakeyhi_el1">APGAKeyHi_EL1</a>: <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-25-APGAKeyLo-EL1--Pointer-Authentication-Key-A-for-Code--bits-63-0--?lang=en#reg_aarch64_apgakeylo_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-25-APGAKeyLo-EL1--Pointer-Authentication-Key-A-for-Code--bits-63-0--?lang=en#reg_aarch64_apgakeylo_el1">APGAKeyLo_EL1</a>.

<!-- -->

Configuration  
This register is present only when FEAT_PAuth is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to APGAKeyLo_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
APGAKeyLo_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_apgakeylo_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8acd7?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8acd7" />

</div>

<span id="field_aarch64_apgakeylo_el1_fieldset_0_apgakeylo">APGAKeyLo, bits \[63:0\]</span>  
64 bit value, bits\[63:0\] of the 128 bit pointer authentication key value.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing APGAKeyLo_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, APGAKeyLo_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0010'` | `'0011'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_PAuth) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().APK == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().APK == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().APGAKey == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().APK == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadAPGAKeyLo_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().APK == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadAPGAKeyLo_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadAPGAKeyLo_EL1();
    end;

###### `MSR APGAKeyLo_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0010'` | `'0011'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_PAuth) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().APK == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().APK == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().APGAKey == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().APK == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteAPGAKeyLo_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().APK == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteAPGAKeyLo_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteAPGAKeyLo_EL1(X{64}(t));
    end;
