##### ​D24.6.5
AMCNTENCLR1_EL0, Activity Monitors Count Enable Clear Register
1

##### D24.6.5 AMCNTENCLR1_EL0, Activity Monitors Count Enable Clear Register 1

The AMCNTENCLR1_EL0 characteristics are:

Purpose  
Disable control bits for the auxiliary activity monitors event counters, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0">AMEVCNTR1&lt;n&gt;_EL0</a>.

<!-- -->

Configuration  
AArch64 System register AMCNTENCLR1_EL0 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-4-AMCNTENCLR1--Activity-Monitors-Count-Enable-Clear-Register-1?lang=en#reg_aarch32_amcntenclr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-4-AMCNTENCLR1--Activity-Monitors-Count-Enable-Clear-Register-1?lang=en#reg_aarch32_amcntenclr1">AMCNTENCLR1[31:0]</a>.

AArch64 System register AMCNTENCLR1_EL0 bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-10-AMCNTENCLR1--Activity-Monitors-Count-Enable-Clear-Register-1?lang=en#reg_amu_amcntenclr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-10-AMCNTENCLR1--Activity-Monitors-Count-Enable-Clear-Register-1?lang=en#reg_amu_amcntenclr1">AMCNTENCLR1[31:0]</a>.

AArch64 System register AMCNTENCLR1_EL0 bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-13-AMCNTENSET1--Activity-Monitors-Count-Enable-Set-Register-1?lang=en#reg_amu_amcntenset1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-13-AMCNTENSET1--Activity-Monitors-Count-Enable-Set-Register-1?lang=en#reg_amu_amcntenset1">AMCNTENSET1[31:0]</a>.

AArch64 System register AMCNTENCLR1_EL0 bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-8-AMCNTENCLR--Activity-Monitors-Count-Enable-Clear-Register?lang=en#reg_amu_amcntenclr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-8-AMCNTENCLR--Activity-Monitors-Count-Enable-Clear-Register?lang=en#reg_amu_amcntenclr">AMCNTENCLR[63:32]</a>.

This register is present only when FEAT_AMUv1 is implemented. Otherwise, direct accesses to AMCNTENCLR1_EL0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
AMCNTENCLR1_EL0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_amcntenclr1_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a995?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a995" />

</div>

<span id="field_aarch64_amcntenclr1_el0_fieldset_0_reserved">Bits \[63:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_amcntenclr1_el0_fieldset_0_pn">P\<n\>, bit \[n\], for n = 15 to 0</span>  
Activity monitor event counter disable bit for <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0">AMEVCNTR1&lt;n&gt;_EL0</a>.

Possible values of each bit are:

| **P\<n\>** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | When read, means that <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0">AMEVCNTR1&lt;n&gt;_EL0</a> is disabled. When written, has no effect.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `'1'`      | When read, means that <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0">AMEVCNTR1&lt;n&gt;_EL0</a> is enabled. When written, disables <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0">AMEVCNTR1&lt;n&gt;_EL0</a>. |

The reset behavior of this field is:

- On an AMU reset, this field resets to the expression `0x00000000`.

Accessing this field has the following behavior:

- When n \>= UInt(AMCGCR_EL0.CG1NC), access to this field is RAZ/WI.
- When auxiliary activity monitor event counter \<n\> is not implemented, access to this field is RAZ/WI.
- Otherwise, access to this field is W1C.

###### Accessing AMCNTENCLR1_EL0

If there are no auxiliary monitor event counters implemented, reads and writes of AMCNTENCLR1_EL0 are <span class="small">UNDEFINED</span>.

> #### Note
>
> There are no implemented auxiliary activity monitor event counters when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-1-AMCFGR-EL0--Activity-Monitors-Configuration-Register?lang=en#reg_aarch64_amcfgr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-1-AMCFGR-EL0--Activity-Monitors-Configuration-Register?lang=en#reg_aarch64_amcfgr_el0">AMCFGR_EL0</a>.NCG == `'0000'`.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, AMCNTENCLR1_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1101'` | `'0011'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AMUv1) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && CPTR_EL3().TAM == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if AMUSERENR_EL0().EN == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && CPTR_EL2().TAM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HAFGRTR_EL2().AMCNTEN1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadAMCNTENCLR1_EL0();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && CPTR_EL2().TAM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HAFGRTR_EL2().AMCNTEN1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadAMCNTENCLR1_EL0();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CPTR_EL3().TAM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadAMCNTENCLR1_EL0();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadAMCNTENCLR1_EL0();
    end;

###### `MSR AMCNTENCLR1_EL0, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1101'` | `'0011'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AMUv1) then
        Undefined();
    elsif IsHighestEL(PSTATE.EL) then
        Write_AMCNTENCLR1_EL0(X{64}(t));
    else
        Undefined();
    end;
