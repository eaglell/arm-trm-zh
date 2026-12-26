##### ​D24.8.5
BRBINF<n>_EL1, Branch Record Buffer Information Register
<n>, n = 0 - 63

##### D24.8.5 BRBINF\<n\>\_EL1, Branch Record Buffer Information Register \<n\>, n = 0 - 63

The BRBINF\<n\>\_EL1 characteristics are:

Purpose  
The information for Branch record n.

<!-- -->

Configuration  
This register is present only when FEAT_BRBE is implemented. Otherwise, direct accesses to BRBINF\<n\>\_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
BRBINF\<n\>\_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_brbinf_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a346?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a346" />

</div>

<span id="field_aarch64_brbinf_el1_fieldset_0_reserved">Bits \[63:47\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_brbinf_el1_fieldset_0_ccu">CCU, bit \[46\]</span>  
The number of PE clock cycles since the last Branch record entry is not known.

| **CCU** | **Meaning**                                                                                                    |
|---------|----------------------------------------------------------------------------------------------------------------|
| `'0'`   | Indicates that the number of PE clock cycles since the last Branch record is indicated by BRBINF\<n\>\_EL1.CC. |
| `'1'`   | Indicates that the number of PE clock cycles since the last Branch record is not known.                        |

The value in this field is only valid when BRBINF\<n\>\_EL1.VALID != `'00'`.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When BRBINF\<n\>\_EL1.VALID == `'00'`, access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RO.

<!-- -->

<span id="field_aarch64_brbinf_el1_fieldset_0_cc">CC, bits \[45:32\]</span>  
The number of PE clock cycles since the last Branch record entry.

The format of this field uses a mantissa and exponent to express the cycle count value, as follows:

- CC bits\[7:0\] indicate the mantissa M.
- CC bits\[13:8\] indicate the exponent E.

The cycle count is expressed using the following function:

`if IsZero(E) then UInt(M) else UInt('1'::M::Zeros{UInt(E)-1})`

If required, the cycle count is rounded to a multiple of 2<sup>(E-1)</sup> towards zero before being encoded.

A value of all ones in both the mantissa and exponent indicates the cycle count value exceeded the size of the cycle counter.

The value in this field is only valid when BRBINF\<n\>\_EL1.VALID != `'00'`.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is <span class="small">RES0</span> if any of the following are true:
  - BRBINF\<n\>\_EL1.CCU == `'1'`.
  - BRBINF\<n\>\_EL1.VALID == `'00'`.
- Otherwise, access to this field is RO.

<!-- -->

<span id="field_AArch64_BRBINF_EL1_fieldset_0_Reserved">Bits \[31:14\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_brbinf_el1_fieldset_0_type">TYPE, bits \[13:8\]</span>  
Branch type.

| **TYPE**   | **Meaning**                                                                                |
|------------|--------------------------------------------------------------------------------------------|
| `'000000'` | Unconditional direct branch, excluding Branch with link.                                   |
| `'000001'` | Indirect branch, excluding Branch with link, Return from subroutine, and Exception return. |
| `'000010'` | Direct Branch with link.                                                                   |
| `'000011'` | Indirect Branch with link.                                                                 |
| `'000101'` | Return from subroutine.                                                                    |
| `'000111'` | Exception return.                                                                          |
| `'001000'` | Conditional direct branch.                                                                 |
| `'100001'` | Debug halt.                                                                                |
| `'100010'` | Call.                                                                                      |
| `'100011'` | Trap.                                                                                      |
| `'100100'` | SError.                                                                                    |
| `'100110'` | Instruction debug.                                                                         |
| `'100111'` | Data debug.                                                                                |
| `'101010'` | Alignment.                                                                                 |
| `'101011'` | Inst Fault.                                                                                |
| `'101100'` | Data Fault.                                                                                |
| `'101110'` | IRQ.                                                                                       |
| `'101111'` | FIQ.                                                                                       |
| `'110000'` | <span class="small">IMPLEMENTATION DEFINED</span> exception to EL3.                        |
| `'111001'` | Debug State Exit.                                                                          |

All other values are reserved.

The value in this field is only valid when BRBINF\<n\>\_EL1.VALID != `'00'`.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When BRBINF\<n\>\_EL1.VALID == `'00'`, access to this field is <span class="small">RES0</span>.
- Otherwise, access to this field is RO.

<!-- -->

<span id="field_aarch64_brbinf_el1_fieldset_0_el">EL, bits \[7:6\]</span>  
The Exception level at the target address.

| **EL** | **Meaning** | **Applies when**                  |
|--------|-------------|-----------------------------------|
| `'00'` | EL0.        |                                   |
| `'01'` | EL1.        |                                   |
| `'10'` | EL2.        |                                   |
| `'11'` | EL3.        | When FEAT_BRBEv1p1 is implemented |

The value in this field is only valid when BRBINF\<n\>\_EL1.VALID == `'11'` or BRBINF\<n\>\_EL1.VALID == `'01'`.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is <span class="small">RES0</span> if any of the following are true:
  - BRBINF\<n\>\_EL1.VALID == `'00'`.
  - BRBINF\<n\>\_EL1.VALID == `'10'`.
- Otherwise, access to this field is RO.

<!-- -->

<span id="field_aarch64_brbinf_el1_fieldset_0_mpred">MPRED, bit \[5\]</span>  
Branch mispredict.

| **MPRED** | **Meaning**                                                                      |
|-----------|----------------------------------------------------------------------------------|
| `'0'`     | Branch was correctly predicted or the result of the prediction was not captured. |
| `'1'`     | Branch was incorrectly predicted.                                                |

The value in this field is only valid when BRBINF\<n\>\_EL1.VALID == `'11'` or BRBINF\<n\>\_EL1.VALID == `'10'`.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is <span class="small">RES0</span> if any of the following are true:
  - BRBINF\<n\>\_EL1.VALID == `'00'`.
  - BRBINF\<n\>\_EL1.VALID == `'01'`.
  - BRBINF\<n\>\_EL1.TYPE\[5\] == `'1'`.
- Otherwise, access to this field is RO.

<!-- -->

Bits \[4:2\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_brbinf_el1_fieldset_0_valid">VALID, bits \[1:0\]</span>  
The Branch record is valid.

<table>
<thead>
<tr class="header">
<th><strong>VALID</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'00'</code></p></td>
<td><p>This Branch record is not valid.</p>
<p>The values of following fields are not valid:</p>
<ul>
<li><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-9-BRBTGT-n--EL1--Branch-Record-Buffer-Target-Address-Register--n---n---0---63?lang=en#reg_aarch64_brbtgtn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-9-BRBTGT-n--EL1--Branch-Record-Buffer-Target-Address-Register--n---n---0---63?lang=en#reg_aarch64_brbtgtn_el1">BRBTGT&lt;n&gt;_EL1</a>.ADDRESS.</li>
<li><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-7-BRBSRC-n--EL1--Branch-Record-Buffer-Source-Address-Register--n---n---0---63?lang=en#reg_aarch64_brbsrcn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-7-BRBSRC-n--EL1--Branch-Record-Buffer-Source-Address-Register--n---n---0---63?lang=en#reg_aarch64_brbsrcn_el1">BRBSRC&lt;n&gt;_EL1</a>.ADDRESS.</li>
<li>BRBINF&lt;n&gt;_EL1.MPRED.</li>
<li>BRBINF&lt;n&gt;_EL1.EL.</li>
<li>BRBINF&lt;n&gt;_EL1.TYPE.</li>
<li>BRBINF&lt;n&gt;_EL1.CC.</li>
<li>BRBINF&lt;n&gt;_EL1.CCU.</li>
</ul></td>
</tr>
<tr class="even">
<td><p><code>'01'</code></p></td>
<td><p>This Branch record is valid.</p>
<p>The values of following fields are not valid:</p>
<ul>
<li><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-7-BRBSRC-n--EL1--Branch-Record-Buffer-Source-Address-Register--n---n---0---63?lang=en#reg_aarch64_brbsrcn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-7-BRBSRC-n--EL1--Branch-Record-Buffer-Source-Address-Register--n---n---0---63?lang=en#reg_aarch64_brbsrcn_el1">BRBSRC&lt;n&gt;_EL1</a>.ADDRESS.</li>
<li>BRBINF&lt;n&gt;_EL1.MPRED.</li>
</ul></td>
</tr>
<tr class="odd">
<td><p><code>'10'</code></p></td>
<td><p>This Branch record is valid.</p>
<p>The values of following fields are not valid:</p>
<ul>
<li><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-9-BRBTGT-n--EL1--Branch-Record-Buffer-Target-Address-Register--n---n---0---63?lang=en#reg_aarch64_brbtgtn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-9-BRBTGT-n--EL1--Branch-Record-Buffer-Target-Address-Register--n---n---0---63?lang=en#reg_aarch64_brbtgtn_el1">BRBTGT&lt;n&gt;_EL1</a>.ADDRESS.</li>
<li>BRBINF&lt;n&gt;_EL1.EL.</li>
</ul></td>
</tr>
<tr class="even">
<td><p><code>'11'</code></p></td>
<td><p>This Branch record is valid.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing BRBINF\<n\>\_EL1

BRBINF\<n\>\_EL1 reads-as-zero if n \>= <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-4-BRBIDR0-EL1--Branch-Record-Buffer-ID0-Register?lang=en#reg_aarch64_brbidr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-4-BRBIDR0-EL1--Branch-Record-Buffer-ID0-Register?lang=en#reg_aarch64_brbidr0_el1">BRBIDR0_EL1</a>.NUMREC.

The register with index n is accessed using the encoding with index m, when n == m + (<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-3-BRBFCR-EL1--Branch-Record-Buffer-Function-Control-Register?lang=en#reg_aarch64_brbfcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-8-Branch-Record-Buffer-Extension-registers/-D24-8-3-BRBFCR-EL1--Branch-Record-Buffer-Function-Control-Register?lang=en#reg_aarch64_brbfcr_el1">BRBFCR_EL1</a>.BANK × 32).

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, BRBINF<m>_EL1 ; Where m = 0-31`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2**      |
|---------|---------|----------|----------|--------------|
| `'10'`  | `'001'` | `'1000'` | `m[3:0]` | `m[4]::'00'` |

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
            X{64}(t) = DirectReadBRBINF_EL1(m + (UInt(BRBFCR_EL1().BANK) * 32));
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
            X{64}(t) = DirectReadBRBINF_EL1(m + (UInt(BRBFCR_EL1().BANK) * 32));
        end;
    elsif PSTATE.EL == EL3 then
        if m + (UInt(BRBFCR_EL1().BANK) * 32) >= NUM_BRBE_RECORDS then
            X{64}(t) = Zeros{64};
        else
            X{64}(t) = DirectReadBRBINF_EL1(m + (UInt(BRBFCR_EL1().BANK) * 32));
        end;
    end;
