##### ​D24.2.173
SCR2_EL3, Secure Configuration Register

##### D24.2.173 SCR2_EL3, Secure Configuration Register

The SCR2_EL3 characteristics are:

Purpose  
Defines the configuration of the current Security state.

<!-- -->

Configuration  
This register is present only when FEAT_SCR2 is implemented, EL3 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to SCR2_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
SCR2_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_scr2_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ead?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ead" />

</div>

<span id="field_aarch64_scr2_el3_fieldset_0_reserved">Bits \[63:3\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_scr2_el3_fieldset_0_srmask2en">SRMASK2En, bit \[2\]</span>  
<span id="field_aarch64_scr2_el3_fieldset_0_srmask2en_srmask2en">When FEAT_SRMASK2 is implemented:</span>  
Enables access to the following registers:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-62-HCRMASK-EL2--Hypervisor-Configuration-Masking-Register?lang=en#reg_aarch64_hcrmask_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-62-HCRMASK-EL2--Hypervisor-Configuration-Masking-Register?lang=en#reg_aarch64_hcrmask_el2">HCRMASK_EL2</a>.
- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-64-HCRXMASK-EL2--Extended-Hypervisor-Configuration-Masking-Register?lang=en#reg_aarch64_hcrxmask_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-64-HCRXMASK-EL2--Extended-Hypervisor-Configuration-Masking-Register?lang=en#reg_aarch64_hcrxmask_el2">HCRXMASK_EL2</a>.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_nv3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_nv3">FEAT_NV3</a> is implemented, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-145-NVHCRX-EL2--Nested-Virtual-Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-145-NVHCRX-EL2--Nested-Virtual-Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcrx_el2">NVHCRX_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-144-NVHCRMASK-EL2--Nested-Virtual-Hypervisor-Configuration-Masking-Register?lang=en#reg_aarch64_nvhcrmask_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-144-NVHCRMASK-EL2--Nested-Virtual-Hypervisor-Configuration-Masking-Register?lang=en#reg_aarch64_nvhcrmask_el2">NVHCRMASK_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-146-NVHCRXMASK-EL2--Nested-Virtual-Extended-Hypervisor-Configuration-Masking-Register?lang=en#reg_aarch64_nvhcrxmask_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-146-NVHCRXMASK-EL2--Nested-Virtual-Extended-Hypervisor-Configuration-Masking-Register?lang=en#reg_aarch64_nvhcrxmask_el2">NVHCRXMASK_EL2</a>.

| **SRMASK2En** | **Meaning**                                                 |
|---------------|-------------------------------------------------------------|
| `'0'`         | EL2 accesses to the specified registers are trapped to EL3. |
| `'1'`         | No accesses are trapped by this mechanism.                  |

Traps are reported using EC syndrome value `0x18`.

When EL3 is not implemented, the Effective value of this field is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<span id="field_aarch64_scr2_el3_fieldset_0_srmask2en_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_scr2_el3_fieldset_0_nv3en">NV3En, bit \[1\]</span>  
<span id="field_aarch64_scr2_el3_fieldset_0_nv3en_nv3en">When FEAT_NV3 is implemented:</span>  
Enables access to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a> register at EL2.

| **NV3En** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | EL2 accesses to the specified register is trapped to EL3. The Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>.NVTGE is 0. |
| `'1'`     | No accesses are trapped by this mechanism.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |

Access to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-143-NVHCR-EL2--Nested-Virtual-Hypervisor-Configuration-Register?lang=en#reg_aarch64_nvhcr_el2">NVHCR_EL2</a> is trapped to EL3 and reported using EC syndrome value `0x18`.

When EL3 is not implemented, the Effective value of this field is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<span id="field_aarch64_scr2_el3_fieldset_0_nv3en_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_scr2_el3_fieldset_0_fdit">FDIT, bit \[0\]</span>  
<span id="field_aarch64_scr2_el3_fieldset_0_fdit_fdit">When FEAT_FDIT is implemented:</span>  
Enforce data-independent timing for execution at EL2, EL1 and EL0.

| **FDIT** | **Meaning**                                                        |
|----------|--------------------------------------------------------------------|
| `'0'`    | This control does not affect data-independent timing of execution. |
| `'1'`    | Data-independent timing of execution is enforced.                  |

When EL3 is not implemented, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<span id="field_aarch64_scr2_el3_fieldset_0_fdit_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing SCR2_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SCR2_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0001'` | `'0010'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_SCR2) && HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadSCR2_EL3();
    end;

###### `MSR SCR2_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0001'` | `'0010'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_SCR2) && HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        DirectWriteSCR2_EL3(X{64}(t));
    end;
