##### ​D24.2.208
TLBIDIDR_EL1, TLBI Domains Identification Register (EL1)

##### D24.2.208 TLBIDIDR_EL1, TLBI Domains Identification Register (EL1)

The TLBIDIDR_EL1 characteristics are:

Purpose  
Provides information on how many bits of the TLBID field are implemented for `TLBI *IS` and `TLBI *OS` instructions.

<!-- -->

Configuration  
This register is present only when FEAT_TLBID is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to TLBIDIDR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TLBIDIDR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_tlbididr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa2b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa2b" />

</div>

<span id="field_aarch64_tlbididr_el1_fieldset_0_reserved">Bits \[63:45\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_tlbididr_el1_fieldset_0_nvos">NVOS, bits \[44:40\]</span>  
Number of bits of Virtual TLBI Domain supported for Outer Shareable TLBI instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NVOS**           | **Meaning**                                             |
|--------------------|---------------------------------------------------------|
| `'00000'`          | There are no Virtual TLBI Domain Outer shareable bits.  |
| `'00001'..'00101'` | The number of Virtual TLBI Domain Outer shareable bits. |

The permitted values of this field depend on the value of NOS, as follows:

- If NOS is 0, NVOS is 0.

- If NOS is between 1 and 8, NVOS is between 0 and 5.

- If NOS is between 9 and 16, NVOS is between 0 and 4.

Access to this field is RO.

<!-- -->

<span id="field_AArch64_TLBIDIDR_EL1_fieldset_0_Reserved">Bits \[39:37\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_tlbididr_el1_fieldset_0_nos">NOS, bits \[36:32\]</span>  
Number of bits of TLBI Domain supported for Outer Shareable TLBI instructions.

Values greater than 16 are reserved.

The value of this field additionally determines the width of the VTLBIDOS\<n\>\_EL2.TD\<m\> fields, as follows:

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NOS**            | **Meaning**                                                       |
|--------------------|-------------------------------------------------------------------|
| `'00000'`          | The VTLBIDOS\<n\>\_EL2 registers are not implemented.             |
| `'00001'..'01000'` | Each TD\<m\> field is 8 bits wide. NVOS is between 0 and 5.       |
| `'01001'..'10000'` | Each TD\<m\> field is 16 bits wide. NVOS must be between 0 and 4. |

Access to this field is RO.

<!-- -->

Bits \[31:13\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_tlbididr_el1_fieldset_0_nvis">NVIS, bits \[12:8\]</span>  
Number of bits of Virtual TLBI Domain supported for Inner Shareable TLBI instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NVIS**           | **Meaning**                                             |
|--------------------|---------------------------------------------------------|
| `'00000'`          | There are no Virtual TLBI Domain Inner shareable bits.  |
| `'00001'..'00101'` | The number of Virtual TLBI Domain Inner shareable bits. |

The permitted values of this field depend on the value of NIS, as follows:

- If NIS is 0, NVIS is 0.

- If NIS is between 1 and 8, NVIS is between 0 and 5.

- If NIS is between 9 and 16, NVIS is between 0 and 4.

Access to this field is RO.

<!-- -->

Bits \[7:5\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_tlbididr_el1_fieldset_0_nis">NIS, bits \[4:0\]</span>  
Number of bits of TLBI Domain supported for Inner Shareable TLBI instructions.

Values greater than 16 are reserved.

The value of this field additionally determines the width of the VTLBID\<n\>\_EL2.TD\<m\> fields, as follows:

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NIS**            | **Meaning**                                                  |
|--------------------|--------------------------------------------------------------|
| `'00000'`          | The VTLBID\<n\>\_EL2 registers are not implemented.          |
| `'00001'..'01000'` | Each TD\<m\> field is 8 bits wide. NVIS is between 0 and 5.  |
| `'01001'..'10000'` | Each TD\<m\> field is 16 bits wide. NVIS is between 0 and 4. |

Access to this field is RO.

###### Accessing TLBIDIDR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TLBIDIDR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0100'` | `'110'` |

    if !(IsFeatureImplemented(FEAT_TLBID) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().VTLBIDEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HFGRTR2_EL2().nTLBIDIDR_EL1 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().VTLBIDEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadTLBIDIDR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().VTLBIDEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadTLBIDIDR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadTLBIDIDR_EL1();
    end;
