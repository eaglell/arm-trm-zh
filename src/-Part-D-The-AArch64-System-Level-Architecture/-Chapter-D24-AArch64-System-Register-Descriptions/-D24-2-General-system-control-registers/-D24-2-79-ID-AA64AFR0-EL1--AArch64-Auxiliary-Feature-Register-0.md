##### ​D24.2.79 ID_AA64AFR0_EL1, AArch64 Auxiliary
Feature Register 0

##### D24.2.79 ID_AA64AFR0_EL1, AArch64 Auxiliary Feature Register 0

The ID_AA64AFR0_EL1 characteristics are:

Purpose  
Provides information about the <span class="small">IMPLEMENTATION DEFINED</span> features of the PE in AArch64 state.

For general information about the interpretation of the ID registers, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_AA64AFR0_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_AA64AFR0_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_id_aa64afr0_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ebe?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ebe" />

</div>

<span id="field_aarch64_id_aa64afr0_el1_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_id_aa64afr0_el1_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[31:28\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

<!-- -->

<span id="field_AArch64_ID_AA64AFR0_EL1_fieldset_0_IMPLEMENTATION_DEFINED"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[27:24\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

<!-- -->

<span class="small">IMPLEMENTATION DEFINED</span>, bits \[23:20\]  
<span class="small">IMPLEMENTATION DEFINED</span>.

<!-- -->

<span class="small">IMPLEMENTATION DEFINED</span>, bits \[19:16\]  
<span class="small">IMPLEMENTATION DEFINED</span>.

<!-- -->

<span class="small">IMPLEMENTATION DEFINED</span>, bits \[15:12\]  
<span class="small">IMPLEMENTATION DEFINED</span>.

<!-- -->

<span class="small">IMPLEMENTATION DEFINED</span>, bits \[11:8\]  
<span class="small">IMPLEMENTATION DEFINED</span>.

<!-- -->

<span class="small">IMPLEMENTATION DEFINED</span>, bits \[7:4\]  
<span class="small">IMPLEMENTATION DEFINED</span>.

<!-- -->

<span class="small">IMPLEMENTATION DEFINED</span>, bits \[3:0\]  
<span class="small">IMPLEMENTATION DEFINED</span>.

###### Accessing ID_AA64AFR0_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ID_AA64AFR0_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0101'` | `'100'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        UnimplementedIDRegister();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_IDST) then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TID3 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_AA64AFR0_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_AA64AFR0_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadID_AA64AFR0_EL1();
    end;
