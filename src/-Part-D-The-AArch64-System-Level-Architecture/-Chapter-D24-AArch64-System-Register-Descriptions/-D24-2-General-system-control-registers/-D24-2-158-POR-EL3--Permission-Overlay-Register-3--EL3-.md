##### ​D24.2.158
POR_EL3, Permission Overlay Register 3 (EL3)

##### D24.2.158 POR_EL3, Permission Overlay Register 3 (EL3)

The POR_EL3 characteristics are:

Purpose  
Stage 1 Permission Overlay Register for privileged access of the EL3 translation regime.

<!-- -->

Configuration  
This register is present only when FEAT_S1POE is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to POR_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
POR_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_por_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b31d?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b31d" />

</div>

<span id="field_aarch64_por_el3_fieldset_0_permm">Perm\<m\>, bits \[4m+3:4m\], for m = 15 to 0</span>  
Perm Represents stage 1 Overlay Permissions.

| **Perm\<m\>** | **Meaning**                     |
|---------------|---------------------------------|
| `'0000'`      | No access.                      |
| `'0001'`      | Read.                           |
| `'0010'`      | Execute.                        |
| `'0011'`      | Read, Execute.                  |
| `'0100'`      | Write.                          |
| `'0101'`      | Write, Read.                    |
| `'0110'`      | Write, Execute.                 |
| `'0111'`      | Read, Write, Execute.           |
| `'1xxx'`      | Reserved - treated as No access |

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_d128" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_d128">FEAT_D128</a> is implemented and VMSAv9-128 is in use, then fields Perm\[8\] to Perm\[15\] are used for POIndex values 8 to 15.

Otherwise, the fields Perm\[8\] to Perm\[15\] are <span class="small">RES0</span>.

This field is not permitted to be cached in a TLB.

When stage 1 Overlay mechanism is disabled, this register is ignored.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing POR_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, POR_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1010'` | `'0010'` | `'100'` |

    if !(IsFeatureImplemented(FEAT_S1POE) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadPOR_EL3();
    end;

###### `MSR POR_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1010'` | `'0010'` | `'100'` |

    if !(IsFeatureImplemented(FEAT_S1POE) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        DirectWritePOR_EL3(X{64}(t));
    end;
