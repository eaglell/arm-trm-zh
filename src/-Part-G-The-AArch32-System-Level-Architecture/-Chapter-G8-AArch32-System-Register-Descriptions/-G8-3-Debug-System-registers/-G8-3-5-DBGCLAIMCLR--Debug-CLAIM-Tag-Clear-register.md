##### ​G8.3.5
DBGCLAIMCLR, Debug CLAIM Tag Clear register

##### G8.3.5 DBGCLAIMCLR, Debug CLAIM Tag Clear register

The DBGCLAIMCLR characteristics are:

Purpose  
Used by software to read the values of the CLAIM tag bits, and to clear CLAIM tag bits to 0.

The architecture does not define any functionality for the CLAIM tag bits.

> #### Note
>
> CLAIM tags are typically used for communication between the debugger and target software.

Used in conjunction with the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-6-DBGCLAIMSET--Debug-CLAIM-Tag-Set-register?lang=en#reg_aarch32_dbgclaimset" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-6-DBGCLAIMSET--Debug-CLAIM-Tag-Set-register?lang=en#reg_aarch32_dbgclaimset">DBGCLAIMSET</a> register.

<!-- -->

Configuration  
AArch32 System register DBGCLAIMCLR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-4-DBGCLAIMCLR-EL1--Debug-CLAIM-Tag-Clear-Register?lang=en#reg_aarch64_dbgclaimclr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-4-DBGCLAIMCLR-EL1--Debug-CLAIM-Tag-Clear-Register?lang=en#reg_aarch64_dbgclaimclr_el1">DBGCLAIMCLR_EL1[31:0]</a>.

AArch32 System register DBGCLAIMCLR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-5-DBGCLAIMSET-EL1--Debug-CLAIM-Tag-Set-Register?lang=en#reg_aarch64_dbgclaimset_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-5-DBGCLAIMSET-EL1--Debug-CLAIM-Tag-Set-Register?lang=en#reg_aarch64_dbgclaimset_el1">DBGCLAIMSET_EL1[31:0]</a>.

AArch32 System register DBGCLAIMCLR bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-6-DBGCLAIMSET--Debug-CLAIM-Tag-Set-register?lang=en#reg_aarch32_dbgclaimset" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-6-DBGCLAIMSET--Debug-CLAIM-Tag-Set-register?lang=en#reg_aarch32_dbgclaimset">DBGCLAIMSET[31:0]</a>.

AArch32 System register DBGCLAIMCLR bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-4-DBGCLAIMCLR-EL1--Debug-CLAIM-Tag-Clear-Register?lang=en#reg_ext_dbgclaimclr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-4-DBGCLAIMCLR-EL1--Debug-CLAIM-Tag-Clear-Register?lang=en#reg_ext_dbgclaimclr_el1">DBGCLAIMCLR_EL1[31:0]</a>.

AArch32 System register DBGCLAIMCLR bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-5-DBGCLAIMSET-EL1--Debug-CLAIM-Tag-Set-Register?lang=en#reg_ext_dbgclaimset_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-5-DBGCLAIMSET-EL1--Debug-CLAIM-Tag-Set-Register?lang=en#reg_ext_dbgclaimset_el1">DBGCLAIMSET_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DBGCLAIMCLR are <span class="small">UNDEFINED</span>.

An implementation must include eight CLAIM tag bits.

<!-- -->

Attributes  
DBGCLAIMCLR is a 32-bit register.

###### Field descriptions

<div id="aarch32_dbgclaimclr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b351?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b351" />

</div>

<span id="field_aarch32_dbgclaimclr_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, RAZ/WI.

<!-- -->

<span id="field_aarch32_dbgclaimclr_fieldset_0_claimm">CLAIM\<m\>, bit \[m\], for m = 7 to 0</span>  
Claim Tag Clear. Indicates the current status of Claim Tag bit \<m\>, and is used to clear Claim Tag bit \<m\> to 0.

<table>
<thead>
<tr class="header">
<th><strong>CLAIM&lt;m&gt;</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>On a read: Claim Tag bit &lt;m&gt; is not set.</p>
<p>On a write: Ignored.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>On a read: Claim Tag bit &lt;m&gt; is set.</p>
<p>On a write: Clear Claim tag bit &lt;m&gt; to 0.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Access to this field is W1C.

###### Accessing DBGCLAIMCLR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'000'`  | `'0111'` | `'1001'` | `'110'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDA] != '00' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDA] != '00' then
            AArch32_TakeHypTrapException(0x05);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            R(t) = DirectReadDBGCLAIMCLR();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            R(t) = DirectReadDBGCLAIMCLR();
        end;
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadDBGCLAIMCLR();
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1110'`   | `'000'`  | `'0111'` | `'1001'` | `'110'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDA] != '00' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x05);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDA] != '00' then
            AArch32_TakeHypTrapException(0x05);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            Write_DBGCLAIMCLR(R(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x05);
            end;
        else
            Write_DBGCLAIMCLR(R(t));
        end;
    elsif PSTATE.EL == EL3 then
        Write_DBGCLAIMCLR(R(t));
    end;
