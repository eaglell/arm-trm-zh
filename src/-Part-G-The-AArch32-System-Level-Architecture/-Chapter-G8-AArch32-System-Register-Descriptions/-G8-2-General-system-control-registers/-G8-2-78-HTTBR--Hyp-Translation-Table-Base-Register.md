##### ​G8.2.78
HTTBR, Hyp Translation Table Base Register

##### G8.2.78 HTTBR, Hyp Translation Table Base Register

The HTTBR characteristics are:

Purpose  
Holds the base address of the translation table for the initial lookup for stage 1 of an address translation in the EL2 translation regime, and other information for this translation regime.

<!-- -->

Configuration  
AArch32 System register HTTBR bits \[47:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-216-TTBR0-EL2--Translation-Table-Base-Register-0--EL2-?lang=en#reg_aarch64_ttbr0_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-216-TTBR0-EL2--Translation-Table-Base-Register-0--EL2-?lang=en#reg_aarch64_ttbr0_el2">TTBR0_EL2[47:0]</a>.

This register is present only when FEAT_AA32EL2 is implemented. Otherwise, direct accesses to HTTBR are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
HTTBR is a 64-bit register.

###### Field descriptions

<div id="aarch32_httbr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a3a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a3a" />

</div>

<span id="field_aarch32_httbr_fieldset_0_reserved">Bits \[63:48\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_httbr_fieldset_0_baddr">BADDR, bits \[47:1\]</span>  
Translation table base address, bits\[47:x\], Bits \[x-1:1\] are <span class="small">RES0</span>, with the additional requirement that if bits\[x-1:3\] are not all zero, this is a misaligned translation table base address, with effects that are <span class="small">CONSTRAINED UNPREDICTABLE</span>, and must be one of the following:

- Register bits \[x-1:3\] are treated as if all the bits are zero. The value read back from these bits is either the value written or zero.
- The result of the calculation of an address for a translation table walk using this register can be corrupted in those bits that are nonzero.

x is determined from the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-76-HTCR--Hyp-Translation-Control-Register?lang=en#reg_aarch32_htcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-76-HTCR--Hyp-Translation-Control-Register?lang=en#reg_aarch32_htcr">HTCR</a>.T0SZ as follows:

- If <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-76-HTCR--Hyp-Translation-Control-Register?lang=en#reg_aarch32_htcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-76-HTCR--Hyp-Translation-Control-Register?lang=en#reg_aarch32_htcr">HTCR</a>.T0SZ is 0 or 1, x = 5 - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-76-HTCR--Hyp-Translation-Control-Register?lang=en#reg_aarch32_htcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-76-HTCR--Hyp-Translation-Control-Register?lang=en#reg_aarch32_htcr">HTCR</a>.T0SZ.
- If <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-76-HTCR--Hyp-Translation-Control-Register?lang=en#reg_aarch32_htcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-76-HTCR--Hyp-Translation-Control-Register?lang=en#reg_aarch32_htcr">HTCR</a>.T0SZ is greater than 1, x = 14 - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-76-HTCR--Hyp-Translation-Control-Register?lang=en#reg_aarch32_htcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-76-HTCR--Hyp-Translation-Control-Register?lang=en#reg_aarch32_htcr">HTCR</a>.T0SZ.

If bits\[47:40\] of the translation table base address are not zero, an Address size fault is generated.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch32_httbr_fieldset_0_cnp">CnP, bit \[0\]</span>  
<span id="field_aarch32_httbr_fieldset_0_cnp_cnp">When FEAT_TTCNP is implemented:</span>  
Common not Private. This bit indicates whether each entry that is pointed to by HTTBR is a member of a common set that can be used by every PE in the Inner Shareable domain for which the value of HTTBR.CnP is 1.

| **CnP** | **Meaning**                                                                                                                                                                                                                    |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | The translation table entries pointed to by HTTBR are permitted to differ from corresponding entries for HTTBR for other PEs in the Inner Shareable domain. This is not affected by the value of HTTBR.CnP on those other PEs. |
| `'1'`   | The translation table entries pointed to by HTTBR are the same as the translation table entries pointed to by HTTBR on every other PE in the Inner Shareable domain for which the value of HTTBR.CnP is 1.                     |

> #### Note
>
> If the value of the HTTBR.CnP bit is 1 on multiple PEs in the same Inner Shareable domain and those HTTBRs do not point to the same translation table entries when the other conditions specified for the case when the value of CnP is 1 apply, then the results of translations are <span class="small">CONSTRAINED UNPREDICTABLE</span>, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-12-CONSTRAINED-UNPREDICTABLE-behaviors-due-to-caching-of-System-register-control-or-data-values?lang=en#cegicehj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-12-CONSTRAINED-UNPREDICTABLE-behaviors-due-to-caching-of-System-register-control-or-data-values?lang=en#cegicehj">‘<span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors due to caching of control or data values’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_httbr_fieldset_0_cnp_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing HTTBR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <Rt2>, <CRm>`

| **coproc** | **CRm**  | **opc1** |
|------------|----------|----------|
| `'1111'`   | `'0010'` | `'0100'` |

    if !IsFeatureImplemented(FEAT_AA32EL2) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T2 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T2 == '1' then
            AArch32_TakeHypTrapException(0x04);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        R(t, t2) = DirectReadHTTBR();
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            Undefined();
        else
            R(t, t2) = DirectReadHTTBR();
        end;
    end;

###### `MCRR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <Rt2>, <CRm>`

| **coproc** | **CRm**  | **opc1** |
|------------|----------|----------|
| `'1111'`   | `'0010'` | `'0100'` |

    if !IsFeatureImplemented(FEAT_AA32EL2) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T2 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x04);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T2 == '1' then
            AArch32_TakeHypTrapException(0x04);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteHTTBR(R(t, t2));
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            Undefined();
        else
            DirectWriteHTTBR(R(t, t2));
        end;
    end;
