##### ​D24.2.152
PIR_EL3, Permission Indirection Register 3 (EL3)

##### D24.2.152 PIR_EL3, Permission Indirection Register 3 (EL3)

The PIR_EL3 characteristics are:

Purpose  
Stage 1 Permission Indirection Register for privileged access of the EL3 translation regime.

<!-- -->

Configuration  
This register is present only when FEAT_S1PIE is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PIR_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
PIR_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_pir_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a1ed?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a1ed" />

</div>

<span id="field_aarch64_pir_el3_fieldset_0_permm">Perm\<m\>, bits \[4m+3:4m\], for m = 15 to 0</span>  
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

Unless otherwise specified, the WXN control is not applied.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing PIR_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, PIR_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1010'` | `'0010'` | `'011'` |

    if !(IsFeatureImplemented(FEAT_S1PIE) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadPIR_EL3();
    end;

###### `MSR PIR_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1010'` | `'0010'` | `'011'` |

    if !(IsFeatureImplemented(FEAT_S1PIE) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().PIR_EL3 == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            DirectWritePIR_EL3(X{64}(t));
        end;
    end;
