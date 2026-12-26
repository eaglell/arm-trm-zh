##### ​D24.2.65
HDBSSBR_EL2, Hardware Dirty State Tracking Structure Base
Register

##### D24.2.65 HDBSSBR_EL2, Hardware Dirty State Tracking Structure Base Register

The HDBSSBR_EL2 characteristics are:

Purpose  
Control register for HDBSS base address.

<!-- -->

Configuration  
This register is present only when FEAT_HDBSS is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to HDBSSBR_EL2 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
HDBSSBR_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_hdbssbr_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e47?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e47" />

</div>

<span id="field_aarch64_hdbssbr_el2_fieldset_0_reserved">Bits \[63:56\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_hdbssbr_el2_fieldset_0_baddr">BADDR, bits \[55:12\]</span>  
HDBSS base address, bits \[55:12\].

- Bits \[55:12\] of the base address are the value of this field.
- Bits \[11:0\] of the base address are 0.

Bits of this field above the implemented physical address size, indicated in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.PARange, are <span class="small">RES0</span>.

Based on the value of the SZ field of this register, for encodings of the SZ field greater than 4KB, bits \[(SZ+12-1):12\] of this field are <span class="small">RES0</span> such that the base address of the HDBSS is aligned to its size.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch64_HDBSSBR_EL2_fieldset_0_Reserved">Bits \[11:4\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_hdbssbr_el2_fieldset_0_sz">SZ, bits \[3:0\]</span>  
Size of the HDBSS.

| **SZ**   | **Meaning** |
|----------|-------------|
| `'0000'` | 4KB         |
| `'0001'` | 8KB         |
| `'0010'` | 16KB        |
| `'0011'` | 32KB        |
| `'0100'` | 64KB        |
| `'0101'` | 128KB       |
| `'0110'` | 256KB       |
| `'0111'` | 512KB       |
| `'1000'` | 1MB         |
| `'1001'` | 2MB         |

All other values are reserved.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing HDBSSBR_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, HDBSSBR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0010'` | `'0011'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_HDBSS) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().HDBSSEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem(0x2E0);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().HDBSSEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadHDBSSBR_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadHDBSSBR_EL2();
    end;

###### `MSR HDBSSBR_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0010'` | `'0011'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_HDBSS) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().HDBSSEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem(0x2E0) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().HDBSSEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteHDBSSBR_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteHDBSSBR_EL2(X{64}(t));
    end;
