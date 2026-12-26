##### ​D24.2.13
AIDR_EL1, Auxiliary ID Register

##### D24.2.13 AIDR_EL1, Auxiliary ID Register

The AIDR_EL1 characteristics are:

Purpose  
Provides <span class="small">IMPLEMENTATION DEFINED</span> identification information.

The value of this register must be interpreted in conjunction with the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-137-MIDR-EL1--Main-ID-Register?lang=en#reg_aarch64_midr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-137-MIDR-EL1--Main-ID-Register?lang=en#reg_aarch64_midr_el1">MIDR_EL1</a>.

<!-- -->

Configuration  
AArch64 System register AIDR_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-4-AIDR--Auxiliary-ID-Register?lang=en#reg_aarch32_aidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-4-AIDR--Auxiliary-ID-Register?lang=en#reg_aarch32_aidr">AIDR[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to AIDR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
AIDR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_aidr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a23f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a23f" />

</div>

<span id="field_aarch64_aidr_el1_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[63:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

###### Accessing AIDR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, AIDR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'001'` | `'0000'` | `'0000'` | `'111'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        UnimplementedIDRegister();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_IDST) then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TID1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().AIDR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            X{64}(t) = DirectReadAIDR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadAIDR_EL1();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadAIDR_EL1();
    end;
