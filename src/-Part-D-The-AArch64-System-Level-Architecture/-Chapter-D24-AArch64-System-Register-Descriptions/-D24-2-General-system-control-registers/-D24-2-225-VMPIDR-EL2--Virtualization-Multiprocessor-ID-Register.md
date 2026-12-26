##### ​D24.2.225
VMPIDR_EL2, Virtualization Multiprocessor ID Register

##### D24.2.225 VMPIDR_EL2, Virtualization Multiprocessor ID Register

The VMPIDR_EL2 characteristics are:

Purpose  
Holds the value of the Virtualization Multiprocessor ID. This is the value returned by EL1 reads of MPIDR_EL1, which in a multiprocessor system, provides an additional PE identification system.

<!-- -->

Configuration  
AArch64 System register VMPIDR_EL2 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-170-VMPIDR--Virtualization-Multiprocessor-ID-Register?lang=en#reg_aarch32_vmpidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-170-VMPIDR--Virtualization-Multiprocessor-ID-Register?lang=en#reg_aarch32_vmpidr">VMPIDR[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to VMPIDR_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented, reads of this register return the value of the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-139-MPIDR-EL1--Multiprocessor-Affinity-Register?lang=en#reg_aarch64_mpidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-139-MPIDR-EL1--Multiprocessor-Affinity-Register?lang=en#reg_aarch64_mpidr_el1">MPIDR_EL1</a> and writes to the register are ignored.

This register has no effect if EL2 is not enabled in the current Security state.

<!-- -->

Attributes  
VMPIDR_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_vmpidr_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a352?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a352" />

</div>

<span id="field_aarch64_vmpidr_el2_fieldset_0_reserved">Bits \[63:40\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_vmpidr_el2_fieldset_0_aff3">Aff3, bits \[39:32\]</span>  
Affinity level 3. See the description of VMPIDR_EL2.Aff0 for more information.

Aff3 is not supported in AArch32 state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch64_VMPIDR_EL2_fieldset_0_Reserved">Bit \[31\]</span>  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="field_aarch64_vmpidr_el2_fieldset_0_u">U, bit \[30\]</span>  
Indicates a Uniprocessor system, as distinct from PE 0 in a multiprocessor system.

| **U** | **Meaning**                                   |
|-------|-----------------------------------------------|
| `'0'` | Processor is part of a multiprocessor system. |
| `'1'` | Processor is part of a uniprocessor system.   |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bits \[29:25\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_vmpidr_el2_fieldset_0_mt">MT, bit \[24\]</span>  
Indicates whether the lowest level of affinity consists of logical PEs that are implemented using a multithreading type approach. See the description of VMPIDR_EL2.Aff0 for more information about affinity levels.

| **MT** | **Meaning**                                                             |
|--------|-------------------------------------------------------------------------|
| `'0'`  | Performance of PEs at the lowest affinity level is largely independent. |
| `'1'`  | Performance of PEs at the lowest affinity level is very interdependent. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_vmpidr_el2_fieldset_0_aff2">Aff2, bits \[23:16\]</span>  
Affinity level 2. See the description of VMPIDR_EL2.Aff0 for more information.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_vmpidr_el2_fieldset_0_aff1">Aff1, bits \[15:8\]</span>  
Affinity level 1. See the description of VMPIDR_EL2.Aff0 for more information.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_vmpidr_el2_fieldset_0_aff0">Aff0, bits \[7:0\]</span>  
Affinity level 0.

The value of the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-114-MPIDR--Multiprocessor-Affinity-Register?lang=en#reg_aarch32_mpidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-114-MPIDR--Multiprocessor-Affinity-Register?lang=en#reg_aarch32_mpidr">MPIDR</a>.{Aff2, Aff1, Aff0} or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-139-MPIDR-EL1--Multiprocessor-Affinity-Register?lang=en#reg_aarch64_mpidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-139-MPIDR-EL1--Multiprocessor-Affinity-Register?lang=en#reg_aarch64_mpidr_el1">MPIDR_EL1</a>.{Aff3, Aff2, Aff1, Aff0} set of fields of each PE must be unique within the system as a whole.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing VMPIDR_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, VMPIDR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0000'` | `'0000'` | `'101'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem(0x050);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadVMPIDR_EL2();
    elsif PSTATE.EL == EL3 then
        if !HaveEL(EL2) then
            X{64}(t) = DirectReadMPIDR_EL1();
        else
            X{64}(t) = DirectReadVMPIDR_EL2();
        end;
    end;

###### `MSR VMPIDR_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0000'` | `'0000'` | `'101'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem(0x050) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteVMPIDR_EL2(X{64}(t));
    elsif PSTATE.EL == EL3 then
        if !HaveEL(EL2) then
            return;
        else
            DirectWriteVMPIDR_EL2(X{64}(t));
        end;
    end;

###### `MRS <Xt>, MPIDR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0000'` | `'101'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        UnimplementedIDRegister();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_IDST) then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().MPIDR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() then
            X{64}(t) = DirectReadVMPIDR_EL2();
        else
            X{64}(t) = DirectReadMPIDR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadMPIDR_EL1();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadMPIDR_EL1();
    end;
