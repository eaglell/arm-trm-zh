##### ​D24.6.2
AMCG1IDR_EL0, Activity Monitors Counter Group 1 Identification
Register

##### D24.6.2 AMCG1IDR_EL0, Activity Monitors Counter Group 1 Identification Register

The AMCG1IDR_EL0 characteristics are:

Purpose  
Defines which auxiliary counters are implemented, and which of them have a corresponding virtual offset register, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-12-AMEVCNTVOFF1-n--EL2--Activity-Monitors-Event-Counter-Virtual-Offset-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntvoff1n_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-12-AMEVCNTVOFF1-n--EL2--Activity-Monitors-Event-Counter-Virtual-Offset-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntvoff1n_el2">AMEVCNTVOFF1&lt;n&gt;_EL2</a> implemented.

<!-- -->

Configuration  
This register is present only when FEAT_AMUv1p1 is implemented. Otherwise, direct accesses to AMCG1IDR_EL0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
AMCG1IDR_EL0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_amcg1idr_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abf6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abf6" />

</div>

<span id="field_aarch64_amcg1idr_el0_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_amcg1idr_el0_fieldset_0_amevcntoff1n_el2">AMEVCNTOFF1\<n\>\_EL2, bit \[n+16\], for n = 15 to 0</span>  
Indicates which implemented auxiliary counters have a corresponding virtual offset register, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-12-AMEVCNTVOFF1-n--EL2--Activity-Monitors-Event-Counter-Virtual-Offset-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntvoff1n_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-12-AMEVCNTVOFF1-n--EL2--Activity-Monitors-Event-Counter-Virtual-Offset-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntvoff1n_el2">AMEVCNTVOFF1&lt;n&gt;_EL2</a> implemented.

| **AMEVCNTOFF1\<n\>\_EL2** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`                     | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0">AMEVCNTR1&lt;n&gt;_EL0</a> does not have an offset, or is not implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `'1'`                     | The offset <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-12-AMEVCNTVOFF1-n--EL2--Activity-Monitors-Event-Counter-Virtual-Offset-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntvoff1n_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-12-AMEVCNTVOFF1-n--EL2--Activity-Monitors-Event-Counter-Virtual-Offset-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntvoff1n_el2">AMEVCNTVOFF1&lt;n&gt;_EL2</a> is implemented for <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0">AMEVCNTR1&lt;n&gt;_EL0</a>. |

<!-- -->

<span id="field_aarch64_amcg1idr_el0_fieldset_0_amevcntr1n_el0">AMEVCNTR1\<n\>\_EL0, bit \[n\], for n = 15 to 0</span>  
Indicates which auxiliary counters <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0">AMEVCNTR1&lt;n&gt;_EL0</a> are implemented.

| **AMEVCNTR1\<n\>\_EL0** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`                   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0">AMEVCNTR1&lt;n&gt;_EL0</a> is not implemented. |
| `'1'`                   | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-10-AMEVCNTR1-n--EL0--Activity-Monitors-Event-Counter-Registers-1--n---0---15?lang=en#reg_aarch64_amevcntr1n_el0">AMEVCNTR1&lt;n&gt;_EL0</a> is implemented.     |

###### Accessing AMCG1IDR_EL0

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, AMCG1IDR_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1101'` | `'0010'` | `'110'` |

    if !IsFeatureImplemented(FEAT_AMUv1p1) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && CPTR_EL3().TAM == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if AMUSERENR_EL0().EN == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() && CPTR_EL2().TAM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadAMCG1IDR_EL0();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && CPTR_EL2().TAM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadAMCG1IDR_EL0();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CPTR_EL3().TAM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadAMCG1IDR_EL0();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadAMCG1IDR_EL0();
    end;
