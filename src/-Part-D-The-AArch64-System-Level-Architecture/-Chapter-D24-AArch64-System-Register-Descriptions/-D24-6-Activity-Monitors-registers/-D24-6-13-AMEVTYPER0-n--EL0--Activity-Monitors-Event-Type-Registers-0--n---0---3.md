##### ​D24.6.13 AMEVTYPER0<n>_EL0, Activity
Monitors Event Type Registers 0, n = 0 - 3

##### D24.6.13 AMEVTYPER0\<n\>\_EL0, Activity Monitors Event Type Registers 0, n = 0 - 3

The AMEVTYPER0\<n\>\_EL0 characteristics are:

Purpose  
Provides information on the events that an architected activity monitor event counter <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-9-AMEVCNTR0-n--EL0--Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_aarch64_amevcntr0n_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-9-AMEVCNTR0-n--EL0--Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_aarch64_amevcntr0n_el0">AMEVCNTR0&lt;n&gt;_EL0</a> counts.

<!-- -->

Configuration  
AArch64 System register AMEVTYPER0\<n\>\_EL0 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-10-AMEVTYPER0-n---Activity-Monitors-Event-Type-Registers-0--n---0---3?lang=en#reg_aarch32_amevtyper0n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-10-AMEVTYPER0-n---Activity-Monitors-Event-Type-Registers-0--n---0---3?lang=en#reg_aarch32_amevtyper0n">AMEVTYPER0&lt;n&gt;[31:0]</a>.

AArch64 System register AMEVTYPER0\<n\>\_EL0 bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-22-AMEVTYPER0-n---Activity-Monitors-Event-Type-Registers-0--n---0---3?lang=en#reg_amu_amevtyper0n" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-22-AMEVTYPER0-n---Activity-Monitors-Event-Type-Registers-0--n---0---3?lang=en#reg_amu_amevtyper0n">AMEVTYPER0&lt;n&gt;[31:0]</a>.

This register is present only when FEAT_AMUv1 is implemented. Otherwise, direct accesses to AMEVTYPER0\<n\>\_EL0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
AMEVTYPER0\<n\>\_EL0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_amevtyper0_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a567?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a567" />

</div>

<span id="field_aarch64_amevtyper0_el0_fieldset_0_reserved">Bits \[63:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_amevtyper0_el0_fieldset_0_evtcount">evtCount, bits \[15:0\]</span>  
Event to count. The event number of the event that is counted by the architected activity monitor event counter <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-9-AMEVCNTR0-n--EL0--Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_aarch64_amevcntr0n_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-9-AMEVCNTR0-n--EL0--Activity-Monitors-Event-Counter-Registers-0--n---0---3?lang=en#reg_aarch64_amevcntr0n_el0">AMEVCNTR0&lt;n&gt;_EL0</a>. The value of this field is architecturally mandated for each architected counter.

The following table shows the mapping between required event numbers and the corresponding counters:

| **evtCount** | **Meaning**                 | **Applies when** |
|--------------|-----------------------------|------------------|
| `0x0011`     | Processor frequency cycles. | When n == 0      |
| `0x4004`     | Constant frequency cycles.  | When n == 1      |
| `0x0008`     | Instructions retired.       | When n == 2      |
| `0x4005`     | Memory stall cycles.        | When n == 3      |

Access to this field is RO.

###### Accessing AMEVTYPER0\<n\>\_EL0

If \<n\> is greater than or equal to the number of architected activity monitor event counters, reads and writes of AMEVTYPER0\<n\>\_EL0 are <span class="small">UNDEFINED</span>.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-3-AMCGCR-EL0--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_aarch64_amcgcr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-3-AMCGCR-EL0--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_aarch64_amcgcr_el0">AMCGCR_EL0</a>.CG0NC identifies the number of architected activity monitor event counters.

The register with index n is accessed using the encoding with index m, when n == m.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, AMEVTYPER0<m>_EL0 ; Where m = 0-3`

| **op0** | **op1** | **CRn**  | **CRm**       | **op2**  |
|---------|---------|----------|---------------|----------|
| `'11'`  | `'011'` | `'1101'` | `'011'::m[3]` | `m[2:0]` |

    let m:integer = UInt(CRm[0]::op2[2:0]);

    if !IsFeatureImplemented(FEAT_AMUv1) then
        Undefined();
    elsif m >= 4 then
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
            X{64}(t) = DirectReadAMEVTYPER0_EL0(m);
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
            X{64}(t) = DirectReadAMEVTYPER0_EL0(m);
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CPTR_EL3().TAM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadAMEVTYPER0_EL0(m);
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadAMEVTYPER0_EL0(m);
    end;
