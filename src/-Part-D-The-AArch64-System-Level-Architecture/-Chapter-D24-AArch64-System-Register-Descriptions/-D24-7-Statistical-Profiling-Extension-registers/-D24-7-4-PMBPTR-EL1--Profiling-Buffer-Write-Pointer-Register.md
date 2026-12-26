##### ​D24.7.4
PMBPTR_EL1, Profiling Buffer Write Pointer Register

##### D24.7.4 PMBPTR_EL1, Profiling Buffer Write Pointer Register

The PMBPTR_EL1 characteristics are:

Purpose  
Defines the current write pointer for the profiling buffer.

<!-- -->

Configuration  
This register is present only when FEAT_SPE is implemented. Otherwise, direct accesses to PMBPTR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
PMBPTR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_pmbptr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8adba?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8adba" />

</div>

<span id="field_aarch64_pmbptr_el1_fieldset_0_ptr">PTR, bits \[63:0\]</span>  
Current write address. Defines the virtual address of the next entry to be written to the buffer.

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-1-PMBIDR-EL1--Profiling-Buffer-ID-Register?lang=en#reg_aarch64_pmbidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-1-PMBIDR-EL1--Profiling-Buffer-ID-Register?lang=en#reg_aarch64_pmbidr_el1">PMBIDR_EL1</a>.Align is not zero, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether bits \[M-1:0\] are <span class="small">RES0</span> or read/write, where M is an integer between 1 and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-1-PMBIDR-EL1--Profiling-Buffer-ID-Register?lang=en#reg_aarch64_pmbidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-1-PMBIDR-EL1--Profiling-Buffer-ID-Register?lang=en#reg_aarch64_pmbidr_el1">PMBIDR_EL1</a>.Align inclusive.

The architecture places restrictions on the values software can write to the pointer when the SPU is not in Discard mode. For more information see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-7-The-Profiling-Buffer/-D17-7-4-Restrictions-on-the-current-write-pointer?lang=en#chdgceib" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-7-The-Profiling-Buffer/-D17-7-4-Restrictions-on-the-current-write-pointer?lang=en#chdgceib">Restrictions on the current write pointer</a>.

On a management interrupt, PMBPTR_EL1 is frozen.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing PMBPTR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, PMBPTR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1001'` | `'1010'` | `'001'` |

    if !IsFeatureImplemented(FEAT_SPE) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSPBTrap() then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMBPTR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().E2PB IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem(0x810);
        else
            X{64}(t) = DirectReadPMBPTR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadPMBPTR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadPMBPTR_EL1();
    end;

###### `MSR PMBPTR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1001'` | `'1010'` | `'001'` |

    if !IsFeatureImplemented(FEAT_SPE) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSPBTrap() then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMBPTR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().E2PB IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem(0x810) = X{64}(t);
        else
            DirectWritePMBPTR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWritePMBPTR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWritePMBPTR_EL1(X{64}(t));
    end;
