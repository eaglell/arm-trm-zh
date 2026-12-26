##### ​D24.5.38
SPMDEVARCH_EL1, System Performance Monitors Device Architecture
Register

##### D24.5.38 SPMDEVARCH_EL1, System Performance Monitors Device Architecture Register

The SPMDEVARCH_EL1 characteristics are:

Purpose  
Provides discovery information for System PMU \<s\>.

<!-- -->

Configuration  
This register is present only when FEAT_SPMU is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to SPMDEVARCH_EL1 are <span class="small">UNDEFINED</span>.

Implementation of this register is <span class="small">OPTIONAL</span>. If this register is not implemented, it is RAZ.

<!-- -->

Attributes  
SPMDEVARCH_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_spmdevarch_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a09d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a09d" />

</div>

<span id="field_aarch64_spmdevarch_el1_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_spmdevarch_el1_fieldset_0_architect">ARCHITECT, bits \[31:21\]</span>  
Architect. Defines the architect of the component. Bits \[31:28\] are the JEP106 continuation code (JEP106 bank ID, minus 1) and bits \[27:21\] are the JEP106 ID code.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_spmdevarch_el1_fieldset_0_present">PRESENT, bit \[20\]</span>  
DEVARCH present. Defines that SPMDEVARCH_EL1 register is present.

| **PRESENT** | **Meaning**                                  |
|-------------|----------------------------------------------|
| `'0'`       | Device Architecture information not present. |
| `'1'`       | Device Architecture information present.     |

If SPMDEVARCH_EL1 is not present, the register is <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_spmdevarch_el1_fieldset_0_revision">REVISION, bits \[19:16\]</span>  
Revision. Defines the architecture revision of the component.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_spmdevarch_el1_fieldset_0_archver">ARCHVER, bits \[15:12\]</span>  
Architecture Version. Defines the architecture version of the component.

SPMDEVARCH_EL1.ARCHVER and SPMDEVARCH_EL1.ARCHPART are also defined as a single field, SPMDEVARCH_EL1.ARCHID, so that SPMDEVARCH_EL1.ARCHVER is SPMDEVARCH_EL1.ARCHID\[15:12\].

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_spmdevarch_el1_fieldset_0_archpart">ARCHPART, bits \[11:0\]</span>  
Architecture Part. Defines the architecture of the component.

SPMDEVARCH_EL1.ARCHVER and SPMDEVARCH_EL1.ARCHPART are also defined as a single field, SPMDEVARCH_EL1.ARCHID, so that SPMDEVARCH_EL1.ARCHPART is SPMDEVARCH_EL1.ARCHID\[11:0\].

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing SPMDEVARCH_EL1

To access SPMDEVARCH_EL1 for System PMU \<s\>, set <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-50-SPMSELR-EL0--System-Performance-Monitors-Select-Register?lang=en#reg_aarch64_spmselr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-50-SPMSELR-EL0--System-Performance-Monitors-Select-Register?lang=en#reg_aarch64_spmselr_el0">SPMSELR_EL0</a>.SYSPMUSEL to s.

SPMDEVARCH_EL1 reads-as-zero if any of the following are true:

- System PMU \<s\> is not implemented.
- System PMU \<s\> does not implement SPMDEVARCH_EL1.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SPMDEVARCH_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'000'` | `'1001'` | `'1101'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_SPMU) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().EnPM2 == '0' then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SPMACCESSR_EL3()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] == '00' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGRTR2_EL2().nSPMID == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().EnSPM == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && SPMACCESSR_EL2()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] == '00' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && SPMACCESSR_EL3()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] == '00' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadSPMDEVARCH_EL1(UInt(SPMSELR_EL0().SYSPMUSEL));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && SPMACCESSR_EL3()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] == '00' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadSPMDEVARCH_EL1(UInt(SPMSELR_EL0().SYSPMUSEL));
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadSPMDEVARCH_EL1(UInt(SPMSELR_EL0().SYSPMUSEL));
    end;
