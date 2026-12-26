##### ​D24.2.136 MECID_RL_A_EL3, Realm PA space
Alternate MECID for EL3 stage 1 translation regime

##### D24.2.136 MECID_RL_A_EL3, Realm PA space Alternate MECID for EL3 stage 1 translation regime

The MECID_RL_A_EL3 characteristics are:

Purpose  
Alternate MECID for EL3 accesses to the Realm physical address space, translated by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-217-TTBR0-EL3--Translation-Table-Base-Register-0--EL3-?lang=en#reg_aarch64_ttbr0_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-217-TTBR0-EL3--Translation-Table-Base-Register-0--EL3-?lang=en#reg_aarch64_ttbr0_el3">TTBR0_EL3</a>.

<!-- -->

Configuration  
This register is present only when FEAT_MEC is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to MECID_RL_A_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
MECID_RL_A_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_mecid_rl_a_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b037?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b037" />

</div>

Fields in this register are permitted to be cached in a TLB.

<span id="field_aarch64_mecid_rl_a_el3_fieldset_0_reserved">Bits \[63:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_mecid_rl_a_el3_fieldset_0_mecid">MECID, bits \[15:0\]</span>  
If MECIDWidth is less than 16 bits, bits\[15:MECIDWidth\] are <span class="small">RES0</span>.

> #### Note
>
> MECIDWidth is defined in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-131-MECIDR-EL2--MEC-Identification-Register?lang=en#reg_aarch64_mecidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-131-MECIDR-EL2--MEC-Identification-Register?lang=en#reg_aarch64_mecidr_el2">MECIDR_EL2</a>.MECIDWidthm1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing MECID_RL_A_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, MECID_RL_A_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1010'` | `'1010'` | `'001'` |

    if !(IsFeatureImplemented(FEAT_MEC) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadMECID_RL_A_EL3();
    end;

###### `MSR MECID_RL_A_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1010'` | `'1010'` | `'001'` |

    if !(IsFeatureImplemented(FEAT_MEC) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().MECID_RL_A_EL3 == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            DirectWriteMECID_RL_A_EL3(X{64}(t));
        end;
    end;
