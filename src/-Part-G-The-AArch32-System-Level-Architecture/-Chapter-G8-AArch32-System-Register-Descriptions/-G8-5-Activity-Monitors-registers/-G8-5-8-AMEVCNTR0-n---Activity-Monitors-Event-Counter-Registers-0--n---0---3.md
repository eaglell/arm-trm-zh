##### ​G8.5.8
AMEVCNTR0<n>, Activity Monitors Event Counter Registers 0,
n = 0 - 3

##### G8.5.8 AMEVCNTR0\<n\>, Activity Monitors Event Counter Registers 0, n = 0 - 3

The AMEVCNTR0\<n\> characteristics are:

Purpose  
Provides access to the architected activity monitor event counters.

<!-- -->

Configuration  
AArch32 System register AMEVCNTR0\<n\> bits \[63:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-9-AMEVCNTR0-n--EL0--Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_aarch64_amevcntr0n_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-9-AMEVCNTR0-n--EL0--Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_aarch64_amevcntr0n_el0">AMEVCNTR0&lt;n&gt;_EL0[63:0]</a>.

AArch32 System register AMEVCNTR0\<n\> bits \[63:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-20-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_amu_amevcntr0n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-20-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_amu_amevcntr0n">AMEVCNTR0&lt;n&gt;[63:0]</a>.

This register is present only when FEAT_AMUv1 is implemented and FEAT_AA32 is implemented. Otherwise, direct accesses to AMEVCNTR0\<n\> are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
AMEVCNTR0\<n\> is a 64-bit register.

###### Field descriptions

<div id="aarch32_amevcntr0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a6f0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a6f0" />

</div>

<span id="field_aarch32_amevcntr0_fieldset_0_acnt">ACNT, bits \[63:0\]</span>  
Architected activity monitor event counter n.

Value of architected activity monitor event counter n, where n is the number of this register and is a number from 0 to 3.

If FEAT_AMUv1p1 is implemented, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.AMVOFFEN is 1, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.AMVOFFEN is 1, the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is not {1, 1}, and EL2 is using AArch64 and is implemented in the current Security state, access to these registers at EL0 or EL1 return (PCount\<63:0\> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-11-AMEVCNTVOFF0-n--EL2--Activity-Monitors-Event-Counter-Virtual-Offset-Registers-0--n---0---15?lang=en#reg_aarch64_amevcntvoff0n_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-11-AMEVCNTVOFF0-n--EL2--Activity-Monitors-Event-Counter-Virtual-Offset-Registers-0--n---0---15?lang=en#reg_aarch64_amevcntvoff0n_el2">AMEVCNTVOFF0&lt;n&gt;_EL2</a>\<63:0\>).

PCount is the physical count returned when AMEVCNTR0\<n\> is read from EL2 or EL3.

If the counter is enabled, writes to this register have <span class="small">UNPREDICTABLE</span> results.

The reset behavior of this field is:

- On an AMU reset, this field resets to the expression `0x0000000000000000`.

###### Accessing AMEVCNTR0\<n\>

If \<n\> is greater than or equal to the number of architected activity monitor event counters, reads and writes of AMEVCNTR0\<n\> are <span class="small">UNDEFINED</span>.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-2-AMCGCR--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_aarch32_amcgcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-2-AMCGCR--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_aarch32_amcgcr">AMCGCR</a>.CG0NC identifies the number of architected activity monitor event counters.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <Rt2>, <CRm> ; Where n = 0-3`

| **coproc** | **CRm**       | **opc1**      |
|------------|---------------|---------------|
| `'1111'`   | `'000'::n[3]` | `'0'::n[2:0]` |

    let n:integer = UInt(CRm[0]::opc1[2:0]);

    if !(IsFeatureImplemented(FEAT_AMUv1) && IsFeatureImplemented(FEAT_AA32)) then
        Undefined();
    elsif n >= 4 then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && CPTR_EL3().TAM == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && AMUSERENR_EL0().EN == '0' then
            AArch64_AArch32SystemAccessTraptoEL1orEL2(0x04);
        elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && AMUSERENR().EN == '0' then
            if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TGE == '1' then
                AArch64_AArch32SystemAccessTrap(EL2, 0x04);
            elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TGE == '1' then
                AArch32_TakeHypTrapException(0x00);
            else
                Undefined();
            end;
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectivelyAtEL0NotInHost() && n < 8 && HSTR_EL2().T0 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && n < 8 && HSTR().T0 == '1' then
            AArch32_TakeHypTrapException(0x04);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CPTR_EL2().TAM == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCPTR().TAM == '1' then
            AArch32_TakeHypTrapException(0x04);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HAFGRTR_EL2()[n + 1] == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && CPTR_EL3().TAM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x04);
            end;
        else
            R(t, t2) = DirectReadAMEVCNTR0(n);
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && n < 8 && HSTR_EL2().T0 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && n < 8 && HSTR().T0 == '1' then
            AArch32_TakeHypTrapException(0x04);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CPTR_EL2().TAM == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCPTR().TAM == '1' then
            AArch32_TakeHypTrapException(0x04);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && CPTR_EL3().TAM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x04);
            end;
        else
            R(t, t2) = DirectReadAMEVCNTR0(n);
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && CPTR_EL3().TAM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x04);
            end;
        else
            R(t, t2) = DirectReadAMEVCNTR0(n);
        end;
    elsif PSTATE.EL == EL3 then
        R(t, t2) = DirectReadAMEVCNTR0(n);
    end;

###### `MCRR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <Rt2>, <CRm> ; Where n = 0-3`

| **coproc** | **CRm**       | **opc1**      |
|------------|---------------|---------------|
| `'1111'`   | `'000'::n[3]` | `'0'::n[2:0]` |

    let n:integer = UInt(CRm[0]::opc1[2:0]);

    if !(IsFeatureImplemented(FEAT_AMUv1) && IsFeatureImplemented(FEAT_AA32)) then
        Undefined();
    elsif n >= 4 then
        Undefined();
    elsif PSTATE.EL == EL1 && EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && n < 8 && HSTR_EL2().T0 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x04);
    elsif PSTATE.EL == EL1 && EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && n < 8 && HSTR().T0 == '1' then
        AArch32_TakeHypTrapException(0x04);
    elsif IsHighestEL(PSTATE.EL) then
        DirectWriteAMEVCNTR0(n, R(t2)::R(t));
    else
        Undefined();
    end;
