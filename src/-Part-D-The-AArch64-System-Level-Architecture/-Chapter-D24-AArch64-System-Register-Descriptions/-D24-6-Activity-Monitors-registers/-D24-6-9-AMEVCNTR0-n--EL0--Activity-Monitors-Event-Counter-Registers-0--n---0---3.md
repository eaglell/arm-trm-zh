##### ​D24.6.9
AMEVCNTR0<n>_EL0, Activity Monitors Event Counter Registers
0, n = 0 - 3

##### D24.6.9 AMEVCNTR0\<n\>\_EL0, Activity Monitors Event Counter Registers 0, n = 0 - 3

The AMEVCNTR0\<n\>\_EL0 characteristics are:

Purpose  
Provides access to the architected activity monitor event counters.

<!-- -->

Configuration  
AArch64 System register AMEVCNTR0\<n\>\_EL0 bits \[63:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-8-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_aarch32_amevcntr0n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-8-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_aarch32_amevcntr0n">AMEVCNTR0&lt;n&gt;[63:0]</a>.

AArch64 System register AMEVCNTR0\<n\>\_EL0 bits \[63:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-20-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_amu_amevcntr0n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-20-AMEVCNTR0-n---Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_amu_amevcntr0n">AMEVCNTR0&lt;n&gt;[63:0]</a>.

This register is present only when FEAT_AMUv1 is implemented. Otherwise, direct accesses to AMEVCNTR0\<n\>\_EL0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
AMEVCNTR0\<n\>\_EL0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_amevcntr0_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a69b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a69b" />

</div>

<span id="field_aarch64_amevcntr0_el0_fieldset_0_acnt">ACNT, bits \[63:0\]</span>  
Architected activity monitor event counter n.

Value of architected activity monitor event counter n, where n is the number of this register and is a number from 0 to 3.

If all of the following are true, reads of the AMEVCNTR0\<n\>\_EL0 registers from EL0 or EL1 return (PCount\<63:0\> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-11-AMEVCNTVOFF0-n--EL2--Activity-Monitors-Event-Counter-Virtual-Offset-Registers-0--n---0---15?lang=en#reg_aarch64_amevcntvoff0n_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-11-AMEVCNTVOFF0-n--EL2--Activity-Monitors-Event-Counter-Virtual-Offset-Registers-0--n---0---15?lang=en#reg_aarch64_amevcntvoff0n_el2">AMEVCNTVOFF0&lt;n&gt;_EL2</a>\<63:0\>), where PCount is the physical count returned when AMEVCNTR0\<n\>\_EL0 is read from EL2 or EL3:

- FEAT_AMUv1p1 is implemented.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.AMVOFFEN and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.AMVOFFEN are 1.
- EL2 is implemented and enabled in the current Security state, and the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is not {1, 1}.

If the counter is enabled, writes to this register have <span class="small">UNPREDICTABLE</span> results.

The reset behavior of this field is:

- On an AMU reset, this field resets to the expression `0x0000000000000000`.

###### Accessing AMEVCNTR0\<n\>\_EL0

If \<n\> is greater than or equal to the number of architected activity monitor event counters, reads and writes of AMEVCNTR0\<n\>\_EL0 are <span class="small">UNDEFINED</span>.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-3-AMCGCR-EL0--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_aarch64_amcgcr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-3-AMCGCR-EL0--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_aarch64_amcgcr_el0">AMCGCR_EL0</a>.CG0NC identifies the number of architected activity monitor event counters.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, AMEVCNTR0<n>_EL0 ; Where n = 0-3`

| **op0** | **op1** | **CRn**  | **CRm**       | **op2**  |
|---------|---------|----------|---------------|----------|
| `'11'`  | `'011'` | `'1101'` | `'010'::n[3]` | `n[2:0]` |

    let n:integer = UInt(CRm[0]::op2[2:0]);

    if !IsFeatureImplemented(FEAT_AMUv1) then
        Undefined();
    elsif n >= 4 then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && CPTR_EL3().TAM == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if AMUSERENR_EL0().EN == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && CPTR_EL2().TAM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HAFGRTR_EL2()[n + 1] == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadAMEVCNTR0_EL0(n);
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && CPTR_EL2().TAM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HAFGRTR_EL2()[n + 1] == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadAMEVCNTR0_EL0(n);
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CPTR_EL3().TAM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadAMEVCNTR0_EL0(n);
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadAMEVCNTR0_EL0(n);
    end;

###### `MSR AMEVCNTR0<n>_EL0, <Xt> ; Where n = 0-3`

| **op0** | **op1** | **CRn**  | **CRm**       | **op2**  |
|---------|---------|----------|---------------|----------|
| `'11'`  | `'011'` | `'1101'` | `'010'::n[3]` | `n[2:0]` |

    let n:integer = UInt(CRm[0]::op2[2:0]);

    if !IsFeatureImplemented(FEAT_AMUv1) then
        Undefined();
    elsif n >= 4 then
        Undefined();
    elsif IsHighestEL(PSTATE.EL) then
        DirectWriteAMEVCNTR0_EL0(n, X{64}(t));
    else
        Undefined();
    end;
