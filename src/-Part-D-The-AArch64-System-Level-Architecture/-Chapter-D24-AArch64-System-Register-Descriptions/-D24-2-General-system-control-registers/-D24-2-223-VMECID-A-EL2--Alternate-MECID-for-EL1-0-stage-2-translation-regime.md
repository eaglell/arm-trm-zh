##### ​D24.2.223
VMECID_A_EL2, Alternate MECID for EL1&0 stage 2 translation
regime

##### D24.2.223 VMECID_A_EL2, Alternate MECID for EL1&0 stage 2 translation regime

The VMECID_A_EL2 characteristics are:

Purpose  
Alternate MECID for EL1&0 stage 2 translation regime.

<!-- -->

Configuration  
This register is present only when FEAT_MEC is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to VMECID_A_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
VMECID_A_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_vmecid_a_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a344?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a344" />

</div>

Fields in this register are permitted to be cached in a TLB.

<span id="field_aarch64_vmecid_a_el2_fieldset_0_reserved">Bits \[63:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_vmecid_a_el2_fieldset_0_mecid">MECID, bits \[15:0\]</span>  
If MECIDWidth is less than 16 bits, bits\[15:MECIDWidth\] are <span class="small">RES0</span>.

> #### Note
>
> MECIDWidth is defined in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-131-MECIDR-EL2--MEC-Identification-Register?lang=en#reg_aarch64_mecidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-131-MECIDR-EL2--MEC-Identification-Register?lang=en#reg_aarch64_mecidr_el2">MECIDR_EL2</a>.MECIDWidthm1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing VMECID_A_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, VMECID_A_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1010'` | `'1001'` | `'001'` |

    if !(IsFeatureImplemented(FEAT_MEC) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().MECEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        if !IsCurrentSecurityState(SS_Realm) then
            Undefined();
        elsif HaveEL(EL3) && SCR_EL3().MECEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadVMECID_A_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadVMECID_A_EL2();
    end;

###### `MSR VMECID_A_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1010'` | `'1001'` | `'001'` |

    if !(IsFeatureImplemented(FEAT_MEC) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().MECEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        if !IsCurrentSecurityState(SS_Realm) then
            Undefined();
        elsif HaveEL(EL3) && SCR_EL3().MECEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteVMECID_A_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteVMECID_A_EL2(X{64}(t));
    end;
