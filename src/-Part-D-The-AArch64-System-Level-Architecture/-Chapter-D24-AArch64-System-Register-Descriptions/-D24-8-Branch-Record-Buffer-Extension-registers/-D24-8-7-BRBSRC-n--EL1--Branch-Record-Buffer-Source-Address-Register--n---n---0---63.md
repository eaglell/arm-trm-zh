##### ​D24.8.7
BRBSRC<n>_EL1, Branch Record Buffer Source Address Register
<n>, n = 0 - 63

##### D24.8.7 BRBSRC\<n\>\_EL1, Branch Record Buffer Source Address Register \<n\>, n = 0 - 63

The BRBSRC\<n\>\_EL1 characteristics are:

Purpose  
The source address of Branch record n.

<!-- -->

Configuration  
This register is present only when FEAT_BRBE is implemented. Otherwise, direct accesses to BRBSRC\<n\>\_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
BRBSRC\<n\>\_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_brbsrc_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a0db?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a0db" />

</div>

<span id="field_aarch64_brbsrc_el1_fieldset_0_address">ADDRESS, bits \[63:0\]</span>  
Source virtual address of the Branch record.

When an indirect write occurs with a value with ADDRESS bits \[63:P\] indicating an invalid address, an <span class="small">UNKNOWN</span> value which indicates an invalid address is written to bits \[63:P\].

An invalid address is:

- For an address in a translation regime with 2 VA ranges, with bits \[63:P\] not all zeros or all ones.
- For an address in a translation regime with a single VA range, with bits \[63:P\] not all zeros.

P is defined as:

- 56, when FEAT_LVA3 is implemented.
- 52, when FEAT_LVA is implemented.
- 48, otherwise.

The value in bits \[P-1:0\] is the value written.

When an indirect write occurs with a value with ADDRESS bits \[63:P\] indicating a valid address, the written value is written to bits \[63:0\], and a read of the register returns the written value.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is <span class="small">RES0</span> if any of the following are true:
  - BRBINF\<n\>\_EL1.VALID == `'00'`.
  - BRBINF\<n\>\_EL1.VALID == `'01'`.
- Otherwise, access to this field is RO.

###### Accessing BRBSRC\<n\>\_EL1

BRBSRC\<n\>\_EL1 is <span class="small">RES0</span> if n \>= <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-4-BRBIDR0-EL1--Branch-Record-Buffer-ID0-Register?lang=en#reg_aarch64_brbidr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-4-BRBIDR0-EL1--Branch-Record-Buffer-ID0-Register?lang=en#reg_aarch64_brbidr0_el1">BRBIDR0_EL1</a>.NUMREC.

The register with index n is accessed using the encoding with index m, when n == m + (<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-3-BRBFCR-EL1--Branch-Record-Buffer-Function-Control-Register?lang=en#reg_aarch64_brbfcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-3-BRBFCR-EL1--Branch-Record-Buffer-Function-Control-Register?lang=en#reg_aarch64_brbfcr_el1">BRBFCR_EL1</a>.BANK × 32).

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, BRBSRC<m>_EL1 ; Where m = 0-31`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2**      |
|---------|---------|----------|----------|--------------|
| `'10'`  | `'001'` | `'1000'` | `m[3:0]` | `m[4]::'01'` |

    let m:integer = UInt(op2[2]::CRm[3:0]);

    if !IsFeatureImplemented(FEAT_BRBE) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().SBRBE != '11' && SCR_EL3().NS == '0' then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().SBRBE IN {'x0'} && SCR_EL3().NS == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().nBRBDATA == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && MDCR_EL3().SBRBE != '11' && SCR_EL3().NS == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && MDCR_EL3().SBRBE IN {'x0'} && SCR_EL3().NS == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif m + (UInt(BRBFCR_EL1().BANK) * 32) >= NUM_BRBE_RECORDS then
            X{64}(t) = Zeros{64};
        else
            X{64}(t) = DirectReadBRBSRC_EL1(m + (UInt(BRBFCR_EL1().BANK) * 32));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && MDCR_EL3().SBRBE != '11' && SCR_EL3().NS == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && MDCR_EL3().SBRBE IN {'x0'} && SCR_EL3().NS == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif m + (UInt(BRBFCR_EL1().BANK) * 32) >= NUM_BRBE_RECORDS then
            X{64}(t) = Zeros{64};
        else
            X{64}(t) = DirectReadBRBSRC_EL1(m + (UInt(BRBFCR_EL1().BANK) * 32));
        end;
    elsif PSTATE.EL == EL3 then
        if m + (UInt(BRBFCR_EL1().BANK) * 32) >= NUM_BRBE_RECORDS then
            X{64}(t) = Zeros{64};
        else
            X{64}(t) = DirectReadBRBSRC_EL1(m + (UInt(BRBFCR_EL1().BANK) * 32));
        end;
    end;
