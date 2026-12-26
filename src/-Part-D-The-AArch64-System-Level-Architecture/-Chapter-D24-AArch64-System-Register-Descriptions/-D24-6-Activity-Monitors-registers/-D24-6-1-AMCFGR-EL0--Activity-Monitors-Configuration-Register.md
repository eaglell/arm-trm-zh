##### ​D24.6.1
AMCFGR_EL0, Activity Monitors Configuration Register

##### D24.6.1 AMCFGR_EL0, Activity Monitors Configuration Register

The AMCFGR_EL0 characteristics are:

Purpose  
Global configuration register for the activity monitors.

Provides information on supported features, the number of counter groups implemented, the total number of activity monitor event counters implemented, and the size of the counters. AMCFGR_EL0 is applicable to both the architected and the auxiliary counter groups.

<!-- -->

Configuration  
AArch64 System register AMCFGR_EL0 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-1-AMCFGR--Activity-Monitors-Configuration-Register?lang=en#reg_aarch32_amcfgr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers/-G8-5-1-AMCFGR--Activity-Monitors-Configuration-Register?lang=en#reg_aarch32_amcfgr">AMCFGR[31:0]</a>.

AArch64 System register AMCFGR_EL0 bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-1-AMCFGR--Activity-Monitors-Configuration-Register?lang=en#reg_amu_amcfgr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-1-AMCFGR--Activity-Monitors-Configuration-Register?lang=en#reg_amu_amcfgr">AMCFGR[31:0]</a> when FEAT_AMU_EXT32 is implemented.

AArch64 System register AMCFGR_EL0 bits \[63:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-1-AMCFGR--Activity-Monitors-Configuration-Register?lang=en#reg_amu_amcfgr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-1-AMCFGR--Activity-Monitors-Configuration-Register?lang=en#reg_amu_amcfgr">AMCFGR[63:0]</a> when FEAT_AMU_EXT64 is implemented.

This register is present only when FEAT_AMUv1 is implemented. Otherwise, direct accesses to AMCFGR_EL0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
AMCFGR_EL0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_amcfgr_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa9b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa9b" />

</div>

<span id="field_aarch64_amcfgr_el0_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_amcfgr_el0_fieldset_0_ncg">NCG, bits \[31:28\]</span>  
Defines the number of counter groups implemented, minus one.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NCG**  | **Meaning**                     |
|----------|---------------------------------|
| `'0000'` | One counter group implemented.  |
| `'0001'` | Two counter groups implemented. |

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="field_AArch64_AMCFGR_EL0_fieldset_0_Reserved">Bits \[27:25\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_amcfgr_el0_fieldset_0_hdbg">HDBG, bit \[24\]</span>  
Halt-on-debug supported.

This feature must be supported, and so this bit is 1.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **HDBG** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-8-AMCR-EL0--Activity-Monitors-Control-Register?lang=en#reg_aarch64_amcr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-8-AMCR-EL0--Activity-Monitors-Control-Register?lang=en#reg_aarch64_amcr_el0">AMCR_EL0</a>.HDBG is <span class="small">RES0</span>. |
| `'1'`    | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-8-AMCR-EL0--Activity-Monitors-Control-Register?lang=en#reg_aarch64_amcr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-8-AMCR-EL0--Activity-Monitors-Control-Register?lang=en#reg_aarch64_amcr_el0">AMCR_EL0</a>.HDBG is read/write.                      |

Access to this field is RO.

<!-- -->

Bits \[23:14\]  
Reserved, RAZ.

<!-- -->

<span id="field_aarch64_amcfgr_el0_fieldset_0_size">SIZE, bits \[13:8\]</span>  
Defines the size of the activity monitor event counters, minus one.

The counters are 64-bit, so the value of this field is `'111111'`.

This field is used by software to determine the spacing of the counters in the memory-map. The counters are at doubleword-aligned addresses.

Reads as `'111111'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_amcfgr_el0_fieldset_0_n">N, bits \[7:0\]</span>  
Defines the number of activity monitor event counters implemented in all groups.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_amuv1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_amuv1p1">FEAT_AMUv1p1</a> is not implemented, the value of N is one less than the sum of <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-2-AMCGCR--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_amu_amcgcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-2-AMCGCR--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_amu_amcgcr">AMCGCR</a>.CG1NC and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-2-AMCGCR--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_amu_amcgcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-2-AMCGCR--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_amu_amcgcr">AMCGCR</a>.CG0NC.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_amuv1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_amuv1p1">FEAT_AMUv1p1</a> is implemented, then bits \[15:0\] of AMCG1IDR_EL0 define which auxiliary counters are implemented. The value of N is one less than the sum of <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-2-AMCGCR--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_amu_amcgcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions/-I5-5-2-AMCGCR--Activity-Monitors-Counter-Group-Configuration-Register?lang=en#reg_amu_amcgcr">AMCGCR</a>.CG0NC and the number of auxiliary counters implemented.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing AMCFGR_EL0

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, AMCFGR_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1101'` | `'0010'` | `'001'` |

    if !IsFeatureImplemented(FEAT_AMUv1) then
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
            X{64}(t) = DirectReadAMCFGR_EL0();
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
            X{64}(t) = DirectReadAMCFGR_EL0();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CPTR_EL3().TAM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadAMCFGR_EL0();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadAMCFGR_EL0();
    end;
