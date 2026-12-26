##### ​D24.2.42
DACR32_EL2, Domain Access Control Register

##### D24.2.42 DACR32_EL2, Domain Access Control Register

The DACR32_EL2 characteristics are:

Purpose  
Allows access to the AArch32 <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-38-DACR--Domain-Access-Control-Register?lang=en#reg_aarch32_dacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-38-DACR--Domain-Access-Control-Register?lang=en#reg_aarch32_dacr">DACR</a> register from AArch64 state only. Its value has no effect on execution in AArch64 state.

<!-- -->

Configuration  
AArch64 System register DACR32_EL2 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-38-DACR--Domain-Access-Control-Register?lang=en#reg_aarch32_dacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-38-DACR--Domain-Access-Control-Register?lang=en#reg_aarch32_dacr">DACR[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to DACR32_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented but EL3 is implemented, and EL1 is capable of using AArch32, then this register is not <span class="small">RES0</span>.

<!-- -->

Attributes  
DACR32_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_dacr32_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5f0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5f0" />

</div>

<span id="field_aarch64_dacr32_el2_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_dacr32_el2_fieldset_0_dn">D\<n\>, bits \[2n+1:2n\], for n = 15 to 0</span>  
Domain n access permission, where n = 0 to 15. Permitted values are:

| **D\<n\>** | **Meaning**                                                                              |
|------------|------------------------------------------------------------------------------------------|
| `'00'`     | No access. Any access to the domain generates a Domain fault.                            |
| `'01'`     | Client. Accesses are checked against the permission bits in the translation tables.      |
| `'11'`     | Manager. Accesses are not checked against the permission bits in the translation tables. |

The value `'10'` is reserved.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing DACR32_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, DACR32_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0011'` | `'0000'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadDACR32_EL2();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadDACR32_EL2();
    end;

###### `MSR DACR32_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0011'` | `'0000'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteDACR32_EL2(X{64}(t));
    elsif PSTATE.EL == EL3 then
        DirectWriteDACR32_EL2(X{64}(t));
    end;
