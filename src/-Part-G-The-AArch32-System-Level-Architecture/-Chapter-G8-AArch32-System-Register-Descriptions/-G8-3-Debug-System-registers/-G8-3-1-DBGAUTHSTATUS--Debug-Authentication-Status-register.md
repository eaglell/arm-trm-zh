##### ​G8.3.1
DBGAUTHSTATUS, Debug Authentication Status register

##### G8.3.1 DBGAUTHSTATUS, Debug Authentication Status register

The DBGAUTHSTATUS characteristics are:

Purpose  
Provides information about the state of the <span class="small">IMPLEMENTATION DEFINED</span> authentication interface for debug.

<!-- -->

Configuration  
AArch32 System register DBGAUTHSTATUS bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_aarch64_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_aarch64_dbgauthstatus_el1">DBGAUTHSTATUS_EL1[31:0]</a>.

AArch32 System register DBGAUTHSTATUS bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1">DBGAUTHSTATUS_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DBGAUTHSTATUS are <span class="small">UNDEFINED</span>.

This register is required in all implementations.

<!-- -->

Attributes  
DBGAUTHSTATUS is a 32-bit register.

###### Field descriptions

<div id="aarch32_dbgauthstatus_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a6a1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a6a1" />

</div>

<span id="field_aarch32_dbgauthstatus_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_dbgauthstatus_fieldset_0_snid">SNID, bits \[7:6\]</span>  
<span id="field_aarch32_dbgauthstatus_fieldset_0_snid_snid">When FEAT_Debugv8p4 is implemented:</span>  
Secure Non-Invasive Debug.

This field has the same value as DBGAUTHSTATUS.SID.

<span id="field_AArch32_DBGAUTHSTATUS_fieldset_0_SNID_SNID">Otherwise:</span>  
Secure Non-Invasive Debug.

| **SNID** | **Meaning**                                                                   |
|----------|-------------------------------------------------------------------------------|
| `'00'`   | Secure state is not implemented.                                              |
| `'10'`   | Implemented and disabled. `ExternalSecureNoninvasiveDebugEnabled()` == FALSE. |
| `'11'`   | Implemented and enabled. `ExternalSecureNoninvasiveDebugEnabled()` == TRUE.   |

All other values are reserved.

<!-- -->

<span id="field_aarch32_dbgauthstatus_fieldset_0_sid">SID, bits \[5:4\]</span>  
Secure Invasive Debug.

| **SID** | **Meaning**                                                                |
|---------|----------------------------------------------------------------------------|
| `'00'`  | Secure state is not implemented.                                           |
| `'10'`  | Implemented and disabled. `ExternalSecureInvasiveDebugEnabled()` == FALSE. |
| `'11'`  | Implemented and enabled. `ExternalSecureInvasiveDebugEnabled()` == TRUE.   |

All other values are reserved.

<!-- -->

<span id="fieldset_aarch32_dbgauthstatus_fieldset_0_nsnid">NSNID, bits \[3:2\]</span>  
<span id="field_aarch32_dbgauthstatus_fieldset_0_nsnid_nsnid">When FEAT_Debugv8p4 is implemented:</span>  
Non-secure Non-invasive debug.

| **NSNID** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'00'`    | Non-secure state is not implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `'11'`    | Implemented and enabled. EL3 is implemented or the Effective value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr">SCR</a>.NS is 1. |

All other values are reserved.

<span id="field_AArch32_DBGAUTHSTATUS_fieldset_0_NSNID_NSNID">Otherwise:</span>  
Non-secure Non-Invasive Debug.

| **NSNID** | **Meaning**                                                             |
|-----------|-------------------------------------------------------------------------|
| `'00'`    | Non-secure state is not implemented.                                    |
| `'10'`    | Implemented and disabled. `ExternalNoninvasiveDebugEnabled()` == FALSE. |
| `'11'`    | Implemented and enabled. `ExternalNoninvasiveDebugEnabled()` == TRUE.   |

All other values are reserved.

<!-- -->

<span id="field_aarch32_dbgauthstatus_fieldset_0_nsid">NSID, bits \[1:0\]</span>  
Non-secure Invasive Debug.

| **NSID** | **Meaning**                                                          |
|----------|----------------------------------------------------------------------|
| `'00'`   | Non-secure state is not implemented.                                 |
| `'10'`   | Implemented and disabled. `ExternalInvasiveDebugEnabled()` == FALSE. |
| `'11'`   | Implemented and enabled. `ExternalInvasiveDebugEnabled()` == TRUE.   |

All other values are reserved.

###### Accessing DBGAUTHSTATUS

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'000'`  | `'0111'` | `'1110'` | `'110'`  |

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
            R(t) = DirectReadDBGAUTHSTATUS();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            R(t) = DirectReadDBGAUTHSTATUS();
        end;
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadDBGAUTHSTATUS();
    end;
