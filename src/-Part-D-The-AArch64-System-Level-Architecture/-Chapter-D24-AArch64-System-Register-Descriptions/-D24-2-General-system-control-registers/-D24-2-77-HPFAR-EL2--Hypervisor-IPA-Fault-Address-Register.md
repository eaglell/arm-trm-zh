##### ​D24.2.77
HPFAR_EL2, Hypervisor IPA Fault Address Register

##### D24.2.77 HPFAR_EL2, Hypervisor IPA Fault Address Register

The HPFAR_EL2 characteristics are:

Purpose  
Holds the faulting IPA for some aborts on a stage 2 translation taken to EL2 and GPC exceptions due to a fault on an access for a stage 2 translation.

<!-- -->

Configuration  
AArch64 System register HPFAR_EL2 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-71-HPFAR--Hyp-IPA-Fault-Address-Register?lang=en#reg_aarch32_hpfar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-71-HPFAR--Hyp-IPA-Fault-Address-Register?lang=en#reg_aarch32_hpfar">HPFAR[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to HPFAR_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

The HPFAR_EL2 is written for:

- A Translation fault, Access Flag fault, or Address Size fault on a stage 2 translation not on a stage 1 translation table walk.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_eaesr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_eaesr">FEAT_EAESR</a> is implemented, a stage 2 Permission fault not on a translation table walk.
- A Translation fault, Access Flag fault, Address Size fault, or Permission fault on stage 2 translation of an address accessed in a stage 1 translation table walk.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented, a Granule Protection Check fault in the second stage of translation.

For all other exceptions taken to EL2, this register is <span class="small">UNKNOWN</span>.

> #### Note
>
> The address held in this register is an address accessed by the instruction fetch or data access that caused the exception that gave rise to the Instruction Abort exception or Data Abort exception. It is the lower address that gave rise to the fault that is reported. Where different faults from different addresses arise from the same instruction, such as for an instruction that loads or stores an unaligned address that crosses a page boundary, the architecture does not prioritize which fault is reported.

<!-- -->

Attributes  
HPFAR_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_hpfar_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a491?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a491" />

</div>

Execution at EL1 or EL0 makes HPFAR_EL2 become <span class="small">UNKNOWN</span>.

<span id="fieldset_aarch64_hpfar_el2_fieldset_0_ns">NS, bit \[63\]</span>  
<span id="field_aarch64_hpfar_el2_fieldset_0_ns_ns">When FEAT_SEL2 is implemented:</span>  
Faulting IPA address space.

| **NS** | **Meaning**                                    |
|--------|------------------------------------------------|
| `'0'`  | Faulting IPA is from the Secure IPA space.     |
| `'1'`  | Faulting IPA is from the Non-secure IPA space. |

For Data Abort exceptions or Instruction Abort exceptions taken to Non-secure EL2:

- This field is <span class="small">RES0</span>.
- The address is from the Non-secure IPA space.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented, for Data Abort exceptions or Instruction Abort exceptions taken to Realm EL2:

- This field is <span class="small">RES0</span>.
- The address is from the Realm IPA space.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_hpfar_el2_fieldset_0_ns_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_hpfar_el2_fieldset_0_reserved">Bits \[62:48\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_hpfar_el2_fieldset_0_fipa">FIPA, bits \[47:4\]</span>  
<span id="fieldset_aarch64_hpfar_el2_fieldset_0_fipa_fieldset_0">FIPA encoding when FEAT_D128 is implemented</span>  
<div id="aarch64_hpfar_el2_fieldset_0_fipa_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a2e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a2e" />

</div>

<span id="field_aarch64_hpfar_el2_fieldset_0_fipa_fieldset_0_fipa">FIPA, bits \[43:0\]</span>  
Bits \[55:12\] of the Faulting Intermediate Physical Address.

For implementations with fewer than 55 physical address bits, the corresponding upper bits in this field are <span class="small">RES0</span>.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_mops" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_mops">FEAT_MOPS</a> is implemented, the value presented in FIPA on a synchronous exception that set the HPFAR_EL2 from any of the Memory Copy and Memory Set instructions is within the address range of the current stage 2 translation granule, aligned to the size of the current stage 2 translation granule, of the address that generated the Data abort. In this case, bits\[(n-1):0\] of the value are <span class="small">UNKNOWN</span>, where 2<sup>n</sup> is the current stage 2 translation granule size in bytes.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_hpfar_el2_fieldset_0_fipa_fieldset_1">FIPA encoding when FEAT_LPA is implemented and FEAT_D128 is not implemented</span>  
<div id="aarch64_hpfar_el2_fieldset_0_fipa_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b14e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b14e" />

</div>

<span id="field_aarch64_hpfar_el2_fieldset_0_fipa_fieldset_1_reserved">Bits \[43:40\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_hpfar_el2_fieldset_0_fipa_fieldset_1_fipa">FIPA, bits \[39:0\]</span>  
Bits \[51:12\] of the Faulting Intermediate Physical Address.

For implementations with fewer than 52 physical address bits, the corresponding upper bits in this field are <span class="small">RES0</span>.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_mops" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_mops">FEAT_MOPS</a> is implemented, the value presented in FIPA on a synchronous exception that set the HPFAR_EL2 from any of the Memory Copy and Memory Set instructions is within the address range of the current stage 2 translation granule, aligned to the size of the current stage 2 translation granule, of the address that generated the Data abort. In this case, bits\[(n-1):0\] of the value are <span class="small">UNKNOWN</span>, where 2<sup>n</sup> is the current stage 2 translation granule size in bytes.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_hpfar_el2_fieldset_0_fipa_fieldset_2">FIPA encoding when FEAT_LPA is not implemented</span>  
<div id="aarch64_hpfar_el2_fieldset_0_fipa_fieldset_2_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b53?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b53" />

</div>

<span id="field_aarch64_hpfar_el2_fieldset_0_fipa_fieldset_2_reserved">Bits \[43:36\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_hpfar_el2_fieldset_0_fipa_fieldset_2_fipa">FIPA, bits \[35:0\]</span>  
Bits\[47:12\] Faulting Intermediate Physical Address.

For implementations with fewer than 48 physical address bits, the corresponding upper bits in this field are <span class="small">RES0</span>.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_mops" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_mops">FEAT_MOPS</a> is implemented, the value presented in FIPA on a synchronous exception that set the HPFAR_EL2 from any of the Memory Copy and Memory Set instructions is within the address range of the current stage 2 translation granule, aligned to the size of the current stage 2 translation granule, of the address that generated the Data abort. In this case, bits\[(n-1):0\] of the value are <span class="small">UNKNOWN</span>, where 2<sup>n</sup> is the current stage 2 translation granule size in bytes.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch64_HPFAR_EL2_fieldset_0_Reserved">Bits \[3:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing HPFAR_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, HPFAR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0110'` | `'0000'` | `'100'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadHPFAR_EL2();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadHPFAR_EL2();
    end;

###### `MSR HPFAR_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0110'` | `'0000'` | `'100'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteHPFAR_EL2(X{64}(t));
    elsif PSTATE.EL == EL3 then
        DirectWriteHPFAR_EL2(X{64}(t));
    end;
