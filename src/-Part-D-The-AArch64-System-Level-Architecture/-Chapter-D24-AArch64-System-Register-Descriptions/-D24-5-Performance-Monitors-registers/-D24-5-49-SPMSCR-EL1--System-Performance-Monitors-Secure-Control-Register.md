##### ​D24.5.49
SPMSCR_EL1, System Performance Monitors Secure Control
Register

##### D24.5.49 SPMSCR_EL1, System Performance Monitors Secure Control Register

The SPMSCR_EL1 characteristics are:

Purpose  
Controls observability of Secure events by System PMU \<s\>, and optionally controls Secure attributes for message signaled interrupts and Non-secure access to the performance monitor registers.

<!-- -->

Configuration  
This register is present only when Secure EL1 is implemented, FEAT_SPMU is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to SPMSCR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
SPMSCR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_spmscr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a753?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a753" />

</div>

<span id="field_aarch64_spmscr_el1_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[63:32\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span> observation controls. Additional <span class="small">IMPLEMENTATION DEFINED</span> bits to control certain types of filter or events by System PMU \<s\>.

The reset behavior of this field is:

- On a System PMU reset, this field resets to an <span class="small">IMPLEMENTATION DEFINED</span> value.

<!-- -->

<span id="field_aarch64_spmscr_el1_fieldset_0_reserved">Bit \[31\]</span>  
Reserved, RAO.

Indicates SPMSCR_EL1 is implemented by System PMU \<s\>.

This field reads-as-one.

<!-- -->

<span id="field_AArch64_SPMSCR_EL1_fieldset_0_Reserved">Bits \[30:5\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_spmscr_el1_fieldset_0_nao">NAO, bit \[4\]</span>  
<span id="field_aarch64_spmscr_el1_fieldset_0_nao_nao">When System PMU \<s\> can count or monitor non-attributable events:</span>  
Non-attributable Observation. Controls whether events or monitorable characteristics not attributable with any source can be monitored by System PMU \<s\>.

| **NAO** | **Meaning**                                                                                                            |
|---------|------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Events not attributable with any event source are not counted by System PMU \<s\>, unless overridden by SPMSCR_EL1.SO. |
| `'1'`   | Counting non-attributable events by System PMU \<s\> is not prevented by this mechanism.                               |

When both <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-48-SPMROOTCR-EL3--System-Performance-Monitors-Root-and-Realm-Control-Register?lang=en#reg_aarch64_spmrootcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-48-SPMROOTCR-EL3--System-Performance-Monitors-Root-and-Realm-Control-Register?lang=en#reg_aarch64_spmrootcr_el3">SPMROOTCR_EL3</a> and SPMSCR_EL1 are implemented, non-attributable events are counted only if both <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-48-SPMROOTCR-EL3--System-Performance-Monitors-Root-and-Realm-Control-Register?lang=en#reg_aarch64_spmrootcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-48-SPMROOTCR-EL3--System-Performance-Monitors-Root-and-Realm-Control-Register?lang=en#reg_aarch64_spmrootcr_el3">SPMROOTCR_EL3</a>.NAO is 1 and SPMSCR_EL1.{NAO, SO} is nonzero.

SPMSCR_EL1.NAO has the opposite reset polarity to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-48-SPMROOTCR-EL3--System-Performance-Monitors-Root-and-Realm-Control-Register?lang=en#reg_aarch64_spmrootcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-48-SPMROOTCR-EL3--System-Performance-Monitors-Root-and-Realm-Control-Register?lang=en#reg_aarch64_spmrootcr_el3">SPMROOTCR_EL3</a>.NAO.

This field is optional if Root and Realm states are not implemented. When this field is not implemented, System PMU \<s\> behaves as if SPMSCR_EL1.NAO is 0, and whether events or monitorable characteristics not attributable with any source can be monitored is controlled by SPMSCR_EL1.SO.

The reset behavior of this field is:

- On a System PMU reset, this field resets to `'0'`.

<span id="field_aarch64_spmscr_el1_fieldset_0_nao_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[3:1\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_spmscr_el1_fieldset_0_so">SO, bit \[0\]</span>  
Secure Observation. Controls whether events or monitorable characteristics attributable to a Secure event source can be monitored by System PMU \<s\>.

| **SO** | **Meaning**                                                                                                            |
|--------|------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | Events attributable to a Secure event source are not counted by System PMU \<s\>.                                      |
| `'1'`  | Counting events by System PMU \<s\> that are attributable to a Secure event source is not prevented by this mechanism. |

Also controls whether events or monitorable characteristics not attributable with any source can be monitored by System PMU \<s\>. See SPMSCR_EL1.NAO.

The reset behavior of this field is:

- On a System PMU reset, this field resets to `'0'`.

###### Accessing SPMSCR_EL1

To access SPMSCR_EL1 for System PMU \<s\>, set <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-50-SPMSELR-EL0--System-Performance-Monitors-Select-Register?lang=en#reg_aarch64_spmselr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-50-SPMSELR-EL0--System-Performance-Monitors-Select-Register?lang=en#reg_aarch64_spmselr_el0">SPMSELR_EL0</a>.SYSPMUSEL to s.

SPMSCR_EL1 reads-as-zero and ignores writes if any of the following are true:

- System PMU \<s\> is not implemented.
- System PMU \<s\> does not implement SPMSCR_EL1.

SPMSCR_EL1 is <span class="small">UNDEFINED</span> if accessed in Non-secure or Realm state.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SPMSCR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'111'` | `'1001'` | `'1110'` | `'111'` |

    if !(HaveELUsingSecurityState(EL1, SS_Secure) && IsFeatureImplemented(FEAT_SPMU) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif IsCurrentSecurityState(SS_NonSecure) || (IsFeatureImplemented(FEAT_RME) && IsCurrentSecurityState(SS_Realm)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().EnPM2 == '0' then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SPMACCESSR_EL3()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] == '00' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGRTR2_EL2().nSPMSCR_EL1 == '0') then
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
            X{64}(t) = DirectReadSPMSCR_EL1(UInt(SPMSELR_EL0().SYSPMUSEL));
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
            X{64}(t) = DirectReadSPMSCR_EL1(UInt(SPMSELR_EL0().SYSPMUSEL));
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadSPMSCR_EL1(UInt(SPMSELR_EL0().SYSPMUSEL));
    end;

###### `MSR SPMSCR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'111'` | `'1001'` | `'1110'` | `'111'` |

    if !(HaveELUsingSecurityState(EL1, SS_Secure) && IsFeatureImplemented(FEAT_SPMU) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif IsCurrentSecurityState(SS_NonSecure) || (IsFeatureImplemented(FEAT_RME) && IsCurrentSecurityState(SS_Realm)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().EnPM2 == '0' then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SPMACCESSR_EL3()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] != '11' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGWTR2_EL2().nSPMSCR_EL1 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().EnSPM == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && SPMACCESSR_EL2()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] != '11' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && SPMACCESSR_EL3()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] != '11' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteSPMSCR_EL1(UInt(SPMSELR_EL0().SYSPMUSEL), X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && SPMACCESSR_EL3()[UInt(SPMSELR_EL0().SYSPMUSEL) * 2+:2] != '11' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteSPMSCR_EL1(UInt(SPMSELR_EL0().SYSPMUSEL), X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteSPMSCR_EL1(UInt(SPMSELR_EL0().SYSPMUSEL), X{64}(t));
    end;
