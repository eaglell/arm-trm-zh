##### ​G8.2.100
ID_PFR1, Processor Feature Register 1

##### G8.2.100 ID_PFR1, Processor Feature Register 1

The ID_PFR1 characteristics are:

Purpose  
Gives information about the AArch32 programmers’ model.

Must be interpreted with <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-99-ID-PFR0--Processor-Feature-Register-0?lang=en#reg_aarch32_id_pfr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-99-ID-PFR0--Processor-Feature-Register-0?lang=en#reg_aarch32_id_pfr0">ID_PFR0</a>.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch32 System register ID_PFR1 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-116-ID-PFR1-EL1--AArch32-Processor-Feature-Register-1?lang=en#reg_aarch64_id_pfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-116-ID-PFR1-EL1--AArch32-Processor-Feature-Register-1?lang=en#reg_aarch64_id_pfr1_el1">ID_PFR1_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_PFR1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_PFR1 is a 32-bit register.

###### Field descriptions

<div id="aarch32_id_pfr1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a367?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a367" />

</div>

<span id="field_aarch32_id_pfr1_fieldset_0_gic">GIC, bits \[31:28\]</span>  
System register GIC CPU interface.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **GIC**  | **Meaning**                                                                              |
|----------|------------------------------------------------------------------------------------------|
| `'0000'` | GIC CPU interface System registers not implemented.                                      |
| `'0001'` | System register interface to versions 3.0 and 4.0 of the GIC CPU interface is supported. |
| `'0011'` | System register interface to version 4.1 of the GIC CPU interface is supported.          |

All other values are reserved.

FEAT_GICv3 implements the functionality identified by the value `'0001'`.

FEAT_GICv4p1 implements the functionality identified by the value `'0011'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_pfr1_fieldset_0_virt_frac">Virt_frac, bits \[27:24\]</span>  
Virtualization fractional field. When the Virtualization field is `'0000'`, determines the support for Virtualization Extensions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>Virt_frac</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>No Virtualization Extensions are implemented.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>The following Virtualization Extensions are implemented:</p>
<ul>
<li>The <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr">SCR</a>.SIF bit, if EL3 is implemented.</li>
<li>The modifications to the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr">SCR</a>.AW and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-126-SCR--Secure-Configuration-Register?lang=en#reg_aarch32_scr">SCR</a>.FW bits described in the Virtualization Extensions, if EL3 is implemented.</li>
<li>The MSR (banked register) and MRS (banked register) instructions.</li>
<li>The ERET instruction.</li>
</ul></td>
</tr>
</tbody>
</table>

All other values are reserved.

In Armv8, the permitted values are:

- `'0000'` when EL2 is implemented.
- `'0001'` when EL2 is not implemented.

This field is valid only when the value of ID_PFR1.Virtualization is 0, otherwise it holds the value `'0000'`.

> #### Note
>
> The ID_ISAR registers do not identify whether the instructions added by the Virtualization Extensions are implemented.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_pfr1_fieldset_0_sec_frac">Sec_frac, bits \[23:20\]</span>  
Security fractional field. When the Security field is `'0000'`, determines the support for Security Extensions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>Sec_frac</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>No Security Extensions are implemented.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>The following Security Extensions are implemented:</p>
<ul>
<li>The <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-169-VBAR--Vector-Base-Address-Register?lang=en#reg_aarch32_vbar">VBAR</a> register.</li>
<li>The <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr">TTBCR</a>.PD0 and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr">TTBCR</a>.PD1 bits.</li>
</ul></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>As for <code>'0001'</code>, and the ability to access Secure or Non-secure physical memory is supported.</p></td>
</tr>
</tbody>
</table>

All other values are reserved.

In Armv8, the permitted values are:

- `'0000'` when EL3 is implemented.
- `'0001'` or `'0010'` when EL3 is not implemented.

This field is valid only when the value of ID_PFR1.Security is 0, otherwise it holds the value `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_pfr1_fieldset_0_gentimer">GenTimer, bits \[19:16\]</span>  
Generic Timer support.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **GenTimer** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`     | Generic Timer is not implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `'0001'`     | Generic Timer is implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `'0010'`     | Generic Timer is implemented, and also includes support for <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-2-CNTHCTL--Counter-timer-Hyp-Control-register?lang=en#reg_aarch32_cnthctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-2-CNTHCTL--Counter-timer-Hyp-Control-register?lang=en#reg_aarch32_cnthctl">CNTHCTL</a>.EVNTIS and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-15-CNTKCTL--Counter-timer-Kernel-Control-register?lang=en#reg_aarch32_cntkctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-15-CNTKCTL--Counter-timer-Kernel-Control-register?lang=en#reg_aarch32_cntkctl">CNTKCTL</a>.EVNTIS fields, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-20-CNTPCTSS--Counter-timer-Self-Synchronized-Physical-Count-register?lang=en#reg_aarch32_cntpctss" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-20-CNTPCTSS--Counter-timer-Self-Synchronized-Physical-Count-register?lang=en#reg_aarch32_cntpctss">CNTPCTSS</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-25-CNTVCTSS--Counter-timer-Self-Synchronized-Virtual-Count-register?lang=en#reg_aarch32_cntvctss" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-25-CNTVCTSS--Counter-timer-Self-Synchronized-Virtual-Count-register?lang=en#reg_aarch32_cntvctss">CNTVCTSS</a> counter views. |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_ecv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_ecv">FEAT_ECV</a> implements the functionality identified by the value `'0010'`.

In Armv8.0, the only permitted value is `'0001'`.

From Armv8.6, the only permitted value is `'0010'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_pfr1_fieldset_0_virtualization">Virtualization, bits \[15:12\]</span>  
Virtualization support.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Virtualization** | **Meaning**                                                                                              |
|--------------------|----------------------------------------------------------------------------------------------------------|
| `'0000'`           | EL2, Hyp mode, and the HVC instruction not implemented.                                                  |
| `'0001'`           | EL2, Hyp mode, the HVC instruction, and all the features described by Virt_frac == `'0001'` implemented. |

All other values are reserved.

In Armv8-A, the permitted values are:

- `'0000'` when EL2 is not implemented.
- `'0001'` when EL2 is implemented.

In an implementation that includes EL2, if EL2 cannot use AArch32 but EL1 can use AArch32, then this field has the value `'0001'`.

> #### Note
>
> The ID_ISARs do not identify whether the HVC instruction is implemented.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_pfr1_fieldset_0_mprogmod">MProgMod, bits \[11:8\]</span>  
M-profile programmers’ model support.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **MProgMod** | **Meaning**                               |
|--------------|-------------------------------------------|
| `'0000'`     | Not supported.                            |
| `'0010'`     | Support for two-stack programmers’ model. |

All other values are reserved.

In Armv8-A and Armv8-R, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_pfr1_fieldset_0_security">Security, bits \[7:4\]</span>  
Security support.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Security** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`     | EL3, Monitor mode, and the SMC instruction not implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `'0001'`     | EL3, Monitor mode, the SMC instruction, and all the features described by Sec_frac == `'0001'` implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `'0010'`     | As for `'0001'`, and adds the ability to set the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>.RFR bit. Not permitted in Armv8 as the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>.RFR bit is <span class="small">RES0</span>. |

All other values are reserved.

In Armv8, the permitted values are:

- `'0001'` when EL3 is implemented.
- `'0000'` when EL3 is not implemented.

In an implementation that includes EL3, if EL3 cannot use AArch32 but EL1 can use AArch32, then this field has the value `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_pfr1_fieldset_0_progmod">ProgMod, bits \[3:0\]</span>  
Support for the standard programmers’ model for ARMv4 and later. Model must support User, FIQ, IRQ, Supervisor, Abort, Undefined, and System modes.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **ProgMod** | **Meaning**    |
|-------------|----------------|
| `'0000'`    | Not supported. |
| `'0001'`    | Supported.     |

All other values are reserved.

In Armv8, the only permitted value is `'0001'`.

Access to this field is RO.

###### Accessing ID_PFR1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0000'` | `'0001'` | `'001'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID3 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID3 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            R(t) = DirectReadID_PFR1();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadID_PFR1();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadID_PFR1();
    end;
