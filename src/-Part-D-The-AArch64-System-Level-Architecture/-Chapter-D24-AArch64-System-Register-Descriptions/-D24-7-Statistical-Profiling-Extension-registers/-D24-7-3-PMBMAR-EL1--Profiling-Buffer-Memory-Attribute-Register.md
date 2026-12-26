##### ​D24.7.3
PMBMAR_EL1, Profiling Buffer Memory Attribute Register

##### D24.7.3 PMBMAR_EL1, Profiling Buffer Memory Attribute Register

The PMBMAR_EL1 characteristics are:

Purpose  
Controls Statistical Profiling Unit accesses to memory.

Configures some of the memory attributes of writes performed by the Statistical Profiling Unit.

<!-- -->

Configuration  
This register is present only when FEAT_SPE_nVM is implemented. Otherwise, direct accesses to PMBMAR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
PMBMAR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_pmbmar_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1e4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1e4" />

</div>

<span id="field_aarch64_pmbmar_el1_fieldset_0_reserved">Bits \[63:10\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_pmbmar_el1_fieldset_0_sh">SH, bits \[9:8\]</span>  
Profiling Buffer stage 1 shareability domain. Defines the shareability domain for Normal memory used by the Profiling Buffer.

| **SH** | **Meaning**      |
|--------|------------------|
| `'00'` | Non-shareable.   |
| `'10'` | Outer Shareable. |
| `'11'` | Inner Shareable. |

All other values are reserved.

If the Profiling Buffer pointers specify virtual addresses, the memory attributes are defined by the translation tables and this field is ignored.

This field is ignored when PMBMAR_EL1.Attr specifies any of the following memory types:

- Any Device memory type.
- Normal memory, Inner Non-cacheable, Outer Non-cacheable.

All Device and Normal Inner Non-cacheable Outer Non-cacheable memory regions are always treated as Outer Shareable.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_pmbmar_el1_fieldset_0_attr">Attr, bits \[7:0\]</span>  
Profiling Buffer stage 1 memory type and attributes. Defines the memory type and, for Normal memory, the cacheability attributes, for memory addressed by the Profiling Buffer.

The encoding of this field is the same as that of a <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mair_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mair_elx">MAIR_ELx</a>.Attr\<n\> field, as follows:

| Attr         |                                                                       | Meaning                                                                                                                                                                                                                                     |
|--------------|-----------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ‘0000dd00’   |                                                                       | Device memory. See encoding of ‘dd’ for the type of Device memory.                                                                                                                                                                          |
| ‘0000dd01’   |                                                                       | If FEAT_XS is implemented: Device memory with the XS attribute set to 0. See encoding of ‘dd’ for the type of Device memory. Otherwise, <span class="small">UNPREDICTABLE</span>.                                                           |
| ‘0000dd1x’   |                                                                       | <span class="small">UNPREDICTABLE</span>.                                                                                                                                                                                                   |
| ‘ooooiiii’   | where oooo != 0000 and iiii != 0000                                   | Normal memory. See encoding of ‘oooo’ and ‘iiii’ for the type of Normal memory.                                                                                                                                                             |
| `'01000000'` |                                                                       | If FEAT_XS is implemented: Normal Inner Non-cacheable, Outer Non-cacheable memory with the XS attribute set to 0. Otherwise, <span class="small">UNPREDICTABLE</span>.                                                                      |
| `'10100000'` |                                                                       | If FEAT_XS is implemented: Normal Inner Write-through Cacheable, Outer Write-through Cacheable, Read-Allocate, No-Write Allocate, Non-transient memory with the XS attribute set to 0. Otherwise, <span class="small">UNPREDICTABLE</span>. |
| `'11110000'` |                                                                       | If FEAT_MTE2 is implemented: Tagged Normal Inner Write-Back, Outer Write-Back, Read-Allocate, Write-Allocate Non-transient memory. Otherwise, <span class="small">UNPREDICTABLE</span>.                                                     |
| `'xxxx0000'` | where xxxx != 0000 and xxxx != 0100 and xxxx != 1010 and xxxx != 1111 | <span class="small">UNPREDICTABLE</span>.                                                                                                                                                                                                   |

`dd` is encoded as follows:

| ‘dd’   | Meaning               |
|--------|-----------------------|
| `'00'` | Device-nGnRnE memory. |
| `'01'` | Device-nGnRE memory.  |
| `'10'` | Device-nGRE memory.   |
| `'11'` | Device-GRE memory.    |

`oooo` is encoded as follows:

| ‘oooo’   |                | Meaning                                           |
|----------|----------------|---------------------------------------------------|
| `'0000'` |                | See encoding of Attr.                             |
| ‘00RW’   | where RW != 00 | Normal memory, Outer Write-Through Transient.     |
| `'0100'` |                | Normal memory, Outer Non-cacheable.               |
| ‘01RW’   | where RW != 00 | Normal memory, Outer Write-Back Transient.        |
| ‘10RW’   |                | Normal memory, Outer Write-Through Non-transient. |
| ‘11RW’   |                | Normal memory, Outer Write-Back Non-transient.    |

`R` encodes the Outer Read-Allocate policy and `W` encodes the Outer Write-Allocate policy.

`iiii` is encoded as follows:

| ‘iiii’   |                | Meaning                                           |
|----------|----------------|---------------------------------------------------|
| `'0000'` |                | See encoding of Attr.                             |
| ‘00RW’   | where RW != 00 | Normal memory, Inner Write-Through Transient.     |
| `'0100'` |                | Normal memory, Inner Non-cacheable.               |
| ‘01RW’   | where RW != 00 | Normal memory, Inner Write-Back Transient.        |
| ‘10RW’   |                | Normal memory, Inner Write-Through Non-transient. |
| ‘11RW’   |                | Normal memory, Inner Write-Back Non-transient.    |

`R` encodes the Inner Read-Allocate policy and `W` encodes the Inner Write-Allocate policy.

In `oooo` and `iiii`, `R` and `W` are encoded as follows:

| ‘R’ or ‘W’ | Meaning      |
|------------|--------------|
| `'0'`      | No Allocate. |
| `'1'`      | Allocate.    |

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_xs">FEAT_XS</a> is implemented, stage 1 Inner Write-Back Cacheable, Outer Write-Back Cacheable memory types have the XS attribute set to 0.

If the Profiling Buffer pointers specify virtual addresses, the memory attributes are defined by the translation tables and this field is ignored.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing PMBMAR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, PMBMAR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1001'` | `'1010'` | `'101'` |

    if !IsFeatureImplemented(FEAT_SPE_nVM) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().EnPMS4 == '0' then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSPBTrap() then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGRTR2_EL2().nPMBMAR_EL1 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().E2PB IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().EnPMS4 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadPMBMAR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && MDCR_EL3().EnPMS4 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadPMBMAR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadPMBMAR_EL1();
    end;

###### `MSR PMBMAR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1001'` | `'1010'` | `'101'` |

    if !IsFeatureImplemented(FEAT_SPE_nVM) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().EnPMS4 == '0' then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSPBTrap() then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGWTR2_EL2().nPMBMAR_EL1 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && MDCR_EL2().E2PB IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().EnPMS4 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWritePMBMAR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && MDCR_EL3().EnPMS4 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWritePMBMAR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWritePMBMAR_EL1(X{64}(t));
    end;
