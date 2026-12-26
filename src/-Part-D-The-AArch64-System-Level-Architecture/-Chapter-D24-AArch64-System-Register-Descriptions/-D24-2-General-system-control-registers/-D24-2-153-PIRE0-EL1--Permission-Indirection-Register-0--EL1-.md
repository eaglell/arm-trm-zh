##### ​D24.2.153
PIRE0_EL1, Permission Indirection Register 0 (EL1)

##### D24.2.153 PIRE0_EL1, Permission Indirection Register 0 (EL1)

The PIRE0_EL1 characteristics are:

Purpose  
Stage 1 Permission Indirection Register for unprivileged access of the EL1&0 translation regime.

<!-- -->

Configuration  
This register is present only when FEAT_S1PIE is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PIRE0_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
PIRE0_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_pire0_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7d8?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7d8" />

</div>

<span id="field_aarch64_pire0_el1_fieldset_0_permm">Perm\<m\>, bits \[4m+3:4m\], for m = 15 to 0</span>  
Represents stage 1 Base Permissions.

<table>
<thead>
<tr class="header">
<th><strong>Perm&lt;m&gt;</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>No access. Overlay applied.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>Read. Overlay applied.</p></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>Execute. Overlay applied.</p></td>
</tr>
<tr class="even">
<td><p><code>'0011'</code></p></td>
<td><p>Read and Execute. Overlay applied.</p></td>
</tr>
<tr class="odd">
<td><p><code>'0100'</code></p></td>
<td><p>Reserved. Treated as No access. Overlay applied.</p></td>
</tr>
<tr class="even">
<td><p><code>'0101'</code></p></td>
<td><p>Read and Write. Overlay applied.</p></td>
</tr>
<tr class="odd">
<td><p><code>'0110'</code></p></td>
<td><p>Read, Write, and Execute. Overlay applied. WXN control applied.</p></td>
</tr>
<tr class="even">
<td><p><code>'0111'</code></p></td>
<td><p>Read, Write, and Execute. Overlay applied.</p></td>
</tr>
<tr class="odd">
<td><p><code>'1000'</code></p></td>
<td><p>Read. Overlay not applied.</p></td>
</tr>
<tr class="even">
<td><p><code>'1001'</code></p></td>
<td><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_gcs">FEAT_GCS</a> is implemented:</p>
<p>Read, GCS Read, and GCS Write. Overlay not applied.</p>
<p>Otherwise:</p>
<p>Reserved. Treated as No access. Overlay not applied.</p></td>
</tr>
<tr class="odd">
<td><p><code>'1010'</code></p></td>
<td><p>Read and Execute. Overlay not applied.</p></td>
</tr>
<tr class="even">
<td><p><code>'1011'</code></p></td>
<td><p>Reserved. Treated as No access. Overlay not applied.</p></td>
</tr>
<tr class="odd">
<td><p><code>'1100'</code></p></td>
<td><p>Read and Write. Overlay not applied.</p></td>
</tr>
<tr class="even">
<td><p><code>'1101'</code></p></td>
<td><p>Reserved. Treated as No access. Overlay not applied.</p></td>
</tr>
<tr class="odd">
<td><p><code>'1110'</code></p></td>
<td><p>Read, Write, and Execute. Overlay not applied.</p></td>
</tr>
<tr class="even">
<td><p><code>'1111'</code></p></td>
<td><p>Reserved. Treated as No access. Overlay not applied.</p></td>
</tr>
</tbody>
</table>

This field is permitted to be cached in a TLB.

When stage 1 Indirect Permission mechanism is disabled, this register is ignored.

If the Effective value of HCR_EL2.{NV, NV1} is {1, 1}, the Effective value of this field is `'0000'`.

Unless otherwise specified, the WXN control is not applied.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing PIRE0_EL1

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, without explicit synchronization, accesses from EL3 using the accessor name `PIRE0_EL1` or `PIRE0_EL12` are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, PIRE0_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0010'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_S1PIE) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().PIEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TRVM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().nPIRE0_EL1 == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().PIEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            X{64}(t) = NVMem(0x290);
        else
            X{64}(t) = DirectReadPIRE0_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().PIEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif ELIsInHost(EL2) then
            X{64}(t) = DirectReadPIRE0_EL2();
        else
            X{64}(t) = DirectReadPIRE0_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadPIRE0_EL1();
    end;

###### `MSR PIRE0_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0010'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_S1PIE) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().PIEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TVM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().nPIRE0_EL1 == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().PIEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            NVMem(0x290) = X{64}(t);
        else
            DirectWritePIRE0_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().PIEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif ELIsInHost(EL2) then
            DirectWritePIRE0_EL2(X{64}(t));
        else
            DirectWritePIRE0_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWritePIRE0_EL1(X{64}(t));
    end;

###### `When FEAT_VHE is implemented MRS <Xt>, PIRE0_EL12`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'1010'` | `'0010'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_S1PIE) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_VHE) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().PIEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '101' then
            X{64}(t) = NVMem(0x290);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            if HaveEL(EL3) && SCR_EL3().PIEn == '0' then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x18);
                end;
            else
                X{64}(t) = DirectReadPIRE0_EL1();
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            X{64}(t) = DirectReadPIRE0_EL1();
        else
            Undefined();
        end;
    end;

###### `When FEAT_VHE is implemented MSR PIRE0_EL12, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'1010'` | `'0010'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_S1PIE) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_VHE) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().PIEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '101' then
            NVMem(0x290) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            if HaveEL(EL3) && SCR_EL3().PIEn == '0' then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x18);
                end;
            else
                DirectWritePIRE0_EL1(X{64}(t));
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            DirectWritePIRE0_EL1(X{64}(t));
        else
            Undefined();
        end;
    end;
