##### ​G8.3.8
DBGDEVID, Debug Device ID register 0

##### G8.3.8 DBGDEVID, Debug Device ID register 0

The DBGDEVID characteristics are:

Purpose  
Adds to the information given by the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-11-DBGDIDR--Debug-ID-Register?lang=en#reg_aarch32_dbgdidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-11-DBGDIDR--Debug-ID-Register?lang=en#reg_aarch32_dbgdidr">DBGDIDR</a> by describing other features of the debug implementation.

<!-- -->

Configuration  
This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DBGDEVID are <span class="small">UNDEFINED</span>.

This register is required in all implementations.

<!-- -->

Attributes  
DBGDEVID is a 32-bit register.

###### Field descriptions

<div id="aarch32_dbgdevid_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a383?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a383" />

</div>

<span id="field_aarch32_dbgdevid_fieldset_0_cidmask">CIDMask, bits \[31:28\]</span>  
Indicates the level of support for the Context ID matching breakpoint masking capability.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CIDMask** | **Meaning**                            |
|-------------|----------------------------------------|
| `'0000'`    | Context ID masking is not implemented. |
| `'0001'`    | Context ID masking is implemented.     |

All other values are reserved. The value of this for Armv8 is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_dbgdevid_fieldset_0_auxregs">AuxRegs, bits \[27:24\]</span>  
Indicates support for Auxiliary registers.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **AuxRegs** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`    | None supported.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `'0001'`    | Support for External Debug Auxiliary Control Register, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-11-EDACR--External-Debug-Auxiliary-Control-Register?lang=en#reg_ext_edacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-11-EDACR--External-Debug-Auxiliary-Control-Register?lang=en#reg_ext_edacr">EDACR</a>. |

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_dbgdevid_fieldset_0_doublelock">DoubleLock, bits \[23:20\]</span>  
OS Double Lock implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **DoubleLock** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`       | OS Double Lock is not implemented. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-20-DBGOSDLR--Debug-OS-Double-Lock-Register?lang=en#reg_aarch32_dbgosdlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-20-DBGOSDLR--Debug-OS-Double-Lock-Register?lang=en#reg_aarch32_dbgosdlr">DBGOSDLR</a> is RAZ/WI. |
| `'0001'`       | OS Double Lock is implemented. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-20-DBGOSDLR--Debug-OS-Double-Lock-Register?lang=en#reg_aarch32_dbgosdlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-20-DBGOSDLR--Debug-OS-Double-Lock-Register?lang=en#reg_aarch32_dbgosdlr">DBGOSDLR</a> is RW.         |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_doublelock" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_doublelock">FEAT_DoubleLock</a> implements the functionality identified by the value `'0001'`.

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_dbgdevid_fieldset_0_virtextns">VirtExtns, bits \[19:16\]</span>  
Indicates whether EL2 is implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **VirtExtns** | **Meaning**             |
|---------------|-------------------------|
| `'0000'`      | EL2 is not implemented. |
| `'0001'`      | EL2 is implemented.     |

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_dbgdevid_fieldset_0_vectorcatch">VectorCatch, bits \[15:12\]</span>  
Defines the form of Vector Catch exception implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **VectorCatch** | **Meaning**                                            |
|-----------------|--------------------------------------------------------|
| `'0000'`        | Address matching Vector Catch exception implemented.   |
| `'0001'`        | Exception matching Vector Catch exception implemented. |

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_dbgdevid_fieldset_0_bpaddrmask">BPAddrMask, bits \[11:8\]</span>  
Indicates the level of support for the instruction address matching breakpoint masking capability.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **BPAddrMask** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`       | Breakpoint address masking might be implemented. If not implemented, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-2-DBGBCR-n---Debug-Breakpoint-Control-Registers--n---0---15?lang=en#reg_aarch32_dbgbcrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-2-DBGBCR-n---Debug-Breakpoint-Control-Registers--n---0---15?lang=en#reg_aarch32_dbgbcrn">DBGBCR&lt;n&gt;</a>\[28:24\] is RAZ/WI.    |
| `'0001'`       | Breakpoint address masking is implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `'1111'`       | Breakpoint address masking is not implemented. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-2-DBGBCR-n---Debug-Breakpoint-Control-Registers--n---0---15?lang=en#reg_aarch32_dbgbcrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-2-DBGBCR-n---Debug-Breakpoint-Control-Registers--n---0---15?lang=en#reg_aarch32_dbgbcrn">DBGBCR&lt;n&gt;</a>\[28:24\] is <span class="small">RES0</span>. |

All other values are reserved. The value of this for Armv8 is `'1111'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_dbgdevid_fieldset_0_wpaddrmask">WPAddrMask, bits \[7:4\]</span>  
Indicates the level of support for the data address matching watchpoint masking capability.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **WPAddrMask** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`       | Watchpoint address masking might be implemented. If not implemented, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-26-DBGWCR-n---Debug-Watchpoint-Control-Registers--n---0---15?lang=en#reg_aarch32_dbgwcrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-26-DBGWCR-n---Debug-Watchpoint-Control-Registers--n---0---15?lang=en#reg_aarch32_dbgwcrn">DBGWCR&lt;n&gt;</a>.MASK (Address mask) is RAZ/WI.    |
| `'0001'`       | Watchpoint address masking is implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `'1111'`       | Watchpoint address masking is not implemented. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-26-DBGWCR-n---Debug-Watchpoint-Control-Registers--n---0---15?lang=en#reg_aarch32_dbgwcrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-26-DBGWCR-n---Debug-Watchpoint-Control-Registers--n---0---15?lang=en#reg_aarch32_dbgwcrn">DBGWCR&lt;n&gt;</a>.MASK (Address mask) is <span class="small">RES0</span>. |

All other values are reserved. The value of this for Armv8 is `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_dbgdevid_fieldset_0_pcsample">PCSample, bits \[3:0\]</span>  
Indicates the level of PC Sample-based Profiling support using external debug registers.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **PCSample** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`     | PC Sample-based Profiling Extension is not implemented in the external debug registers space.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `'0010'`     | Only <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr">EDPCSR</a> and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-16-EDCIDSR--External-Debug-Context-ID-Sample-Register?lang=en#reg_ext_edcidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-16-EDCIDSR--External-Debug-Context-ID-Sample-Register?lang=en#reg_ext_edcidsr">EDCIDSR</a> are implemented. This option is only permitted if EL3 and EL2 are not implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `'0011'`     | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-35-EDPCSR--External-Debug-Program-Counter-Sample-Register?lang=en#reg_ext_edpcsr">EDPCSR</a>, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-16-EDCIDSR--External-Debug-Context-ID-Sample-Register?lang=en#reg_ext_edcidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-16-EDCIDSR--External-Debug-Context-ID-Sample-Register?lang=en#reg_ext_edcidsr">EDCIDSR</a>, and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr">EDVIDSR</a> are implemented. |

All other values are reserved.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_pcsrv8p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_pcsrv8p2">FEAT_PCSRv8p2</a> is implemented, the only permitted value is `'0000'`.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_pcsrv8p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_pcsrv8p2">FEAT_PCSRv8p2</a> implements the PC Sample-based Profiling Extension in the Performance Monitors register space, as indicated by the value of <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-27-PMDEVID--Performance-Monitors-Device-ID-register?lang=en#reg_pmu_pmdevid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-27-PMDEVID--Performance-Monitors-Device-ID-register?lang=en#reg_pmu_pmdevid">PMDEVID</a>.PCSample.

Access to this field is RO.

###### Accessing DBGDEVID

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'000'`  | `'0111'` | `'0010'` | `'111'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDA] != '00' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDA] != '00' then
            AArch32_TakeHypTrapException(0x05);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            R(t) = DirectReadDBGDEVID();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            R(t) = DirectReadDBGDEVID();
        end;
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadDBGDEVID();
    end;
