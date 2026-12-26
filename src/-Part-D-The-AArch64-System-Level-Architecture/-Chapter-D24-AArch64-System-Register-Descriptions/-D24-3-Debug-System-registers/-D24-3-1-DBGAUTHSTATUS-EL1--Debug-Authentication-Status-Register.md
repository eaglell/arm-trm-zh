##### ​D24.3.1 DBGAUTHSTATUS_EL1, Debug
Authentication Status Register

##### D24.3.1 DBGAUTHSTATUS_EL1, Debug Authentication Status Register

The DBGAUTHSTATUS_EL1 characteristics are:

Purpose  
Provides information about the state of the <span class="small">IMPLEMENTATION DEFINED</span> authentication interface for debug.

<!-- -->

Configuration  
AArch64 System register DBGAUTHSTATUS_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-1-DBGAUTHSTATUS--Debug-Authentication-Status-register?lang=en#reg_aarch32_dbgauthstatus" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-1-DBGAUTHSTATUS--Debug-Authentication-Status-register?lang=en#reg_aarch32_dbgauthstatus">DBGAUTHSTATUS[31:0]</a>.

AArch64 System register DBGAUTHSTATUS_EL1 bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1">DBGAUTHSTATUS_EL1[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DBGAUTHSTATUS_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
DBGAUTHSTATUS_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_dbgauthstatus_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1a1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1a1" />

</div>

<span id="field_aarch64_dbgauthstatus_el1_fieldset_0_reserved">Bits \[63:28\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_dbgauthstatus_el1_fieldset_0_rtnid">RTNID, bits \[27:26\]</span>  
Root non-invasive debug.

This field has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_aarch64_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_aarch64_dbgauthstatus_el1">DBGAUTHSTATUS_EL1</a>.RTID.

<!-- -->

<span id="field_aarch64_dbgauthstatus_el1_fieldset_0_rtid">RTID, bits \[25:24\]</span>  
Root invasive debug.

<table>
<thead>
<tr class="header">
<th><strong>RTID</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'00'</code></p></td>
<td><p>Not implemented.</p></td>
</tr>
<tr class="even">
<td><p><code>'10'</code></p></td>
<td><p>Implemented and disabled.</p>
<p><code>ExternalRootInvasiveDebugEnabled()</code> == FALSE.</p></td>
</tr>
<tr class="odd">
<td><p><code>'11'</code></p></td>
<td><p>Implemented and enabled.</p>
<p><code>ExternalRootInvasiveDebugEnabled()</code> == TRUE.</p></td>
</tr>
</tbody>
</table>

All other values are reserved.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is not implemented, the only permitted value is `'00'`.

<!-- -->

<span id="field_AArch64_DBGAUTHSTATUS_EL1_fieldset_0_Reserved">Bits \[23:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_dbgauthstatus_el1_fieldset_0_rlnid">RLNID, bits \[15:14\]</span>  
Realm non-invasive debug.

This field has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_aarch64_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_aarch64_dbgauthstatus_el1">DBGAUTHSTATUS_EL1</a>.RLID.

<!-- -->

<span id="field_aarch64_dbgauthstatus_el1_fieldset_0_rlid">RLID, bits \[13:12\]</span>  
Realm invasive debug.

<table>
<thead>
<tr class="header">
<th><strong>RLID</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'00'</code></p></td>
<td><p>Not implemented.</p></td>
</tr>
<tr class="even">
<td><p><code>'10'</code></p></td>
<td><p>Implemented and disabled.</p>
<p><code>ExternalRealmInvasiveDebugEnabled()</code> == FALSE.</p></td>
</tr>
<tr class="odd">
<td><p><code>'11'</code></p></td>
<td><p>Implemented and enabled.</p>
<p><code>ExternalRealmInvasiveDebugEnabled()</code> == TRUE.</p></td>
</tr>
</tbody>
</table>

All other values are reserved.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is not implemented, the only permitted value is `'00'`.

<!-- -->

Bits \[11:8\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_dbgauthstatus_el1_fieldset_0_snid">SNID, bits \[7:6\]</span>  
<span id="field_aarch64_dbgauthstatus_el1_fieldset_0_snid_snid">When FEAT_Debugv8p4 is implemented:</span>  
Secure non-invasive debug.

This field has the same value as DBGAUTHSTATUS_EL1.SID.

<span id="field_AArch64_DBGAUTHSTATUS_EL1_fieldset_0_SNID_SNID">Otherwise:</span>  
Secure non-invasive debug.

| **SNID** | **Meaning**                                                                   |
|----------|-------------------------------------------------------------------------------|
| `'00'`   | Secure state is not implemented.                                              |
| `'10'`   | Implemented and disabled. `ExternalSecureNoninvasiveDebugEnabled()` == FALSE. |
| `'11'`   | Implemented and enabled. `ExternalSecureNoninvasiveDebugEnabled()` == TRUE.   |

All other values are reserved.

<!-- -->

<span id="field_aarch64_dbgauthstatus_el1_fieldset_0_sid">SID, bits \[5:4\]</span>  
Secure invasive debug.

| **SID** | **Meaning**                                                                |
|---------|----------------------------------------------------------------------------|
| `'00'`  | Secure state is not implemented.                                           |
| `'10'`  | Implemented and disabled. `ExternalSecureInvasiveDebugEnabled()` == FALSE. |
| `'11'`  | Implemented and enabled. `ExternalSecureInvasiveDebugEnabled()` == TRUE.   |

All other values are reserved.

<!-- -->

<span id="fieldset_aarch64_dbgauthstatus_el1_fieldset_0_nsnid">NSNID, bits \[3:2\]</span>  
<span id="field_aarch64_dbgauthstatus_el1_fieldset_0_nsnid_nsnid">When FEAT_Debugv8p4 is implemented:</span>  
Non-secure non-invasive debug.

| **NSNID** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'00'`    | Non-secure state is not implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `'11'`    | Implemented and enabled. EL3 is implemented or the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.NS is 1. |

All other values are reserved.

<span id="field_AArch64_DBGAUTHSTATUS_EL1_fieldset_0_NSNID_NSNID">Otherwise:</span>  
Non-secure non-invasive debug.

| **NSNID** | **Meaning**                                                             |
|-----------|-------------------------------------------------------------------------|
| `'00'`    | Non-secure state is not implemented.                                    |
| `'10'`    | Implemented and disabled. `ExternalNoninvasiveDebugEnabled()` == FALSE. |
| `'11'`    | Implemented and enabled. `ExternalNoninvasiveDebugEnabled()` == TRUE.   |

All other values are reserved.

<!-- -->

<span id="field_aarch64_dbgauthstatus_el1_fieldset_0_nsid">NSID, bits \[1:0\]</span>  
Non-secure invasive debug.

| **NSID** | **Meaning**                                                          |
|----------|----------------------------------------------------------------------|
| `'00'`   | Non-secure state is not implemented.                                 |
| `'10'`   | Implemented and disabled. `ExternalInvasiveDebugEnabled()` == FALSE. |
| `'11'`   | Implemented and enabled. `ExternalInvasiveDebugEnabled()` == TRUE.   |

All other values are reserved.

###### Accessing DBGAUTHSTATUS_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, DBGAUTHSTATUS_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'000'` | `'0111'` | `'1110'` | `'110'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TDA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().DBGAUTHSTATUS_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().[TDE,TDA] != '00' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadDBGAUTHSTATUS_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadDBGAUTHSTATUS_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadDBGAUTHSTATUS_EL1();
    end;
